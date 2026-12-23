"""Montage : agrandissement, etalonnage, sous-titres. python montage7.py <dossier images> <temps.json> sortie.mp4 | planche.jpg [f,f,...]"""
import sys,json,os,subprocess,numpy as np,cv2,skia
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
D,J,OUT=sys.argv[1:4];P=json.load(open(J));FPS=P['fps'];N=P['images'];W,H=1080,1920;ICI=os.path.dirname(os.path.abspath(__file__));F=skia.Font(skia.Typeface.MakeFromFile(ICI+'/../studio/polices/poppins-600.ttf'),66);F.setEdging(skia.Font.Edging.kAntiAlias);F2=skia.Font(skia.Typeface.MakeFromFile(ICI+'/../studio/polices/poppins-700.ttf'),34)
BAS=dict(moi=1590,oeil=1600,regarde=1590)      # gros plans : jamais de texte sur la bouche
SUB=[]
for p in P['plans']:
    s=p['sub'];fin=p['f1']/FPS
    for i,(a,t) in enumerate(s):t0=p['f0']/FPS+a;SUB.append((t0,(p['f0']/FPS+s[i+1][0]) if i+1<len(s) else fin,t,BAS.get(p['nom'],1352)))
CHOC={p['f0']:g for p in P['plans'] for k,g in(('sanstete',.0),('entree',.75),('derriere',.35),('cri',.5)) if p['nom']==k}
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VI=(1-.20*np.clip((((xx-W/2)/(W*.72))**2+((yy-H*.47)/(H*.62))**2)-.35,0,1.2)**1.2)[...,None];G=[np.random.default_rng(i).normal(0,1.5,(H//2,W//2)).astype(np.float32) for i in range(5)];G=[cv2.resize(g,(W,H))[...,None] for g in G]
def lignes(t):
    if F.measureText(t)<900:return[t]
    m=t.split(' ');k=min(range(1,len(m)),key=lambda k:abs(F.measureText(' '.join(m[:k]))-F.measureText(' '.join(m[k:]))));return[' '.join(m[:k]),' '.join(m[k:])]
def ecrit(cv,t,x,y,f,ep=9):
    b=skia.TextBlob.MakeFromString(t,f);w=f.measureText(t);x-=w/2;cv.drawTextBlob(b,x,y+5,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,150),Style=skia.Paint.kStroke_Style,StrokeWidth=ep*1.6,StrokeJoin=skia.Paint.kRound_Join,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)));cv.drawTextBlob(b,x,y,skia.Paint(AntiAlias=True,Color=skia.Color(14,10,14),Style=skia.Paint.kStroke_Style,StrokeWidth=ep,StrokeJoin=skia.Paint.kRound_Join));cv.drawTextBlob(b,x,y,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE))
def image(f):
    a=cv2.imread(f'{D}/{f:04d}.jpg')
    if a is None:return None
    a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);b=cv2.GaussianBlur(a,(0,0),1.6);a+=.55*(a-b)
    s=cv2.resize(np.clip(a,0,255),(W//6,H//6),interpolation=cv2.INTER_AREA);h=np.clip(s-178,0,None)*1.5;h=cv2.GaussianBlur(h,(0,0),7)+.7*cv2.GaussianBlur(h,(0,0),22);a=a+.55*cv2.resize(h,(W,H))*(1-np.clip(a,0,255)/300)
    m=a.mean(2,keepdims=True);a=m+(a-m)*1.07;a=a*VI+G[f%5]
    for f0,g in CHOC.items():
        if 0<=f-f0<5:a=a+(255-a)*g*(1-(f-f0)/5)**1.6
    a=np.clip(a,0,255).astype(np.uint8);t=f/FPS;A=np.dstack([a,np.full((H,W,1),255,np.uint8)]).copy();sf=skia.Surface(A,colorType=skia.kBGRA_8888_ColorType);cv=sf.getCanvas()
    for t0,t1,x,y0 in SUB:
        if t0-1e-6<=t<t1-1e-6:
            u=min(1,(t-t0+1/FPS)/.13);k=.86+.14*(1+2.2*(u-1)**3+1.2*(u-1)**2);L=lignes(x);y=y0-(len(L)-1)*40;cv.save();cv.translate(W/2,y);cv.scale(k,k)
            for i,l in enumerate(L):ecrit(cv,l,0,i*82,F)
            cv.restore()
    if t<P['plans'][1]['f1']/FPS:
        x='LE MUSÉE DES LÉGENDES  ·  VITRINE 7';w=F2.measureText(x)+56;cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(W/2-w/2,176,w,62),31,31),skia.Paint(AntiAlias=True,Color=skia.Color(166,28,46,235)));cv.drawTextBlob(skia.TextBlob.MakeFromString(x,F2),W/2-w/2+28,219,skia.Paint(AntiAlias=True,Color=skia.Color(255,240,214)))
    sf.flushAndSubmit() if hasattr(sf,'flushAndSubmit') else None;return A[...,:3]
if OUT.endswith('.jpg'):
    fs=[int(x) for x in sys.argv[4].split(',')];I=[cv2.resize(image(f),(324,576),interpolation=cv2.INTER_AREA) for f in fs if os.path.exists(f'{D}/{f:04d}.jpg')];n=8;I+=[I[0]*0]*((-len(I))%n);cv2.imwrite(OUT,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
else:
    M=[f for f in range(N) if not os.path.exists(f'{D}/{f:04d}.jpg')]
    if M:sys.exit(f'{len(M)} images manquantes, premiere {M[0]}')
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',OUT],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as ex:
        for k in range(0,N,16):
            for a in ex.map(image,range(k,min(N,k+16))):ff.stdin.write(a.tobytes())
    ff.stdin.close();sys.exit(ff.wait())
