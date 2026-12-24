"""Montage de la serie « Dans mon immeuble » : poses a 12 i/s tenues deux images, etalonnage, grain, sous-titres par personnage.
python montage_immeuble.py <dossier images> <temps.json> sortie.mp4 | planche.jpg [poses]   (DEB et FIN en poses : un segment)"""
import sys,json,os,subprocess,bisect,numpy as np,cv2,skia
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
D,J,OUT=sys.argv[1:4];P=json.load(open(J));FPS=P['fps'];N=P['images'];W,H=1080,1920
ICI=os.path.dirname(os.path.abspath(__file__));PL=P['plans'];DEBUTS=[p['f0'] for p in PL]
def police(g,t):
    f=skia.Font(skia.Typeface.MakeFromFile(f'{ICI}/../studio/polices/poppins-{g}.ttf'),t);f.setEdging(skia.Font.Edging.kAntiAlias);f.setSubpixel(True);return f
F,F2,FG=police(700,88),police(700,34),police(700,150)
C=lambda r,g,b,a=255:skia.Color(r,g,b,a)
CREME,CORAIL,LILAS,GLACE,OR=C(255,248,232),C(255,138,110),C(222,190,255),C(176,236,246),C(255,206,96)
# une couleur par voix : creme = Mina raconte ; corail = Mina parle ; lilas = Mamie ; glace = la dame
VOIX={'viens':LILAS,'pasmaint':CORAIL,'crie':CORAIL,'frappe':CORAIL}
MOTS={'meurt':CORAIL,'toujours':OR,'lendemain.':CORAIL,'94':OR,'ans.':OR,'poisson':OR,'rouge.':OR,'même':OR,'paillasson.':OR,'langue.':OR,'trois':LILAS,'tasses.':LILAS,'vivante.':OR,'gagné.':OR,'vide.':GLACE,'prévient.':GLACE,'fils.':OR,'nuit.':OR,'chaise.':CORAIL,'savait.':LILAS,'dame.':GLACE,'« Pardon. »':GLACE,'Pardon.':GLACE,'ouvert.':OR,'deux.':OR,'soir.':OR,'elle.':LILAS,'moi.':CORAIL}
SANS={'croise','pleure','apres','seule','avant','viens','crie','pasmaint'}      # plans ou la couleur d'un mot serait un contresens
Y=dict(pleure=1500,tourne=1610,toujours=1500,poisson=1010,tapis=470,escalier=400,dessous=640,crie=330,frappe=310,tasses=250,savait=1640,viens=1480,fin=1640,chaise=1600)
Y0=1600
SUB=[]
for p in PL:
    s=p['sub']
    for i,(a,t) in enumerate(s):SUB.append((p['f0']/FPS+a,(p['f0']/FPS+s[i+1][0]) if i+1<len(s) else p['f1']/FPS,t,Y.get(p['nom'],Y0),p['nom']))
