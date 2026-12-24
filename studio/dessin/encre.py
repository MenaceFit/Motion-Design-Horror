"""Boite a dessin 2D « encre et lumiere » : formes peintes sans contour, ombre et lisere calcules piece par piece, carte de lumiere multipliee, bords tremblants. Repere 1080x1920."""
import skia,numpy as np,cv2,math,os
from contextlib import contextmanager
W,H=1080,1920;ICI=os.path.dirname(os.path.abspath(__file__));pi=math.pi;sin,cos=math.sin,math.cos
def K(h,a=1.):return skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16),int(255*max(0,min(1,a))))
def mel(a,b,u):return '#'+''.join('%02x'%round(int(a[i:i+2],16)*(1-u)+int(b[i:i+2],16)*u) for i in(1,3,5))
def pt(c,a=1.,flou=0,trait=0,**k):
    p=skia.Paint(AntiAlias=True,Color=K(c,a),**k)
    if trait:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(trait);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if flou:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,flou))
    return p
# --- temps
def seg(t,a,b):return max(0.,min(1.,(t-a)/(b-a)))
def dx(u):return u*u*(3-2*u)
def ex(u):return 1 if u>=1 else 1-2**(-10*u)
def dep(u,k=1.7):return 1+(k+1)*(u-1)**3+k*(u-1)**2
def mix(a,b,u):return a+(b-a)*u
def h(*a):x=sin(sum(v*k for v,k in zip(a,(127.1,311.7,74.7,269.5))))*43758.5453;return x-math.floor(x)
# --- traces
def bl(P,ferme=True,k=.5):
    """courbe lisse par tous les points ; un point (x,y,1) est un angle vif"""
    p=skia.Path();n=len(P);q=lambda i:P[i%n] if ferme else P[max(0,min(n-1,i))]
    p.moveTo(*q(0)[:2])
    for i in range(n if ferme else n-1):
        a,b,c,d=q(i-1),q(i),q(i+1),q(i+2);vb=0 if len(b)>2 else k/3*2;vc=0 if len(c)>2 else k/3*2
        p.cubicTo(b[0]+(c[0]-a[0])*vb/2,b[1]+(c[1]-a[1])*vb/2,c[0]-(d[0]-b[0])*vc/2,c[1]-(d[1]-b[1])*vc/2,c[0],c[1])
    if ferme:p.close()
    return p
def poly(P):p=skia.Path();p.addPoly([skia.Point(*a) for a in P],True);return p
def cer(x,y,r,ry=None):p=skia.Path();p.addOval(skia.Rect.MakeLTRB(x-r,y-(ry or r),x+r,y+(ry or r)));return p
def bo(x,y,l,ha,r=0):p=skia.Path();p.addRoundRect(skia.Rect.MakeXYWH(x,y,l,ha),r,r);return p
def tube(P,r0,r1,n=14,rm=None):
    """membre ou meche : axe lisse, rayon de r0 a r1 (rm au milieu)"""
    P=[np.array(p,float) for p in P];m=len(P)-1;A=[]
    for i in range(m*n+1):
        u=i/n;j=min(m-1,int(u));f=u-j;a,b,c,d=P[max(0,j-1)],P[j],P[j+1],P[min(m,j+2)]
        A.append(.5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    A=np.array(A);T=np.gradient(A,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-6;N=np.stack([-T[:,1],T[:,0]],1);u=np.linspace(0,1,len(A))[:,None]
    r=r0+(r1-r0)*u if rm is None else np.where(u<.5,r0+(rm-r0)*dxv(u*2),rm+(r1-rm)*dxv(u*2-1))
    p=poly(np.concatenate([A+N*r,(A-N*r)[::-1]]).tolist())
    for c,q in((A[0],r0),(A[-1],r1)):
        if q>1.5:p=skia.Op(p,cer(c[0],c[1],q),skia.kUnion_PathOp) or p
    return p
def dxv(u):u=np.clip(u,0,1);return u*u*(3-2*u)
GR=skia.Rect.MakeLTRB(-4000,-4000,5000,6000)
def hors(p,x,y):q=skia.Path(p);q.offset(x,y);q.setFillType(skia.PathFillType.kInverseWinding if q.getFillType()==skia.PathFillType.kWinding else skia.PathFillType.kInverseEvenOdd);return q
def pi_(cv,p,c,omb=None,li=None,flou=7,a=1.):
    """une piece peinte. omb=(dx,dy,couleur) : ombre du cote (dx,dy) ; li=(dx,dy,couleur) : lisere de lumiere venant de (dx,dy)"""
    cv.drawPath(p,pt(c,a))
    if omb or li:
        cv.save();cv.clipPath(p,skia.ClipOp.kIntersect,True)
        if omb:
            q=hors(p,-omb[0],-omb[1]);cv.drawPath(q,pt(omb[2],1,flou));cv.drawPath(q,pt(omb[2],.5,flou*4))
        if li:cv.drawPath(hors(p,-li[0],-li[1]),pt(li[2],1,1.6))
        cv.restore()
def trait(cv,P,c,l,a=1.,flou=0):cv.drawPath(bl(P,False) if len(P)>2 else bl(P,False,0),pt(c,a,flou,l))
@contextmanager
def en(cv,x=0,y=0,s=1,r=0,sx=1,sy=1):cv.save();cv.translate(x,y);cv.rotate(r);cv.scale(s*sx,s*sy);yield;cv.restore()
@contextmanager
def vue(cv,x=540,y=960,z=1,p=1,r=0):cv.save();cv.translate(540,960);cv.rotate(r);q=1+(z-1)*p;cv.scale(q,q);cv.translate(-540-(x-540)*p,-960-(y-960)*p);yield;cv.restore()
@contextmanager
def couche(cv,a=1.,mode=None,flou=0,teinte=None):
    p=skia.Paint(Alphaf=max(0,min(1,a)))
    if mode is not None:p.setBlendMode(mode)
    if flou:p.setImageFilter(skia.ImageFilters.Blur(flou,flou))
    if teinte:p.setColorFilter(skia.ColorFilters.Blend(K(teinte),skia.BlendMode.kModulate))
    cv.saveLayer(None,p);yield;cv.restore()
def rad(x,y,r,c,a=1.,c2=None,milieu=.42):return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),r,[K(c,a),K(c,a*.42),K(c,0)],[0,milieu,1]))
def deg(x0,y0,x1,y1,C,pos=None):return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[K(*c) if isinstance(c,tuple) else K(c) for c in C],pos))
@contextmanager
def lumiere(cv,amb):
    """carte de lumiere : tout ce qui y est peint s'ajoute a l'ambiance, puis multiplie l'image"""
    cv.saveLayer(None,skia.Paint(BlendMode=skia.BlendMode.kMultiply));cv.drawRect(GR,pt(amb));cv.saveLayer(None,skia.Paint(BlendMode=skia.BlendMode.kPlus));yield;cv.restore();cv.restore()
