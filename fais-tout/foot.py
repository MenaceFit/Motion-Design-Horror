#!/usr/bin/env python3
"""Edits foot « fais tout » : python3 foot.py [dossier_sortie] [filtre]

Plans et musiques : Mixkit (licence libre, usage commercial autorise), telecharges au premier lancement.
Phrases et montage : foot.json. Depend de ffmpeg, numpy, opencv-python-headless, pillow.
"""
import json, os, subprocess, sys, urllib.request
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

ICI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("FOOT_CACHE", os.path.join(ICI, "sources"))
POLICE = os.environ.get("FOOT_POLICE", "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf")
W, H, FPS = 1080, 1920, 30


def source(sorte, i):
    nom, url = {"plan": (f"{i}.mp4", f"https://assets.mixkit.co/videos/{i}/{i}-1080.mp4"),
                "son": (f"{i}.mp3", f"https://assets.mixkit.co/music/{i}/{i}.mp3")}[sorte]
    p = os.path.join(CACHE, nom)
    if not os.path.exists(p):
        os.makedirs(CACHE, exist_ok=True)
        r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(r, timeout=90) as f, open(p + ".part", "wb") as o:
            o.write(f.read())
        os.replace(p + ".part", p)
    return p


def lire(i, debut, duree):
    """Images du plan entre debut et debut+duree, a sa cadence d'origine."""
    c = cv2.VideoCapture(source("plan", i))
    f = c.get(cv2.CAP_PROP_FPS)
    c.set(cv2.CAP_PROP_POS_FRAMES, int(debut * f))
    im = []
    while len(im) < int(duree * f) + 2:
        ok, x = c.read()
        if not ok:
            break
        im.append(x)
    return im, f


