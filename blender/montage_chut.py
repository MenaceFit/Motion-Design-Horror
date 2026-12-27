"""Montage de « Chut » : etalonnage par acte, halo, brume de lumiere, camera, sous-titres, DRIIING.
python montage_chut.py <dossier images> <chut.json> sortie.mp4 | planche.jpg [f,f,...]   (DEB et FIN : un segment du film)"""
import sys,json,os,subprocess,bisect,numpy as np,cv2,skia
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
D,J,OUT=sys.argv[1:4];P=json.load(open(J));FPS=P['fps'];N=P['images'];W,H=1080,1920
ICI=os.path.dirname(os.path.abspath(__file__));PL=P['plans'];DEBUTS=[p['f0'] for p in PL]
def police(g,t):f=skia.Font(skia.Typeface.MakeFromFile(f'{ICI}/../studio/polices/poppins-{g}.ttf'),t);f.setEdging(skia.Font.Edging.kAntiAlias);f.setSubpixel(True);return f
F,FG=police(600,70),police(700,250)
BLANC=skia.ColorWHITE
BAS=dict(chaussettes=1500,colis=1640,chut=1560,cinq=1665,regard=1500,attrape=1660,tic=1560,silence=1560,saut=420,autres=1600)      # jamais de texte sur un visage
SUB=[]
for p in PL:
    s=p['sub']
    for i,(a,t) in enumerate(s):
        if t!='…':SUB.append((p['f0']/FPS+a,(p['f0']/FPS+s[i+1][0]) if i+1<len(s) else p['f1']/FPS,t,BAS.get(p['nom'],1300),p['nom']))