def halo(cv,x,y,r,c,a):p=rad(x,y,r,c,a);p.setBlendMode(skia.BlendMode.kPlus);cv.drawRect(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),p)
def goutte(cv,x,y,s,c='#bfeaf2'):
    with en(cv,x,y,s):cv.drawPath(bl([(0,-20,1),(9,2),(0,12),(-9,2)]),pt(c));cv.drawPath(cer(-3,3,2.5),pt('#ffffff'))
def vapeur(cv,x,y,t,s=1,a=.35,c='#fff1d8',g=0):
    for i in range(3):
        u=(t*.32+i/3+g)%1;q=x+(14*sin(t*1.6+i*2+g*9)+10*(i-1))*s
        cv.drawPath(tube([(q,y-30*u*s),(q+16*s*sin(t*1.3+i),y-(70+60*u)*s),(q-14*s*sin(t+i*2),y-(120+110*u)*s)],2*s,9*s,rm=11*s),pt(c,a*sin(pi*u),7*s))
# --- finition : bords tremblants a 12 poses/s, grain, vignette
_r=np.random.default_rng(3);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def _b(n,s):a=cv2.GaussianBlur(cv2.resize(_r.normal(0,1,(H//n,W//n)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),s);return a/a.std()
DEPL=[(xx+_b(9,3)*.55+_b(40,9)*1.1,yy+_b(9,3)*.55+_b(40,9)*1.1) for _ in range(5)]
GRAIN=[(cv2.resize(_r.normal(0,1,(H*2//3,W*2//3)).astype(np.float32),(W,H))*1.)[...,None] for _ in range(6)]
PAP=(_b(3,1)*.6+_b(16,5)*.6+_b(90,20)*.8)[...,None]*.013
VIG=(1-.42*np.clip(((xx-540)/820)**2+((yy-900)/1250)**2-.22,0,1.3))[...,None]
def finition(a,f,flash=0,fondu=1):
    a=cv2.remap(a,*DEPL[(f//2)%5],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    s=cv2.resize(a,(W//6,H//6),interpolation=cv2.INTER_AREA);g=np.clip(s-150,0,None);a+=cv2.resize(.55*cv2.GaussianBlur(g,(0,0),5)+.5*cv2.GaussianBlur(g,(0,0),22),(W,H))*(1-a/330)
    l=a.mean(2,keepdims=True)/255;a=a*(1+PAP)*VIG+GRAIN[f%6]*(3+9*l*(1-l)*2.2)
    a=a*.965+np.float32([14,8,7])*(1-l)
    if flash:a+=(255-a)*flash
    return np.clip(a*fondu,0,255).astype(np.uint8)