# etalonnage : gamma, saturation, contraste, ombres (BVR), lumieres (BVR)
NUIT=(.88,1.06,.20,(16,7,2),(-10,0,6));CUIS=(1.02,.95,.16,(16,6,2),(-8,-3,-4));AUBE=(.93,1.0,.12,(10,4,6),(-10,0,6));SOIR=(.80,1.0,.16,(20,8,4),(-4,0,4));EXT=(.80,1.12,.12,(24,10,4),(-10,0,8))
ETAL={p['nom']:EXT if 'f' in p['lieux'] else CUIS if 'c' in p['lieux'] else NUIT for p in PL}
ETAL.update({k:SOIR for k in('fauteuil','seule','enleve','ouvre','avant','calin')});ETAL.update({k:AUBE for k in('matin','gagne')})
FLASH={'manque':.55,'matin':.5};SECOUSSE={'crie':[(26,.05),(20,1.15),(34,2.0)],'chaise':[(12,1.2)],'pasmaint':[(12,.02)],'tapis':[(12,1.2)],'tourne':[(10,1.05)],'pons':[(8,1.62)],'frappe':[(6,.02),(6,.19),(6,.36)]};COUP=('langue','poisson','roux','deux_y','deux_m','pasmaint','crie','gagne','mina')
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);V=(1-.34*np.clip(((xx-W/2)/(W*.74))**2+((yy-H*.46)/(H*.64))**2-.24,0,1.2)**1.15)[...,None]
G=[cv2.resize(np.random.default_rng(i).normal(0,1.9,(H//2,W//2)).astype(np.float32),(W,H))[...,None] for i in range(6)]
X=np.linspace(0,1,1024,dtype=np.float32)
def courbe(e):
    g,_,c,o,l=e;y=X**g;y=y*(1-c)+c*(y*y*(3-2*y));return np.stack([np.clip(y*255+o[k]*(1-y)**3*np.minimum(1,y*9+.25)+l[k]*y*y,0,255) for k in range(3)],1).astype(np.float32)
LUT={e:courbe(e) for e in set(ETAL.values())};PO=np.random.default_rng(7).random((60,5))
def bruit(t,k):return np.sin(t*37.1+k*1.7)*.5+np.sin(t*61.7+k*4.1)*.3+np.sin(t*23.3+k*2.9)*.4
def peint(c,**k):return skia.Paint(AntiAlias=True,Color=c,**k)
def lignes(t,f=F,L=940):
    if f.measureText(t)<L:return[t]
    m=t.split(' ');k=min(range(1,len(m)),key=lambda k:abs(f.measureText(' '.join(m[:k]))-f.measureText(' '.join(m[k:]))));return[' '.join(m[:k]),' '.join(m[k:])]
def ecrit(cv,t,y,f,base,nom,q,ep=15,tremble=0):
    """lettres decoupees : chaque mot est pose un peu de travers, repose a chaque image comme les marionnettes"""
    m=t.split(' ');e=f.measureText(' ');l=[f.measureText(w) for w in m];x=-(sum(l)+e*(len(m)-1))/2;B=[]
    for i,w in enumerate(m):
        r=np.random.default_rng(q//2*97+i*13+len(t));B.append((skia.TextBlob.MakeFromString(w,f),x,r.uniform(-1.6,1.6)*(1+tremble),r.uniform(-.55,.55)*(1+tremble),l[i],MOTS.get(w,base) if base==CREME and nom not in SANS else base));x+=l[i]+e
    for pa,dy in((peint(C(0,0,0,150),Style=skia.Paint.kStroke_Style,StrokeWidth=ep*1.9,StrokeJoin=skia.Paint.kRound_Join,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,13)),9),(peint(C(34,20,34),Style=skia.Paint.kStroke_Style,StrokeWidth=ep,StrokeJoin=skia.Paint.kRound_Join),3),(None,0)):
        for b,px,jy,ro,w,c in B:cv.save();cv.translate(px+w/2,y+dy+jy);cv.rotate(ro);cv.drawTextBlob(b,-w/2,0,pa or peint(c));cv.restore()
def rebond(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def fond(f):
    """une pose, etalonnee, sans grain ni texte"""
    a=cv2.imread(f'{D}/{f:04d}.jpg')
    if a is None:return None
    p=PL[bisect.bisect_right(DEBUTS,f)-1];n=p['nom'];i=f-p['f0'];s=i/FPS;t=f/FPS
    amp=sum(g*np.exp(-(s-t0)*7) for g,t0 in SECOUSSE.get(n,()) if s>=t0-1e-3);z=1.004+(.045*np.exp(-i/1.4) if n in COUP else 0)+amp/W*2.4;dx,dy,ro=amp*bruit(t,0),amp*bruit(t,5),amp*.018*bruit(t,9)
    M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),ro,z*W/a.shape[1]);M[0,2]+=W/2-a.shape[1]/2+dx;M[1,2]+=H/2-a.shape[0]/2+dy
    a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT).astype(np.float32);a+=.55*(a-cv2.GaussianBlur(a,(0,0),1.7))
    e=ETAL[n];L=LUT[e];q=(np.clip(a,0,255)*(1023/255)).astype(np.int32);a=np.dstack([L[q[...,k],k] for k in range(3)]);m=(a@np.float32([.10,.60,.30]))[...,None];a=m+(a-m)*e[1]
    s6=cv2.resize(np.clip(a,0,255),(W//6,H//6),interpolation=cv2.INTER_AREA);h=np.clip(s6-190,0,None)*1.3;h=cv2.GaussianBlur(h,(0,0),7)+.8*cv2.GaussianBlur(h,(0,0),26);a+=.5*cv2.resize(h,(W,H))*(1-np.clip(a,0,255)/300)
    d=np.zeros((H//3,W//3),np.float32)
    for q0,q1,q2,q3,q4 in PO:cv2.circle(d,(int(((q0+t*(.010+.02*q2)*(1 if q3>.5 else -1))%1)*W/3*8),int(((q1-t*(.008+.014*q4)+.012*np.sin(t*1.3+q3*9))%1)*H/3*8)),int((.5+1.3*q2**3)*8),float(.3+.6*np.sin(t*2+q4*20)**2)*(1-.55*q2),-1,cv2.LINE_AA,3)
    if 'f' not in p['lieux']:a+=cv2.resize(cv2.GaussianBlur(d,(0,0),.8),(W,H))[...,None]*(8+cv2.resize(cv2.GaussianBlur(s6,(0,0),14),(W,H))*.42)*np.float32([.85,.95,1.])
    a*=V;g=FLASH.get(n,0)
    if g and i<5:a=a+(np.float32([226,244,255])-a)*g*(1-i/5)**1.6
    if p is PL[-1]:a*=float(np.clip((p['f1']-f)/8,.0,1.))**.7          # fondu au noir de fin
    return a,p
def habille(b,f,k):
    a,p=b;n=p['nom'];q=2*f+k;t=q/(2*FPS);a=np.clip(a+G[(q*5)%6],0,255).astype(np.uint8);A=np.dstack([a,np.full((H,W,1),255,np.uint8)]).copy();sf=skia.Surface(A,colorType=skia.kBGRA_8888_ColorType);cv=sf.getCanvas();fin=PL[-1]['f1']/FPS
    for t0,t1,x,y0,nom in SUB:
        if t0-1e-6<=t<t1-1e-6:
            u=(t-t0+.5/FPS)/.15;cri=nom=='crie';al=min(1,(fin-t)/.5);f_=FG if cri else F;base=VOIX.get(nom,CREME);x=x.strip('«» ') if cri else x;T=lignes(x,f_,960 if cri else 940);h=150 if cri else 104
            if cri and f_.measureText(T[0])>980:f_=police(700,150*980/max(f_.measureText(l) for l in T))
            z=(1+.45*max(0,1-u)**2) if cri else .82+.18*rebond(u);cv.save();cv.translate(W/2,y0);cv.scale(z,z)
            if al<1:cv.saveLayerAlpha(None,int(255*max(0,al)))
            for j,l in enumerate(T):ecrit(cv,l,(j-(len(T)-1))*h if not cri else j*h,f_,base,nom,q,22 if cri else 15,3 if cri else 0)
            if al<1:cv.restore()
            cv.restore()
    ep=PL[3]['f1']/FPS;d=fin-2.6
    if t<ep or t>d:
        x='DANS MON IMMEUBLE  ·  3e ÉTAGE' if t<ep else 'DANS MON IMMEUBLE  ·  ÉPISODE 1';al=min(1,max(0,(fin-t)/.5)) if t>=ep else 1;k_=1 if t<ep else rebond((t-d)/.25);w=F2.measureText(x)+60;cv.save();cv.translate(W/2,207);cv.scale(k_,k_);cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-31,w,62),31,31),peint(C(196,58,48,int(235*al))));cv.drawTextBlob(skia.TextBlob.MakeFromString(x,F2),-w/2+30,12,peint(C(255,244,222,int(255*al))));cv.restore()
    return A[...,:3]
if OUT.endswith('.jpg'):
    I=[]
    for f in [int(x) for x in sys.argv[4].split(',')]:
        b=fond(f)
        if b:I.append(cv2.resize(habille(b,f,1),(360,640),interpolation=cv2.INTER_AREA))
    n=min(7,len(I));I+=[I[0]*0]*((-len(I))%n);cv2.imwrite(OUT,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
else:
    A0,B0=int(os.environ.get('DEB',0)),int(os.environ.get('FIN',N));M=[f for f in range(A0,B0) if not os.path.exists(f'{D}/{f:04d}.jpg')]
    if M:sys.exit(f'{len(M)} images manquantes, premiere {M[0]}')
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(2*FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',OUT],stdin=subprocess.PIPE)
    for f in range(A0,B0):
        b=fond(f)
        for k in(0,1):ff.stdin.write(habille(b,f,k).tobytes())
    ff.stdin.close();sys.exit(ff.wait())