def recadrer(img, cx, zoom, dx, dy, miroir):
    h, w = img.shape[:2]
    ch = h / zoom
    cw = ch * W / H
    x = min(max(cx * w + dx - cw / 2, 0), w - cw)
    y = min(max((h - ch) / 2 + dy, 0), h - ch)
    s = W / cw
    v = cv2.warpAffine(img, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (W, H), flags=cv2.INTER_CUBIC)
    v = v[:, ::-1].copy()              # effet miroir sur tous les plans
    if miroir:                         # variante symetrique : une moitie se reflete dans l'autre
        v[:, W // 2:] = v[:, :W // 2][:, ::-1]
    return v


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.sqrt(((xx - W / 2) / (W * .75)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
VIGNETTE = np.clip(1.08 - .62 * _r ** 2, .22, 1)[..., None]
# legere ombre au centre pour que le texte reste lisible
VIGNETTE = VIGNETTE * (1 - .34 * np.exp(-((yy - H * .47) / 330) ** 2))[..., None]
TEINTES = {"nuit": (1.16, .96, .92), "froid": (1.28, 1.0, .80), "or": (.84, 1.0, 1.20)}


def etalonner(v, teinte):
    x = v.astype(np.float32) / 255
    g = x @ np.float32([.114, .587, .299])
    x = g[..., None] + (x - g[..., None]) * .55
    x = np.clip(x * 1.22, 0, 1)
    x = x * x * (3 - 2 * x) * .7 + x * .3
    return x * np.float32(TEINTES[teinte]) * VIGNETTE


def calque_texte(texte, ligne2):
    im = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(im)
    lignes, y = texte.split("\n"), 0
    t = 86
    while max(d.textlength(l, ImageFont.truetype(POLICE, t)) for l in lignes) > 900:
        t -= 2
    f, f2 = ImageFont.truetype(POLICE, t), ImageFont.truetype(POLICE, 48)
    pas = int(t * 1.2)
    y = int(H * .47 - pas * len(lignes) / 2)
    for l in lignes:
        d.text((W / 2, y), l, font=f, fill="white", anchor="mt", stroke_width=7, stroke_fill="black")
        y += pas
    d.text((W / 2, y + 26), ligne2, font=f2, fill=(255, 228, 77), anchor="mt", stroke_width=5, stroke_fill="black")
    a = np.asarray(im).astype(np.float32) / 255
    return a[..., 2::-1], a[..., 3:]


def premier_temps(son, drop):
    """Affine le drop : attaque de basse la plus forte autour de la valeur donnee."""
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(drop - 1.2), "-t", "2.4", "-i", son, "-ac", "1",
                      "-ar", "22050", "-af", "lowpass=f=160", "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16) / 32768
    e = np.sqrt(np.convolve(x ** 2, np.ones(441) / 441, "same"))[::110]
    return drop - 1.2 + (int(np.argmax(e[6:] - e[:-6])) + 3) * 110 / 22050


def rendre(v, sortie):
    son, bpm, drop = v["son"]
    mp3, b = source("son", son), 60 / bpm
    drop = premier_temps(mp3, drop)
    fond, alpha = calque_texte(v["texte"], v["ligne2"])
    plans, t = [], 0.0
    for p in v["plans"]:                       # [id, debut, centre_x, temps, vitesse, symetrie]
        plans.append((t, t + p[3] * b, p))
        t += p[3] * b
    n, avant = round(t * FPS), v["avant"] * b  # le drop tombe apres « avant » temps
    nom = os.path.join(sortie, v["id"] + ".mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-ss", f"{drop - avant:.4f}", "-t", f"{n / FPS:.4f}", "-i", mp3,
                           "-af", f"loudnorm=I=-14:TP=-1.5,afade=t=out:st={n / FPS - .15:.3f}:d=0.15", "-c:v", "libx264", "-preset", "veryfast",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", nom],
                          stdin=subprocess.PIPE)
    rng, k, im = np.random.default_rng(int(v["id"][:2])), -1, None
    for i in range(n):
        t = i / FPS
        j = next((q for q, p in enumerate(plans) if t < p[1] - 1e-6), len(plans) - 1)
        a, z, (pid, deb, cx, tps, vit, sym) = plans[j]
        if j != k:
            k = j
            im, f = lire(pid, deb, (z - a) * vit)
        u = (t - a) / (z - a)
        r = 1 - (1 - u) ** 1.7                 # rapide a l'attaque, puis ralenti
        src = min((.6 * r + .4 * u) * (z - a) * vit * f, len(im) - 1.001)
        s0, q = int(src), src - int(src)
        img = im[s0] if q < .08 else cv2.addWeighted(im[s0], 1 - q, im[min(s0 + 1, len(im) - 1)], q, 0)
        actif = t >= avant - 1e-6
        choc = np.exp(-(t - a) * 9) * (1 if actif else .45)
        battement = np.exp(-((t % b) * 8)) * (.035 if actif else .012)
        sec = 16 * choc * np.sin((t - a) * 70)
        x = recadrer(img, cx, 1.05 + .05 * u + .15 * choc + battement, sec, sec * .5, sym)
        x = etalonner(x, v["teinte"])
        dec = int(13 * choc)                   # aberration chromatique sur la coupe
        if dec:
            x[..., 2] = np.roll(x[..., 2], dec, 1)
            x[..., 0] = np.roll(x[..., 0], -dec, 1)
        eclat = .55 * np.exp(-(t - avant) * 11) if actif else 0   # un seul flash, sur le drop
        x = x + eclat
        x += rng.normal(0, .014, (H // 2, W // 2, 1)).astype(np.float32).repeat(2, 0).repeat(2, 1)
        x = x * (1 - alpha) + fond * alpha
        ff.stdin.write((np.clip(x, 0, 1) * 255).astype(np.uint8).tobytes())
    ff.stdin.close()
    if ff.wait():
        raise RuntimeError(nom)
    return nom


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, "videos-foot")
    filtre = sys.argv[2] if len(sys.argv) > 2 else ""
    os.makedirs(sortie, exist_ok=True)
    vs = [v for v in json.load(open(os.path.join(ICI, "foot.json"), encoding="utf8")) if filtre in v["id"]]
    for v in vs:                               # telecharge avant de paralleliser
        source("son", v["son"][0])
        for p in v["plans"]:
            source("plan", p[0])
    cv2.setNumThreads(1)
    with ProcessPoolExecutor(min(4, os.cpu_count())) as ex:
        for nom in ex.map(rendre, vs, [sortie] * len(vs)):
            print(nom, flush=True)


if __name__ == "__main__":
    main()
