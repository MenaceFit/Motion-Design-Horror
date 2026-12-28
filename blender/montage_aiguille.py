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
BAS=dict(dos=1540,dame=1500,oups=1560,midi=1500,ouais=1520,attend=1150,endormi=1140)
SUB=soustitres()
# --- etalonnage : gamma, saturation, contraste, ombres (BVR), lumieres (BVR)
JOUR=(.92,1.24,.30,(14,6,2),(-12,2,9));GEL=(.93,1.12,.30,(22,11,-4),(2,2,-2));HAUT=(.92,1.24,.30,(14,6,0),(-8,2,6));COMBAT=(1.0,1.24,.42,(40,12,-8),(-4,0,4));DOUX=(.98,1.16,.32,(26,8,-4),(-8,0,4));OEIL=(1.0,1.18,.38,(36,6,-6),(-6,-2,5));CHAUD=(1.02,1.08,.26,(20,6,0),(-2,0,0));NUIT=(.92,1.30,.34,(34,8,-4),(-14,0,8));VIDE=(.90,1.22,.40,(26,8,0),(-14,-2,8))
ETAL={**{k:CHAUD for k in('dragon','voisine')},**{k:GEL for k in('gele','gele2','quoi','fige','croissant','attend','monte','tour')},**{k:NUIT for k in('lune','lune2')},**{k:VIDE for k in('cadran','minuit','vide')},**{k:HAUT for k in('dos','msaut','dame','corniche','seul','derriere')},**{k:COMBAT for k in('trotteuse','mange','retard','normal','attaque','vole','rien','peur','ouais','arrache','epee','charge','parade','glisse','saut','eclairs','coup','pause','explose')},**{k:DOUX for k in('desole','porte','vieille','combien','soixante','endormi','quica','aigu','ou','quelle')},**{k:OEIL for k in('paupiere','oeil','midi','oups')}}
BB={COMBAT:(1.22,1.05,.95),DOUX:(1.18,1.05,.90),OEIL:(1.30,1.06,.93),HAUT:(1.06,1.0,.98)}                              # balance : le cuivre reste chaud, la pierre redevient claire
# --- chocs : (plan, instant, force, amortissement)
STOP=21                                                                                                                 # image du plan « stop » ou le temps s'arrete
CHOCS=[('dragon',0,16,5),('dragon',.80,34,6),('lune2',.05,10,6),('gele',.34,30,8),('gele2',.05,10,8),('cadran',.40,7,12),('cadran',.80,9,12),('cadran',1.20,11,12),('minuit',.62,46,6),('envol',0,22,7),('fleurs',0,14,8),('maisons',0,22,6),('essaie',.40,14,10),('stop',.875,26,9),('fige',0,20,7),('dos',0,14,7),('dos',.13,8,10),('dos',.455,8,10),('dos',.78,8,10),('dos',1.105,8,10),('dos',1.43,8,10),('msaut',.60,14,9),('msaut',1.22,14,9),('dame',.28,18,9),('seul',.45,8,8),('seul',.78,10,8),('seul',1.18,14,8),('trotteuse',0,22,5),('mange',.65,12,8),('mange',1.55,14,8),('attaque',.34,34,8),('vole',.52,40,7),('rien',0,14,6),('arrache',.40,26,8),('epee',.30,14,8),('charge',0,30,6),('parade',.22,30,10),('parade',.70,34,10),('glisse',.50,28,9),('eclairs',.08,26,12),('eclairs',.41,28,12),('eclairs',.75,32,12),('coup',.50,46,8),('explose',.08,52,5),('soixante',1.0,6,5),('paupiere',0,14,4),('oeil',.67,22,3),('oeil',1.02,30,3),('midi',.30,40,4),('midi',1.29,18,4)]
TREMBLE=dict(retard=2,rien=4,oeil=5,midi=5,oups=3,ou=1.5,dragon=4);COUP=('voisine','lune','gele','cadran','moi','essaie','vide','colis','quoi','fige','croissant','alma','alma2','msaut','dame','trotteuse','mange','normal','peur','epee','charge','quica','quelle','oups')
ECLAIR=[('minuit',.62,.95),('envol',0,.7),('fleurs',0,.35),('maisons',0,.35),('stop',.875,.75),('fige',0,.45),('gele',.34,.5),('arrache',.40,.45),('parade',.22,.30),('parade',.70,.34),('glisse',.50,.30),('explose',.08,.95),('vole',.52,.35),('midi',.30,.40),('charge',0,.4)]
VITESSE=dict(voisine=(.5,.42,.40),dos=(.5,.42,.22),msaut=(.5,.45,.25),monte=(.5,.4,.35),charge=(.52,.46,.75),saut=(.55,.40,.35),glisse=(.5,.5,.35),maisons=(.5,.45,.22))
FILE=dict(voisine=(1,0),lune=(-1,0),gele=(1,0),cadran=(0,1),envol=(0,-1),fleurs=(0,1),maisons=(0,-1),essaie=(1,0),colis=(-1,0),stop=(0,-1),croissant=(1,0),tour=(0,-1),attend=(-1,0),almahaut=(0,-1),dos=(0,-1),msaut=(1,0),dame=(-1,0),mange=(1,0),vole=(1,0),glisse=(-1,0),saut=(0,-1),eclairs=(1,0),quica=(1,0))   # coupes filees : sens du mouvement
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);R2=((xx-W/2)/(W*.74))**2+((yy-H*.47)/(H*.64))**2
VJ=(1-.17*np.clip(R2-.35,0,1.2)**1.2)[...,None];VN=(1-.42*np.clip(R2-.25,0,1.2)**1.1)[...,None]
G=[cv2.resize(np.random.default_rng(i).normal(0,1.5,(H//2,W//2)).astype(np.float32),(W,H))[...,None] for i in range(5)]
X=np.linspace(0,1,1024,dtype=np.float32)
def courbe(e):g,_,c,o,l=e;y=X**g;y=y*(1-c)+c*(y*y*(3-2*y));return np.stack([np.clip(y*255+o[k]*(1-y)**3+l[k]*y*y,0,255) for k in range(3)],1).astype(np.float32)
LUT={e:courbe(e) for e in(JOUR,GEL,HAUT,COMBAT,DOUX,OEIL,NUIT,VIDE,CHAUD)};PO=np.random.default_rng(7).random((90,5))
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
    a=cv2.imread(f'{D}/{f:04d}.jpg')
    if a is None:return None
    e=ETAL.get(n,JOUR);som=e in(COMBAT,OEIL);amp=TREMBLE.get(n,0)+sum(k*np.exp(-(s-c)*d) for m,c,k,d in CHOCS if m==n and s>=c-1e-3)
    z=1+(.06*np.exp(-i/2.6) if n in COUP else 0)+amp/W*2.4;dx,dy,ro=amp*bruit(t,0),amp*bruit(t,5),amp*.018*bruit(t,9)
    M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),ro,z*W/a.shape[1]);M[0,2]+=W/2-a.shape[1]/2+dx;M[1,2]+=H/2-a.shape[0]/2+dy
    a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    su=p['f1']-1-f;ns=PL[min(len(PL)-1,PL.index(p)+1)]['nom'];wi=FILE.get(n) if i<2 else FILE.get(ns) if su==0 else None
    if wi:                                                                                                            # coupe filee : l'image part dans un sens, la suivante arrive du meme
        kf=(1,.42)[i] if i<2 else .75;sg=(1 if i<2 else -1)*230*kf;a=cv2.warpAffine(a,np.float32([[1,0,wi[0]*sg],[0,1,wi[1]*sg]]),(W,H),borderMode=cv2.BORDER_REFLECT);b_=max(3,int(330*kf));a=cv2.blur(a,(b_,1) if wi[0] else(1,b_))
    a+=.50*(a-cv2.GaussianBlur(a,(0,0),1.6))+.16*(a-cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)))
    if n=='mange':a*=.90
    if e in BB:a=a*np.float32(BB[e])
    L=LUT[e];q=(np.clip(a,0,255)*(1023/255)).astype(np.int32);a=np.dstack([L[q[...,k],k] for k in range(3)]);m=(a@np.float32([.10,.60,.30]))[...,None];sat=e[1]
    if n=='stop' and i>=STOP:w=min(1,(i-STOP)/3);sat*=1-.08*w;a=a*(1-.08*w)+np.float32([24,12,-4])*w
    a=m+(a-m)*sat;s6=cv2.resize(np.clip(a,0,255),(W//6,H//6),interpolation=cv2.INTER_AREA);h=np.clip(s6-(176 if som else 190),0,None)*1.5;h=cv2.GaussianBlur(h,(0,0),7)+.8*cv2.GaussianBlur(h,(0,0),26);a+=.42*cv2.resize(h,(W,H))*(1-np.clip(a,0,255)/300)
    gel=n in('quoi','fige','croissant','attend','monte') or(n=='stop' and i>=STOP);tp=t*(.04 if gel else 1);d=np.zeros((H//3,W//3),np.float32);v=2.6 if som else 1.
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
    if n=='oeil' and s<.55:a*=.55+.45*min(1,abs(s-.27)/.27)
    j=i-round(.50*FPS)
    if n=='coup' and 0<=j<3:                                                                                          # image d'impact : encre blanche sur noir, puis l'inverse
        b=cv2.GaussianBlur(np.clip(a,0,255).max(2),(0,0),2.2);b=np.clip((b-118)*6,0,255);b=255-b if j==1 else b;a=np.dstack([b*k for k in((1,1,1) if j!=1 else(.42,.62,1))])
    A,sf=toile(np.clip(a,0,255).astype(np.uint8));cv=sf.getCanvas()
    if n=='coup' and 0<=j<3:rayons(cv,W*.5,H*.42,f*3,1,skia.ColorBLACK if j==1 else BLANC,60,.42)
    if n=='coup' and 0<=j<7:                                                                                          # le fil de la lame, d'un bord a l'autre
        k=(1-j/7)**1.4;pa=skia.Path();pa.moveTo(-60,H*.52);pa.quadTo(W/2,H*.415-30*k,W+60,H*.36);pa.quadTo(W/2,H*.415+30*k,-60,H*.52);cv.drawPath(pa,peint(skia.Color(255,190,90,int(200*k)),MaskFilter=flou(22)));cv.drawPath(pa,peint(BLANC))
    if n in VITESSE:cx,cy,k=VITESSE[n];rayons(cv,W*cx,H*cy,f,k*(.45 if n!='charge' else .6),skia.Color(255,240,214),46)
    for t0,t1,x in SUB:
        if t0-1e-6<=t<t1-1e-6:
            u=min(1,(t-t0+1/FPS)/.12);k=.88+.12*(1-(1-u)**3);T=lignes(x);y=BAS.get(n,1500)-(len(T)-1)*42;mo=x[0]=='«' or(len(T)==1 and('…' in x and x.endswith('»')));vx=mo or x in('tu n’es RIEN. »','MIDI. »');gd=x in('EXPLOSE !','le TEMPS.','la LUNE.');gr=1.75 if n=='midi' else 1.45 if gd else 1.12 if vx else 1.04
            if n=='midi':y-=20
            tr=(9 if n=='midi' else 3) if vx else 0;cv.save();cv.translate(W/2+tr*bruit(t,3),y+tr*bruit(t,8));cv.scale(k*gr,k*gr)
            for j_,l in enumerate(T):ecrit(cv,l,j_*86,F,skia.Color(255,196,120) if vx else skia.Color(255,214,64) if gd else BLANC,min(1,u*1.5))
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
