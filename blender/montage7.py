"""Montage : agrandissement, etalonnage par plan, camera, poussiere, sous-titres, plaques.
python montage7.py <dossier images> <temps.json> sortie.mp4 | planche.jpg [f,f,...]   (DEB et FIN : un segment du film)"""
import sys,json,os,subprocess,bisect,numpy as np,cv2,skia
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
D,J,OUT=sys.argv[1:4];P=json.load(open(J));FPS=P['fps'];N=P['images'];W,H=1080,1920
ICI=os.path.dirname(os.path.abspath(__file__));PL=P['plans'];DEBUTS=[p['f0'] for p in PL]
def police(g,t):
    f=skia.Font(skia.Typeface.MakeFromFile(f'{ICI}/../studio/polices/poppins-{g}.ttf'),t);f.setEdging(skia.Font.Edging.kAntiAlias);f.setSubpixel(True);return f
F,F2,F3,F4=police(600,68),police(700,34),police(700,58),police(700,40)
BLANC,ROUGE,OR=skia.ColorWHITE,skia.Color(255,74,66),skia.Color(255,206,84)

# --- sous-titres : un mot fort en couleur (rouge = menace, or = regle ou gag)
BAS=dict(crochet=1420,derriere=1440,moi=1590,oeil=1500,regarde=1590,vide5=1080)      # gros plans : jamais de texte sur la bouche
MOTS={'derrière':ROUGE,'corps,':ROUGE,'sept.':OR,'sept':OR,'tête':ROUGE,'cou':ROUGE,'vide.':ROUGE,'coincée.':OR,'monstres.':ROUGE,'kappa.':OR,'nøkken.':OR,'draugr.':OR,'l’huile.':OR,'non.':ROUGE,'six.':ROUGE,'huile':OR,'violon.':OR,'or.':OR,'seul':OR}
SUB=[]
for p in PL:
    s=p['sub']
    for i,(a,t) in enumerate(s):
        SUB.append((p['f0']/FPS+a,(p['f0']/FPS+s[i+1][0]) if i+1<len(s) else p['f1']/FPS,t,BAS.get(p['nom'],1352)))
PLAQUES={'kappa1':('RÈGLE N° 1','JAPON'),'nokken1':('RÈGLE N° 2','NORVÈGE'),'draugr1':('RÈGLE N° 3','ISLANDE')}

# --- etalonnage : gamma, saturation, contraste, teinte des ombres (BVR), teinte des lumieres
JOUR=(1.0,1.10,.20,(4,0,2),(-6,1,5));NUIT=(.76,1.30,.34,(17,2,-5),(-10,2,9));LAMPE=(.84,1.16,.26,(12,0,0),(-6,2,6))
ETAL={n:NUIT for n in('crochet','torche','ras','oeil','derriere','cri','fuite','zigzag','coince','regarde')}
ETAL.update({n:LAMPE for n in('sanstete','mamie','verifie','monte','suit1','suit2','suit3','sourit','boit','bosse')});ETAL['eteinte']=(.80,1.1,.2,(14,2,-4),(0,0,0))
# --- chocs : flash blanc, secousse (pixels), decalage des couleurs
FLASH={'entree':.75,'derriere':.35,'cri':.5,'matin':.6}
SECOUSSE={'crochet':16,'derriere':26,'cri':44,'coince':26,'vide5':22}
TREMBLE={'fuite':9,'zigzag':9,'cri':14,'sourit':3,'derriere':2.5,'oeil':2}
COUP=('moi','kappa1','nokken1','draugr1','consigne','oeil','sourit','cri','coince','moinon','badge','dort','regarde','vide5')

yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
R2=(((xx-W/2)/(W*.72))**2+((yy-H*.47)/(H*.62))**2)
VJ=(1-.18*np.clip(R2-.35,0,1.2)**1.2)[...,None];VN=(1-.40*np.clip(R2-.22,0,1.2)**1.15)[...,None]
G=[cv2.resize(np.random.default_rng(i).normal(0,1.5,(H//2,W//2)).astype(np.float32),(W,H))[...,None] for i in range(5)]
X=np.linspace(0,1,1024,dtype=np.float32)
def courbe(e):
    g,_,c,o,l=e;y=X**g;y=y*(1-c)+c*(y*y*(3-2*y));return np.stack([np.clip(y*255+o[k]*(1-y)**3*np.minimum(1,y*9+.25)+l[k]*y*y,0,255) for k in range(3)],1).astype(np.float32)
LUT={e:courbe(e) for e in{JOUR,*ETAL.values()}}
RG=np.random.default_rng(7);PO=RG.random((70,5))
def bruit(t,k):return np.sin(t*37.1+k*1.7)*.5+np.sin(t*61.7+k*4.1)*.3+np.sin(t*23.3+k*2.9)*.4

def lignes(t):
    if F.measureText(t)<900:return[t]
    m=t.split(' ');k=min(range(1,len(m)),key=lambda k:abs(F.measureText(' '.join(m[:k]))-F.measureText(' '.join(m[k:]))));return[' '.join(m[:k]),' '.join(m[k:])]
def peint(c,**k):return skia.Paint(AntiAlias=True,Color=c,**k)
def ecrit(cv,t,x,y,f,ep=11,mots=True):
    m=t.split(' ');e=f.measureText(' ');l=[f.measureText(w) for w in m];x-=(sum(l)+e*(len(m)-1))/2;b=skia.TextBlob.MakeFromString(t,f)
    pos=[x+sum(l[:i])+e*i for i in range(len(m))];B=[skia.TextBlob.MakeFromString(w,f) for w in m]
    for bl,px in zip(B,pos):cv.drawTextBlob(bl,px,y+6,peint(skia.Color(0,0,0,165),Style=skia.Paint.kStroke_Style,StrokeWidth=ep*1.7,StrokeJoin=skia.Paint.kRound_Join,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)))
    for bl,px in zip(B,pos):cv.drawTextBlob(bl,px,y,peint(skia.Color(14,10,14),Style=skia.Paint.kStroke_Style,StrokeWidth=ep,StrokeJoin=skia.Paint.kRound_Join))
    for w,bl,px in zip(m,B,pos):cv.drawTextBlob(bl,px,y,peint(MOTS.get(w,BLANC) if mots else BLANC))
def rebond(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def plaque(cv,s,haut,bas):
    """plaque de laiton vissee qui claque sous la phrase"""
    u=(s-.10)/.16
    if u<=0:return
    k=1+.55*(1-min(1,u))**2;al=int(255*min(1,u*2));w,h=470,132;cv.save();cv.translate(W/2,1512);cv.rotate(-2.2);cv.scale(k,k);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),16,16)
    cv.drawRRect(r.makeOffset(0,9),peint(skia.Color(0,0,0,int(al*.55)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    p=peint(skia.Color(255,255,255,al));p.setShader(skia.GradientShader.MakeLinear([skia.Point(-w/2,-h/2),skia.Point(w/2,h/2)],[skia.Color(246,205,110),skia.Color(206,148,52),skia.Color(255,226,146),skia.Color(176,116,36)],[0,.4,.62,1]));cv.drawRRect(r,p)
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2+9,-h/2+9,w-18,h-18),9,9),peint(skia.Color(92,52,12,int(al*.8)),Style=skia.Paint.kStroke_Style,StrokeWidth=3))
    for sx in(-1,1):cv.drawCircle(sx*(w/2-31),0,8,peint(skia.Color(110,66,18,al)));cv.drawLine(sx*(w/2-31)-5,-4,sx*(w/2-31)+5,4,peint(skia.Color(60,34,8,al),StrokeWidth=3))
    for t,f,y in((haut,F3,8),(bas,F2,46)):cv.drawTextBlob(skia.TextBlob.MakeFromString(t,f),-f.measureText(t)/2,y,peint(skia.Color(66,28,8,al)))
    cv.restore()
def compteur(cv,s,n):
    """les sept vitrines : la 7 est reglee, la 5 s'ouvre"""
    fin=n!='plusque'
    for i in range(7):
        k=rebond((s-.1-i*.04)/.2) if s>.1+i*.04 else 0
        if not fin or k<0:k=max(0,k)
        if fin:k=1
        x=W/2+(i-3)*106;vide=n=='vide5' and i==4;regle=i==6 and(fin or s>.45);cv.save();cv.translate(x,1512)
        if vide:k=1+.25*max(0,1-s/.3)+.04*np.sin(s*14)
        cv.scale(k,k);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-42,-50,84,100),14,14);cv.drawRRect(r.makeOffset(0,7),peint(skia.Color(0,0,0,120),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)))
        cv.drawRRect(r,peint(skia.Color(206,28,40) if vide else skia.Color(232,178,72) if regle else skia.Color(30,24,40,225)));cv.drawRRect(r,peint(skia.Color(255,226,150),Style=skia.Paint.kStroke_Style,StrokeWidth=4))
        if regle:q=skia.Path();q.moveTo(-19,1);q.lineTo(-5,17);q.lineTo(21,-17);cv.drawPath(q,peint(skia.Color(60,26,8),Style=skia.Paint.kStroke_Style,StrokeWidth=10,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
        else:t='?' if vide else str(i+1);cv.drawTextBlob(skia.TextBlob.MakeFromString(t,F4),-F4.measureText(t)/2,14,peint(skia.Color(255,240,214)))
        cv.restore()

def image(f):
    a=cv2.imread(f'{D}/{f:04d}.jpg')
    if a is None:return None
    p=PL[bisect.bisect_right(DEBUTS,f)-1];n=p['nom'];i=f-p['f0'];s=i/FPS;t=f/FPS;nuit=n in ETAL
    # camera : coup de zoom a la coupe, secousse amortie, tremblement
    z=1.0+(.055*np.exp(-i/2.6) if n in COUP else 0);amp=SECOUSSE.get(n,0)*np.exp(-i/3.4)+TREMBLE.get(n,0);z+=amp/W*2.4;dx,dy,ro=amp*bruit(t,0),amp*bruit(t,5),amp*.018*bruit(t,9)
    M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),ro,z*W/a.shape[1]);M[0,2]+=W/2-a.shape[1]/2+dx;M[1,2]+=H/2-a.shape[0]/2+dy
    a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    b=cv2.bilateralFilter(a,5,16,3) if nuit else a          # eclaircir la nuit ferait monter le grain
    a=b.astype(np.float32);a+=.60*(a-cv2.GaussianBlur(a,(0,0),1.7))+.16*(a-cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)))
    e=ETAL.get(n,JOUR);a=np.clip(a,0,255);L=LUT[e]
    q=(a*(1023/255)).astype(np.int32);a=np.dstack([L[q[...,k],k] for k in range(3)])
    m=(a@np.float32([.10,.60,.30]))[...,None];a=m+(a-m)*e[1]
    s6=cv2.resize(np.clip(a,0,255),(W//6,H//6),interpolation=cv2.INTER_AREA);h=np.clip(s6-(165 if nuit else 185),0,None)*1.5;h=cv2.GaussianBlur(h,(0,0),7)+.8*cv2.GaussianBlur(h,(0,0),26);a+=(.62 if nuit else .42)*cv2.resize(h,(W,H))*(1-np.clip(a,0,255)/300)
    # poussiere flottante, visible seulement la ou il y a de la lumiere
    d=np.zeros((H//3,W//3),np.float32)
    for q0,q1,q2,q3,q4 in PO:
        x=((q0+t*(.012+.03*q2)*(1 if q3>.5 else -1))%1)*W/3;y=((q1-t*(.01+.02*q4)+.012*np.sin(t*1.3+q3*9))%1)*H/3
        cv2.circle(d,(int(x*8),int(y*8)),int((.5+1.5*q2**3)*8),float(.35+.65*np.sin(t*2+q4*20)**2)*(1-.55*q2),-1,cv2.LINE_AA,3)
    d=cv2.resize(cv2.GaussianBlur(d,(0,0),.8),(W,H));lum=cv2.resize(cv2.GaussianBlur(s6,(0,0),14),(W,H));a+=d[...,None]*(18+lum*.55)*(.8 if nuit else .45)*np.float32([.8,.95,1.0])
    ca=amp*.16 if n in('cri','derriere') else 0
    if ca>1:
        for k,g in((0,-ca),(2,ca)):a[...,k]=np.roll(a[...,k],int(round(g)),1)
    a=a*(VN if nuit else VJ)+G[f%5]
    g=FLASH.get(n,0)
    if g and i<5:a=a+(255-a)*g*(1-i/5)**1.6
    a=np.clip(a,0,255).astype(np.uint8);A=np.dstack([a,np.full((H,W,1),255,np.uint8)]).copy();sf=skia.Surface(A,colorType=skia.kBGRA_8888_ColorType);cv=sf.getCanvas()
    if n in PLAQUES:plaque(cv,s,*PLAQUES[n])
    if n in('plusque','cinq'):compteur(cv,s,n)
    for t0,t1,x,y0 in SUB:
        if t0-1e-6<=t<t1-1e-6:
            u=(t-t0+1/FPS)/.13;k=.80+.20*rebond(u);T=lignes(x);y=y0-(len(T)-1)*40;cv.save();cv.translate(W/2,y);cv.scale(k,k)
            for j,l in enumerate(T):ecrit(cv,l,0,j*84,F)
            cv.restore()
    if t<PL[1]['f1']/FPS:
        x='LE MUSÉE DES LÉGENDES  ·  VITRINE 7';w=F2.measureText(x)+56;cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(W/2-w/2,176,w,62),31,31),peint(skia.Color(166,28,46,235)));cv.drawTextBlob(skia.TextBlob.MakeFromString(x,F2),W/2-w/2+28,219,peint(skia.Color(255,240,214)))
    return A[...,:3]
if OUT.endswith('.jpg'):
    fs=[int(x) for x in sys.argv[4].split(',')];I=[cv2.resize(image(f),(324,576),interpolation=cv2.INTER_AREA) for f in fs if os.path.exists(f'{D}/{f:04d}.jpg')];n=min(8,len(I));I+=[I[0]*0]*((-len(I))%n);cv2.imwrite(OUT,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
else:
    A0,B0=int(os.environ.get('DEB',0)),int(os.environ.get('FIN',N));M=[f for f in range(A0,B0) if not os.path.exists(f'{D}/{f:04d}.jpg')]
    if M:sys.exit(f'{len(M)} images manquantes, premiere {M[0]}')
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',OUT],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(int(os.environ.get('FILS',4))) as ex:
        for k in range(A0,B0,16):
            for a in ex.map(image,range(k,min(B0,k+16))):ff.stdin.write(a.tobytes())
    ff.stdin.close();sys.exit(ff.wait())
