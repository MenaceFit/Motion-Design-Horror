"""Montage de « Sans aiguilles » : etalonnage par acte, halo, poussiere d'or, camera, lignes de vitesse, image d'impact, sous-titres.
python montage_aiguille.py <dossier images> sortie.mp4 | planche.jpg [f,f,...]   (DEB et FIN : un segment du film)"""
import sys,os,subprocess,bisect,numpy as np,cv2,skia
from concurrent.futures import ThreadPoolExecutor
from aiguille_texte import plans,soustitres,FPS,FIN
cv2.setNumThreads(1);cv2.ocl.setUseOpenCL(False)
D,OUT=sys.argv[1:3];PL=plans();N=PL[-1]['f1'];W,H=1080,1920;DEBUTS=[p['f0'] for p in PL];F0={p['nom']:p['f0'] for p in PL}
ICI=os.path.dirname(os.path.abspath(__file__))
def police(g,t):f=skia.Font(skia.Typeface.MakeFromFile(f'{ICI}/../studio/polices/poppins-{g}.ttf'),t);f.setEdging(skia.Font.Edging.kAntiAlias);f.setSubpixel(True);return f
F,FG=police(600,70),police(700,150);BLANC=skia.ColorWHITE
BAS=dict(pigeon1=1540,pigeon2=1500,pigeon3=1500,oups=1560,midi=1500,ouais=1520,attend=1500,endormi=1140)
SUB=soustitres()
# --- etalonnage : gamma, saturation, contraste, ombres (BVR), lumieres (BVR)
JOUR=(.94,1.10,.24,(14,6,2),(-12,2,9));GEL=(.94,.94,.26,(20,9,-4),(4,2,-2));HAUT=(.92,1.12,.24,(14,6,0),(-8,2,6));COMBAT=(1.06,1.16,.42,(40,12,-10),(-6,0,4));DOUX=(1.0,1.08,.32,(26,8,-4),(-8,0,4));OEIL=(1.0,1.14,.38,(36,6,-6),(-6,-2,5))
ETAL={**{k:GEL for k in('fige','croissant','oublie','attend','monte')},**{k:HAUT for k in('tour','pigeon1','pigeon2','pigeon3','corniche','seul','trotteuse')},**{k:COMBAT for k in('retard','normal','attaque','vole','rien','ouais','arrache','epee','charge','parade','glisse','saut','eclairs','coup','pause','explose')},**{k:DOUX for k in('desole','porte','vieille','combien','soixante','endormi','quica','ou','quelle')},**{k:OEIL for k in('oeil','midi','oups')}}
BB={COMBAT:(1.36,1.07,.88),DOUX:(1.22,1.04,.93),OEIL:(1.38,1.08,.90),HAUT:(1.06,1.0,.98)}                              # balance : le cuivre reste chaud, la pierre redevient claire
# --- chocs : (plan, instant, force, amortissement)
CHOCS=[('vie',.72,14,9),('pigeon3',.38,18,9),('seul',1.42,8,8),('seul',1.92,10,8),('seul',2.52,14,8),('trotteuse',0,18,5),('attaque',.34,34,8),('vole',.52,40,7),('rien',0,14,6),('arrache',.40,26,8),('epee',.30,14,8),('charge',0,26,6),('parade',.22,30,10),('parade',.70,34,10),('glisse',.50,28,9),('eclairs',.08,26,12),('eclairs',.41,28,12),('eclairs',.75,32,12),('coup',.40,46,8),('explose',.08,52,5),('soixante',1.0,6,5),('oeil',.85,20,3),('oeil',1.3,30,3),('midi',.34,40,4),('midi',1.45,18,4)]
TREMBLE=dict(retard=2,rien=4,oeil=5,midi=5,oups=3,ou=1.5);COUP=('fige','croissant','magie','vide','colis','alma','pigeon1','pigeon2','trotteuse','normal','epee','charge','quica','quelle','oups')
ECLAIR=[('arrache',.40,.45),('parade',.22,.30),('parade',.70,.34),('glisse',.50,.30),('explose',.08,.95),('vole',.52,.35),('midi',.34,.40)]
VITESSE=dict(charge=(.52,.46,.75),saut=(.55,.40,.35),glisse=(.5,.5,.35),pigeon1=(.5,.45,.28))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);R2=((xx-W/2)/(W*.74))**2+((yy-H*.47)/(H*.64))**2
VJ=(1-.17*np.clip(R2-.35,0,1.2)**1.2)[...,None];VN=(1-.42*np.clip(R2-.25,0,1.2)**1.1)[...,None]
G=[cv2.resize(np.random.default_rng(i).normal(0,1.5,(H//2,W//2)).astype(np.float32),(W,H))[...,None] for i in range(5)]
X=np.linspace(0,1,1024,dtype=np.float32)
def courbe(e):g,_,c,o,l=e;y=X**g;y=y*(1-c)+c*(y*y*(3-2*y));return np.stack([np.clip(y*255+o[k]*(1-y)**3+l[k]*y*y,0,255) for k in range(3)],1).astype(np.float32)
LUT={e:courbe(e) for e in(JOUR,GEL,HAUT,COMBAT,DOUX,OEIL)};PO=np.random.default_rng(7).random((90,5))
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
def rayons(cv,cx,cy,f,k,c=BLANC,n=70,r0=.52):
    """lignes de vitesse : des lames qui fuient le centre"""
    r=np.random.default_rng(f//2)
    for _ in range(n):
        a=r.uniform(0,2*np.pi);d=r.uniform(r0,.95)*1150;w=r.uniform(.003,.016);p=skia.Path();p.moveTo(cx+d*np.cos(a),cy+d*np.sin(a));p.lineTo(cx+2300*np.cos(a-w),cy+2300*np.sin(a-w));p.lineTo(cx+2300*np.cos(a+w),cy+2300*np.sin(a+w));p.close();cv.drawPath(p,peint(skia.ColorSetA(c,int(255*k*r.uniform(.35,1)))))
def toile(a):A=np.dstack([a,np.full((H,W,1),255,np.uint8)]).copy();return A,skia.Surface(A,colorType=skia.kBGRA_8888_ColorType)
def carton(s):
    """noir : l'horloge a repris, elle demande la suite"""
    A,sf=toile(np.zeros((H,W,3),np.uint8));cv=sf.getCanvas();k=1+.10*np.exp(-s*9);cv.translate(W/2,900);cv.scale(k,k);OR=skia.Color(226,170,84);cx=skia.Color(255,240,206)
    cv.drawCircle(0,0,372,peint(skia.Color(255,150,60,46),MaskFilter=flou(60)))
    for i in range(60):cv.save();cv.rotate(i*6);g=i%5==0;cv.drawRoundRect(skia.Rect.MakeXYWH(-(5 if g else 2),-372,10 if g else 4,44 if g else 20),2,2,peint(OR if g else skia.Color(120,92,56)));cv.restore()
    n=int(max(0,s-.02)/.5);q=max(0,s-.02)%.5;cv.save();cv.rotate(6*(n+min(1,q/.05)*1.0+(.25*np.exp(-q*22)*np.sin(q*90) if q>.05 else 0)));cv.drawRoundRect(skia.Rect.MakeXYWH(-3,-360,6,92),3,3,peint(skia.Color(236,60,48)));cv.restore()
    for l,y,f in(('PARTIE 2 ?',52,FG),):
        z=640/f.measureText(l);cv.save();cv.scale(z,z);b=skia.TextBlob.MakeFromString(l,f);cv.drawTextBlob(b,-f.measureText(l)/2,y,peint(skia.Color(255,150,60,150),MaskFilter=flou(22)));cv.drawTextBlob(b,-f.measureText(l)/2,y,peint(cx));cv.restore()
    return A[...,:3]
def image(f):
    p=PL[bisect.bisect_right(DEBUTS,f)-1];n=p['nom'];i=f-p['f0'];s=i/FPS;t=f/FPS
    if n=='noir':return carton(s)
    src=min(f,17) if n=='vie' else f;a=cv2.imread(f'{D}/{src:04d}.jpg')                                              # a .72 s le monde se fige net
    if a is None:return None
    e=ETAL.get(n,JOUR);som=e in(COMBAT,OEIL);amp=TREMBLE.get(n,0)+sum(k*np.exp(-(s-c)*d) for m,c,k,d in CHOCS if m==n and s>=c-1e-3)
    z=1+(.06*np.exp(-i/2.6) if n in COUP else 0)+amp/W*2.4;dx,dy,ro=amp*bruit(t,0),amp*bruit(t,5),amp*.018*bruit(t,9)
    M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),ro,z*W/a.shape[1]);M[0,2]+=W/2-a.shape[1]/2+dx;M[1,2]+=H/2-a.shape[0]/2+dy
    a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    a+=.50*(a-cv2.GaussianBlur(a,(0,0),1.6))+.16*(a-cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)))
    if e in BB:a=a*np.float32(BB[e])
    L=LUT[e];q=(np.clip(a,0,255)*(1023/255)).astype(np.int32);a=np.dstack([L[q[...,k],k] for k in range(3)]);m=(a@np.float32([.10,.60,.30]))[...,None];sat=e[1]
    if n=='vie' and f>=17:sat*=.38;a=a*.94+np.float32([18,8,0])
    a=m+(a-m)*sat;s6=cv2.resize(np.clip(a,0,255),(W//6,H//6),interpolation=cv2.INTER_AREA);h=np.clip(s6-(176 if som else 190),0,None)*1.5;h=cv2.GaussianBlur(h,(0,0),7)+.8*cv2.GaussianBlur(h,(0,0),26);a+=.42*cv2.resize(h,(W,H))*(1-np.clip(a,0,255)/300)
    gel=n in('fige','croissant','oublie','attend') or(n=='vie' and f>=17);tp=t*(.04 if gel else 1);d=np.zeros((H//3,W//3),np.float32);v=2.6 if som else 1.
    for q0,q1,q2,q3,q4 in PO:
        x=((q0+v*tp*(.012+.03*q2)*(1 if q3>.5 else -1))%1)*W/3;y=((q1-v*tp*(.01+.02*q4)+.012*np.sin(tp*1.3+q3*9))%1)*H/3
        cv2.circle(d,(int(x*8),int(y*8)),int((.5+1.5*q2**3)*8),float(.35+.65*np.sin(tp*2+q4*20)**2)*(1-.55*q2),-1,cv2.LINE_AA,3)
    d=cv2.resize(cv2.GaussianBlur(d,(0,0),.8),(W,H));lum=cv2.resize(cv2.GaussianBlur(s6,(0,0),14),(W,H));a+=d[...,None]*(np.float32([50,120,200]) if som else (16+lum*.45)*np.float32([.7,.92,1.0])*.5)
    ca=int(round(max(0,amp-12)*.22))
    if ca:a[...,0]=np.roll(a[...,0],-ca,1);a[...,2]=np.roll(a[...,2],ca,1)
    a=a*(VN if som else VJ)+G[f%5]
    for m_,c,g in ECLAIR:
        u=s-c
        if m_==n and 0<=u<.2:a+=(np.float32([200,235,255])-a)*g*(1-u/.2)**1.6
    if n=='vie' and 17<=f<21:a+=(np.float32([255,248,225])-a)*.55*(1-(f-17)/4)**1.5
    if n=='oeil' and s<.7:a*=.55+.45*min(1,abs(s-.35)/.35)
    j=i-round(.40*FPS)
    if n=='coup' and 0<=j<3:                                                                                          # image d'impact : encre blanche sur noir, puis l'inverse
        b=cv2.GaussianBlur(np.clip(a,0,255).max(2),(0,0),2.2);b=np.clip((b-118)*6,0,255);b=255-b if j==1 else b;a=np.dstack([b*k for k in((1,1,1) if j!=1 else(.42,.62,1))])
    A,sf=toile(np.clip(a,0,255).astype(np.uint8));cv=sf.getCanvas()
    if n=='coup' and 0<=j<3:rayons(cv,W*.5,H*.42,f*3,1,skia.ColorBLACK if j==1 else BLANC,60,.42)
    if n=='coup' and 0<=j<7:                                                                                          # le fil de la lame, d'un bord a l'autre
        k=(1-j/7)**1.4;pa=skia.Path();pa.moveTo(-60,H*.52);pa.quadTo(W/2,H*.415-30*k,W+60,H*.36);pa.quadTo(W/2,H*.415+30*k,-60,H*.52);cv.drawPath(pa,peint(skia.Color(255,190,90,int(200*k)),MaskFilter=flou(22)));cv.drawPath(pa,peint(BLANC))
    if n in VITESSE:cx,cy,k=VITESSE[n];rayons(cv,W*cx,H*cy,f,k*(.45 if n!='charge' else .6),skia.Color(255,240,214),46)
    for t0,t1,x in SUB:
        if t0-1e-6<=t<t1-1e-6:
            u=min(1,(t-t0+1/FPS)/.12);k=.88+.12*(1-(1-u)**3);T=lignes(x);y=BAS.get(n,1500)-(len(T)-1)*42;mo=x[0]=='«' or(len(T)==1 and('…' in x and x.endswith('»')));vx=mo or x in('tu n’es RIEN. »','MIDI. »');gr=1.75 if n=='midi' else 1.12 if vx else 1
            if n=='midi':y-=20
            tr=(9 if n=='midi' else 3) if vx else 0;cv.save();cv.translate(W/2+tr*bruit(t,3),y+tr*bruit(t,8));cv.scale(k*gr,k*gr)
            for j_,l in enumerate(T):ecrit(cv,l,j_*86,F,skia.Color(255,196,120) if vx else BLANC,min(1,u*1.5))
            cv.restore()
    return A[...,:3]
if __name__=='__main__':
    if OUT.endswith('.jpg'):
        fs=[int(x) for x in sys.argv[3].split(',')];fs=[f for f in fs if f>=F0['noir'] or os.path.exists(f'{D}/{f:04d}.jpg')];I=[cv2.resize(image(f),(324,576),interpolation=cv2.INTER_AREA) for f in fs];n=min(7,len(I));I+=[I[0]*0]*((-len(I))%n);cv2.imwrite(OUT,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
    else:
        A0,B0=int(os.environ.get('DEB',0)),int(os.environ.get('FIN',N));M=[f for f in range(A0,min(B0,F0['noir'])) if not os.path.exists(f'{D}/{f:04d}.jpg')]
        if M:sys.exit(f'{len(M)} images manquantes, premiere {M[0]}')
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','13','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',OUT],stdin=subprocess.PIPE)
        with ThreadPoolExecutor(int(os.environ.get('FILS',4))) as ex:
            for k in range(A0,B0,16):
                for a in ex.map(image,range(k,min(B0,k+16))):ff.stdin.write(a.tobytes())
        ff.stdin.close();sys.exit(ff.wait())
