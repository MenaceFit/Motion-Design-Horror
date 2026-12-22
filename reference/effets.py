"""Deux effets mesures image par image sur les videos de reference.
Usage : python effets.py image.png police.ttf sortie.jpg   (planche de controle)
Depend de : numpy, opencv-python-headless, pillow
"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Echelle du mot, relevee a 60 i/s (1.0 = taille finale). ~0,27 s au total.
POP_60FPS = [.09, .46, .86, 1.16, 1.30, 1.30, 1.19, 1.05, .93, .86, .84, .87, .91, .96, .99, 1.0]


def pop_scale(t):
    """Echelle du sous-titre t secondes apres le debut du mot."""
    return float(np.interp(t * 60, np.arange(len(POP_60FPS)), POP_60FPS))


def caption(img, mot, t, police, y=.695, corps=.049, couleur=(227, 255, 11)):
    """Un mot, contour noir epais, ombre portee douce, centre sur y (fraction de hauteur)."""
    H, W = img.shape[:2]
    f = ImageFont.truetype(police, max(6, int(H * corps * pop_scale(t))))
    try:
        f.set_variation_by_axes([850])
    except OSError:
        pass
    if f.getlength(mot) > W * .86:  # garde-fou mots longs
        f = f.font_variant(size=int(f.size * W * .86 / f.getlength(mot)))
    im = Image.fromarray(img)
    ombre = Image.new("L", im.size, 0)
    s = max(2, int(f.size * .13))
    ImageDraw.Draw(ombre).text((W / 2 + s * .5, H * y + s * .8), mot, 170, f, "mm", stroke_width=s)
    ombre = Image.fromarray(cv2.GaussianBlur(np.array(ombre), (0, 0), s * .6))
    im.paste((0, 0, 0), mask=ombre)
    ImageDraw.Draw(im).text((W / 2, H * y), mot, couleur, f, "mm", stroke_width=s, stroke_fill=(0, 0, 0))
    return np.array(im)


def spin_open(img, t, duree=.20, angle0=-75., zoom0=1.55, n=28):
    """Ouverture en rotation floue : rotation + zoom qui se posent, avec flou de mouvement vrai."""
    if t >= duree:
        return img
    H, W = img.shape[:2]
    acc = np.zeros(img.shape, np.float32)
    for k in range(n):  # obturateur ouvert sur 1/20 s
        u = np.clip((t + k / n * .05) / duree, 0, 1)
        r = (1 - u) ** 3  # ease-out cubique
        M = cv2.getRotationMatrix2D((W / 2, H / 2), angle0 * r, 1 + (zoom0 - 1) * r)
        acc += cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return (acc / n).astype(np.uint8)


if __name__ == "__main__":
    src, police, out = sys.argv[1:4]
    im = np.array(Image.open(src).convert("RGB"))
    a = [caption(spin_open(im, k / 20), "Dans", 1, police, y=.665, corps=.036, couleur=(255, 255, 255)) for k in range(6)]
    b = [caption(im, "everyone", k / 60, police) for k in (0, 1, 3, 5, 10, 15)]
    Image.fromarray(np.vstack([np.hstack(a), np.hstack(b)])).resize((im.shape[1] * 6 // 2, im.shape[0])).save(out, quality=90)