# --- etalonnage : gamma, saturation, contraste, ombres (BVR), lumieres (BVR)
MATIN=(.94,1.10,.22,(16,8,3),(-14,3,9));FIGE=(.92,.80,.26,(18,8,-2),(8,2,-6));ROUGE=(.93,1.08,.24,(12,-2,6),(-12,-2,8));NUIT=(.80,1.12,.26,(20,2,4),(-14,-1,9))
ETAL=dict(silence=FIGE,oeil=ROUGE,regard=ROUGE,cinq=ROUGE,autres=NUIT)
FLASH=dict(dring=.55);SECOUSSE=dict(hook=0,glisse=16,rebond=22,attrape=30,dring=26,oeil=0,regard=30)
TREMBLE=dict(saut=5,dring=13,oeil=5,regard=9);COUP=('chut','coq','colis','tic','glisse','attrape','dring','silence','regard','cinq')
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);R2=((xx-W/2)/(W*.74))**2+((yy-H*.47)/(H*.64))**2
VJ=(1-.16*np.clip(R2-.35,0,1.2)**1.2)[...,None];VN=(1-.34*np.clip(R2-.25,0,1.2)**1.15)[...,None]
G=[cv2.resize(np.random.default_rng(i).normal(0,1.5,(H//2,W//2)).astype(np.float32),(W,H))[...,None] for i in range(5)]
X=np.linspace(0,1,1024,dtype=np.float32)
def courbe(e):g,_,c,o,l=e;y=X**g;y=y*(1-c)+c*(y*y*(3-2*y));return np.stack([np.clip(y*255+o[k]*(1-y)**3+l[k]*y*y,0,255) for k in range(3)],1).astype(np.float32)
LUT={e:courbe(e) for e in(MATIN,FIGE,ROUGE,NUIT)}
PO=np.random.default_rng(7).random((80,5))
def bruit(t,k):return np.sin(t*37.1+k*1.7)*.5+np.sin(t*61.7+k*4.1)*.3+np.sin(t*23.3+k*2.9)*.4
def peint(c,**k):return skia.Paint(AntiAlias=True,Color=c,**k)
flou=lambda s:skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s)
def lignes(t):
    if F.measureText(t)<820:return[t]
    m=t.split(' ');k=min(range(1,len(m)),key=lambda k:abs(F.measureText(' '.join(m[:k]))-F.measureText(' '.join(m[k:]))));return[' '.join(m[:k]),' '.join(m[k:])]
def ecrit(cv,l,y,f,c,al):
    b=skia.TextBlob.MakeFromString(l,f);x=-f.measureText(l)/2
    cv.drawTextBlob(b,x,y+4,peint(skia.Color(0,0,0,int(215*al)),Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeJoin=skia.Paint.kRound_Join,MaskFilter=flou(9)))
    cv.drawTextBlob(b,x,y+7,peint(skia.Color(0,0,0,int(190*al)),MaskFilter=flou(5)));cv.drawTextBlob(b,x,y,peint(skia.ColorSetA(c,int(255*al))))
def dring(cv,s,t):
    """la sonnerie s'ecrit en travers de l'image, une lettre par coup de marteau"""
    f=FG;mot='DRIIIIING';L=[f.measureText(c) for c in mot];tot=sum(L);cv.save();cv.translate(W/2,225);cv.rotate(-7);k0=940/tot;cv.scale(k0,k0*1.15);x=-tot/2
    for i,c in enumerate(mot):
        u=(s-i*.035)/.10
        if u>0:
            k=1+.9*max(0,1-u)**2;cv.save();cv.translate(x+L[i]/2+9*bruit(t,i),12*bruit(t,i+20));cv.rotate(5*bruit(t,i+7));cv.scale(k,k);b=skia.TextBlob.MakeFromString(c,f)
            cv.drawTextBlob(b,-L[i]/2+8,96,peint(skia.Color(60,6,14),Style=skia.Paint.kStroke_Style,StrokeWidth=44,StrokeJoin=skia.Paint.kRound_Join))
            cv.drawTextBlob(b,-L[i]/2,86,peint(skia.Color(214,30,44),Style=skia.Paint.kStroke_Style,StrokeWidth=34,StrokeJoin=skia.Paint.kRound_Join));cv.drawTextBlob(b,-L[i]/2,86,peint(skia.Color(255,238,196)));cv.restore()
        x+=L[i]
    cv.restore()
def image(f):
    a=cv2.imread(f'{D}/{f:04d}.jpg')
    if a is None:return None
    p=PL[bisect.bisect_right(DEBUTS,f)-1];n=p['nom'];i=f-p['f0'];s=i/FPS;t=f/FPS;e=ETAL.get(n,MATIN);nuit=e is NUIT
    if n=='rebond':amp=22*sum(np.exp(-(s-c)*9) for c in(.12,.55) if s>=c)
    else:amp=SECOUSSE.get(n,0)*np.exp(-i/3.4)+TREMBLE.get(n,0)*(min(1,s*4) if n!='oeil' else min(1,s/.25)*np.exp(-max(0,s-1.4)*2))
    z=1+(.06*np.exp(-i/2.6) if n in COUP else 0)+amp/W*2.4+(.10*i/54 if n=='dort' else .07*i/40 if n=='silence' else .26 if n=='chaussettes' else 0);dx,dy,ro=amp*bruit(t,0),amp*bruit(t,5),amp*.018*bruit(t,9)
    M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),ro,z*W/a.shape[1]);M[0,2]+=W/2-a.shape[1]/2+dx;M[1,2]+=H/2-a.shape[0]/2+dy-(250 if n=='chaussettes' else 0)
    a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    if nuit:a=cv2.bilateralFilter(a,5,16,3)
    a=a.astype(np.float32);a+=.55*(a-cv2.GaussianBlur(a,(0,0),1.7))+.16*(a-cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)))
    L=LUT[e];q=(np.clip(a,0,255)*(1023/255)).astype(np.int32);a=np.dstack([L[q[...,k],k] for k in range(3)]);m=(a@np.float32([.10,.60,.30]))[...,None];a=m+(a-m)*e[1]
    s6=cv2.resize(np.clip(a,0,255),(W//6,H//6),interpolation=cv2.INTER_AREA);h=np.clip(s6-(165 if nuit else 188),0,None)*1.5;h=cv2.GaussianBlur(h,(0,0),7)+.8*cv2.GaussianBlur(h,(0,0),26);a+=.46*cv2.resize(h,(W,H))*(1-np.clip(a,0,255)/300)
    d=np.zeros((H//3,W//3),np.float32);braise=n in('oeil','regard','cinq','autres');v=3.2 if braise else 1.
    for q0,q1,q2,q3,q4 in PO:
        x=((q0+v*t*(.012+.03*q2)*(1 if q3>.5 else -1))%1)*W/3;y=((q1-v*t*(.01+.02*q4)+.012*np.sin(t*1.3+q3*9))%1)*H/3
        cv2.circle(d,(int(x*8),int(y*8)),int((.5+1.5*q2**3)*8),float(.35+.65*np.sin(t*2+q4*20)**2)*(1-.55*q2),-1,cv2.LINE_AA,3)
    d=cv2.resize(cv2.GaussianBlur(d,(0,0),.8),(W,H));lum=cv2.resize(cv2.GaussianBlur(s6,(0,0),14),(W,H));a+=d[...,None]*(np.float32([40,95,190]) if braise else (16+lum*.45)*np.float32([.8,.95,1.0])*.5)*(0 if n=='silence' else 1)
    ca=int(round(amp*.14)) if n in('dring','regard') else 0
    if ca:a[...,0]=np.roll(a[...,0],-ca,1);a[...,2]=np.roll(a[...,2],ca,1)
    a=a*(VN if e is not MATIN else VJ)+G[f%5];g=FLASH.get(n,0)
    if g and i<4:a+=(255-a)*g*(1-i/4)**1.6
    noir=min(1,max(0,(N-1-f)/5)) if n=='autres' else 1
    a=np.clip(a*noir,0,255).astype(np.uint8);A=np.dstack([a,np.full((H,W,1),255,np.uint8)]).copy();sf=skia.Surface(A,colorType=skia.kBGRA_8888_ColorType);cv=sf.getCanvas()
    if n=='dring':dring(cv,s,t)
    for t0,t1,x,y0,nm in SUB:
        if t0-1e-6<=t<t1-1e-6:
            u=1 if t0==0 else min(1,(t-t0+1/FPS)/.12);k=.90+.10*(1-(1-u)**3);T=lignes(x);y=y0-(len(T)-1)*42;vx=nm=='regard';cv.save();cv.translate(W/2+(7*bruit(t,3) if vx else 0),y+(7*bruit(t,8) if vx else 0));cv.scale(k*(1.9 if vx else 1),k*(1.9 if vx else 1))
            for j,l in enumerate(T):ecrit(cv,l,j*86,F,skia.Color(255,214,150) if vx else BLANC,min(1,u*1.5))
            cv.restore()
    return A[...,:3]
if OUT.endswith('.jpg'):
    fs=[int(x) for x in sys.argv[4].split(',')];fs=[f for f in fs if os.path.exists(f'{D}/{f:04d}.jpg')];I=[cv2.resize(image(f),(324,576),interpolation=cv2.INTER_AREA) for f in fs];n=min(7,len(I));I+=[I[0]*0]*((-len(I))%n);cv2.imwrite(OUT,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
else:
    A0,B0=int(os.environ.get('DEB',0)),int(os.environ.get('FIN',N));M=[f for f in range(A0,B0) if not os.path.exists(f'{D}/{f:04d}.jpg')]
    if M:sys.exit(f'{len(M)} images manquantes, premiere {M[0]}')
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',OUT],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(int(os.environ.get('FILS',4))) as ex:
        for k in range(A0,B0,16):
            for a in ex.map(image,range(k,min(B0,k+16))):ff.stdin.write(a.tobytes())
    ff.stdin.close();sys.exit(ff.wait())
