"""Squelette geant sculpte par champs de distance (marching cubes) : crane, machoire, dents, os, cage, mains. Tout est a nous."""
from base import *
from skimage.measure import marching_cubes
def _tex_os():
    """os ancien : reseau de fissures, pores, patine ; raccordable"""
    from base import _tuile
    from scipy.spatial import cKDTree
    n=1024;y,x=np.mgrid[0:n,0:n]/n;w1,w2=_tuile(n,6,5,61)-.5,_tuile(n,6,5,62)-.5;h=.5+.42*(_tuile(n,6,6,63)-.5)+.30*(_tuile(n,40,4,64)-.5);r=np.random.default_rng(7)
    for k,l,a,am in((26,.0034,.62,.10),(150,.0022,.30,.05)):
        P=r.random((k,2));P=np.concatenate([P+[i,j] for i in(-1,0,1) for j in(-1,0,1)]);d,_=cKDTree(P).query(np.stack([(x+am*w1).ravel(),(y+am*w2).ravel()],1),k=2);e=(d[:,1]-d[:,0]).reshape(n,n);h-=a*np.exp(-(e/l)**2)*np.clip((_tuile(n,4,4,70+k)-.40)*5,0,1)
    p=_tuile(n,90,2,66);return np.clip(h-.55*np.clip((p-.66)*6,0,1)*np.clip((_tuile(n,7,3,67)-.45)*5,0,1),0,1)
TEX['os']=(lambda:_img('os',_tex_os),1.1)
from base import _img
OSM=mat('#eadcbc',.68,'os',.62,1.,.62,spec=.28);DEN=mat('#fbeec6',.26,'os',1.6,.35,.45,coat=.5);NOIR=mat('#020202',1.,spec=0);BRAISE=lum('#e6ff52',60,True)
smin=lambda a,b,k:(lambda h:b+(a-b)*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
smax=lambda a,b,k:-smin(-a,-b,k)
def ell(p,c,r):q=(p-np.array(c))/np.array(r);k0=np.linalg.norm(q,axis=-1);k1=np.linalg.norm(q/np.array(r),axis=-1)+1e-9;return k0*(k0-1)/k1
def cap(p,a,b,ra,rb=None):
    a,b=np.array(a,float),np.array(b,float);rb=ra if rb is None else rb;d=b-a;h=np.clip(((p-a)@d)/(d@d),0,1);return np.linalg.norm(p-a-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h)
def chaine(p,P,R,k=.05):
    d=None
    for i in range(len(P)-1):q=cap(p,P[i],P[i+1],R[i],R[i+1]);d=q if d is None else smin(d,q,k)
    return d
def surface(f,lo,hi,pas,det=None,cav=.10):
    """echantillonne f, maille, puis attribut v = creux sombres (salissure) ; det(p) : relief fin le long des normales"""
    ax=[np.arange(l,h+pas,pas,dtype=np.float32) for l,h in zip(lo,hi)];sh=[len(a) for a in ax];vol=np.empty(sh,np.float32)
    for i in range(0,sh[0],24):
        X=np.stack(np.meshgrid(ax[0][i:i+24],ax[1],ax[2],indexing='ij'),-1);vol[i:i+24]=f(X.astype(np.float64))
    V,F,_,_=marching_cubes(vol,0,spacing=(pas,)*3);V=V+np.array(lo);F=F[:,::-1].astype(np.int64);e=pas*.7;N=np.stack([f(V+np.eye(3)[i]*e)-f(V-np.eye(3)[i]*e) for i in range(3)],1);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    sal=1
    if det is not None:d=det(V);sal=np.clip(1+np.minimum(d,0)*20+np.maximum(d,0)*6,.25,1.15);V=V+N*d[:,None];N2=lisse3(V,F);N=N2*np.sign((N2*N).sum(1))[:,None]
    oc=np.zeros(len(V))
    for q in(.35,1,2.2):oc+=np.clip((cav*q-f(V+N*cav*q))/(cav*q),0,1)/3
    a=V[F[:,1]]-V[F[:,0]];b=V[F[:,2]]-V[F[:,0]]
    if (np.cross(a,b)*N[F[:,0]]).sum()<0:F=F[:,::-1]
    return (V,N,F),np.clip(1.08-1.35*oc,.10,1.1)*sal
def lisse3(V,F):
    fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);N=np.zeros_like(V)
    for c in range(3):np.add.at(N,F[:,c],fn)
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
def f_crane(p):
    p=p.copy();p[...,0]=np.sqrt(p[...,0]**2+1e-5);x,y,z=p[...,0],p[...,1],p[...,2]
    d=ell(p,(0,.30,.56),(.80,1.0,.80));d=smin(d,ell(p,(0,-.34,.52),(.66,.50,.52)),.22)
    d=smin(d,chaine(p,[(0,-.80,.22),(.22,-.86,.29),(.46,-.74,.27),(.64,-.52,.10)],[.10,.12,.115,.09],.08),.11)      # arcade
    d=smin(d,chaine(p,[(.64,-.52,.10),(.60,-.60,-.16),(.46,-.72,-.30)],[.085,.115,.12],.08),.06)                    # pommette
    d=smin(d,chaine(p,[(.58,-.58,-.20),(.77,-.22,-.15),(.76,.16,-.08)],[.10,.065,.075],.05),.06)                    # arc zygomatique
    d=smin(d,ell(p,(0,-.60,-.44),(.37,.36,.36)),.12);d=smin(d,cap(p,(.10,-.76,.16),(.20,-.80,-.34),.085,.13),.07)
    d=smin(d,chaine(p,[(0,-.80,.20),(0,-.90,.04),(0,-.985,-.05)],[.085,.07,.045],.04),.05)                          # nez
    d=smin(d,ell(p,(0,.35,-.18),(.42,.55,.30)),.2);d=smin(d,cap(p,(.62,.24,-.05),(.58,.18,-.38),.13,.07),.08)       # base, mastoide
    for i in range(7):                                                                                             # racines des dents
        a=.115+i*.215;d=smin(d,cap(p,(.335*math.sin(a),-.62-.31*math.cos(a),-.46),(.345*math.sin(a),-.62-.33*math.cos(a),-.70),.020,.040),.07)
    d=smax(d,-ell(p,(.325,-.93,.015),(.232,.44,.212)),.055);d=smax(d,-ell(p,(.30,-.70,.0),(.17,.42,.15)),.05)       # orbites profondes
    d=smax(d,-cap(p,(.035,-1.02,-.13),(.105,-.98,-.335),.045,.078),.035);d=smax(d,-ell(p,(.06,-.78,-.26),(.10,.22,.13)),.03)
    d=smin(d,cap(p,(0,-.90,-.36),(0,-.96,-.385),.035,.025),.03)
    d=smax(d,-ell(p,(.93,-.30,.16),(.25,.36,.36)),.12);d=smax(d,-ell(p,(.52,-.40,-.58),(.19,.30,.24)),.09)           # tempes, joues
    d=smax(d,-(z+.745),.02);return smax(d,-ell(p,(0,.0,-.62),(.24,.42,.22)),.06)
def f_mach(p):
    p=p.copy();p[...,0]=np.sqrt(p[...,0]**2+1e-5)
    d=chaine(p,[(.70,.10,-.24),(.68,.08,-.50),(.63,.0,-.86),(.50,-.34,-1.02),(.32,-.72,-1.09),(.12,-.92,-1.11),(0,-.95,-1.11)],[.075,.085,.12,.115,.125,.14,.145],.07)
    d=smin(d,ell(p,(.665,.0,-.55),(.075,.26,.42)),.08);d=smin(d,chaine(p,[(.64,-.06,-.80),(.63,-.22,-.46),(.62,-.26,-.34)],[.10,.075,.045],.06),.08)
    for i in range(7):a=.115+i*.215;d=smin(d,cap(p,(.335*math.sin(a),-.60-.31*math.cos(a),-1.04),(.335*math.sin(a),-.62-.31*math.cos(a),-.90),.055,.046),.05)
    d=smin(d,ell(p,(.09,-1.0,-1.17),(.12,.10,.09)),.07);return smax(d,-ell(p,(.36,-.98,-1.10),(.022,.12,.022)),.02)
def relief_os(e=1.,am=.010):
    def g(V):
        r=1-np.abs(bruit(V,1.3*e,2,3))*1;f=np.exp(-(bruit(V+.13*bruit(V,3*e,2,8)[:,None],.75*e,2,1)/.018)**2);pi=np.clip(bruit(V,7*e,2,5)-.25,0,1);return am*(.9*bruit(V,2.2*e,4)+.5*bruit(V,11*e,2,4)-2.4*f*(bruit(V,.6*e,1,7)>.0)-3.4*pi)
    return g
_c={}
def cachee(nom,f):
    if nom in _c:return _c[nom]
    p=f'{TMP}/{nom}.npz'
    if os.path.exists(p):z=np.load(p);r=((z['V'],z['N'],z['F']),z['c'])
    else:r=f();np.savez(p,V=r[0][0],N=r[0][1],F=r[0][2],c=r[1])
    _c[nom]=r;return r
def crane(pas=.014,det=1.):return cachee(f'crane{pas}b',lambda:surface(f_crane,(-1.05,-1.25,-.95),(1.05,1.45,1.50),pas,relief_os(1,.011*det)))
def machoire(pas=.014):return cachee(f'mach{pas}b',lambda:surface(f_mach,(-.95,-1.25,-1.35),(.95,.30,-.15),pas,relief_os(1.2,.009)))
def dents(b,haut,r=random.Random(4)):
    for i in range(-7,7):
        a=(i+.5)*.215;k=abs(i+.5);w=[.118,.092,.096,.094,.096,.112,.108][int(k)];h=[.25,.225,.265,.22,.20,.185,.17][int(k)]*(1 if haut else .9)*r.uniform(.88,1.1);X,Y=.348*math.sin(a),-.625-.335*math.cos(a)
        if not haut and i==2 or haut and i==-4:h*=.55
        V,N,F=boite(w,.085,h,.034,4,2);q=(V[:,2]/h+.5) if haut else .5-V[:,2]/h;V=V*np.stack([.72+.34*q*0+.30*(1-q) ,.62+.5*q,1+0*q],1);V[:,1]+=-.05*(1-q)**2;R=rot(0,r.uniform(-.09,.09),0)@np.eye(3);V=V@R.T;R=rot(r.uniform(-.06,.06),0,a);c=np.clip(.52+.62*(1-q),.4,1.08);b.met((V@R.T,N@R.T,F),DEN,(X,Y,(-.66-h/2+.02) if haut else (-.98+h/2-.03)),v=.10,c=c)
def os_long(L,r0,r1,m=.5,g=0,n=20):
    """os long le long de -z : tetes renflees, corps mince"""
    z=np.linspace(0,1,34);p=r0*m+(r1*m-r0*m)*z+r0*(1-m)*np.exp(-(z/.085)**2)+r1*(1-m)*np.exp(-((1-z)/.085)**2);p*=np.sqrt(np.clip(np.minimum(z,1-z)/.035,0,1));V,N,F=lathe(np.stack([np.maximum(p,1e-3),-z*L],1)[::-1],n);e=max(r0,r1);d=bruit(V/e*.35,1.2,3,g);V=V+N*(d*e*.16)[:,None];V[:,0]+=e*.5*np.sin(np.pi*np.clip(-V[:,2]/L,0,1))*.35;c=np.clip(.86+.5*d,.35,1.1);return (V,lisse(V,F),F),c
def f_vert(p):
    x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];q=np.stack([x,y,z],-1);r=np.sqrt(x**2+(y*1.15)**2);d=np.maximum(r-(.27+.35*(z/.4)**2*.35),np.abs(z)-.20)-.03
    d=smin(d,cap(q,(.10,.22,.02),(.52,.40,.06),.075,.055),.07);d=smin(d,cap(q,(0,.25,0),(0,.78,-.26),.10,.065),.09);return smax(d,-ell(q,(0,.30,0),(.10,.08,.6)),.03)
def f_bassin(p):
    x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];q=np.stack([x,y,z],-1);d=ell(q,(.98,.30,.38),(.86,.80,.92));d=np.abs(d)-.075;d=smax(d,-(y+.05-.62*z),.10);d=smax(d,-(x-.42),.08);d=smin(d,ell(q,(0,.42,-.05),(.52,.24,.72)),.12)
    d=smin(d,chaine(q,[(.98,-.05,-.28),(.62,-.40,-.62),(.12,-.50,-.62)],[.24,.13,.13],.1),.1);d=smin(d,chaine(q,[(.95,.10,-.35),(.72,.22,-1.02),(.30,-.30,-.90),(.12,-.48,-.68)],[.20,.17,.12,.11],.1),.1);return smax(d,-ell(q,(1.12,-.12,-.32),(.20,.26,.24)),.05)
def f_omop(p):
    x,y,z=p[...,0],p[...,1],p[...,2];d=smax(smax(np.abs(y-.12*np.sin(z*1.6))-.045,-(x+.55-.0*z),.05),smax(x*.80-z*.60-.62,x*.75+z*.62-.55,.1),.05);d=smax(d,-(z+1.35),.05);d=smax(d,z+.45*x-.42,.12)
    d=smin(d,chaine(p,[(-.45,.10,.22),(.30,.26,.42),(.85,.02,.62)],[.06,.09,.14],.06),.06);return smin(d,ell(p,(.62,-.05,.22),(.18,.16,.24)),.12)
def f_carpe(p):
    d=None
    for i,(x,z) in enumerate([(-.24,-.10),(-.02,-.08),(.20,-.10),(-.30,-.30),(-.10,-.30),(.09,-.31),(.28,-.30)]):q=ell(p,(x,.0,z),(.125,.12,.125));d=q if d is None else smin(d,q,.03)
    return d
SL=.40                                           # pas des vertebres
class Geant:
    """squelette articule ; pose(R,**p) place tout ; unite : le crane fait 1,6 de large, le corps debout ~20 de haut"""
    def __init__(s,restes=True,jambes=True):
        s.o={};A=lambda n,b:s.o.__setitem__(n,b.fin(n));r=random.Random(8)
        g,c=crane();b=Bati();b.met(g,OSM,v=0,c=c);dents(b,True)
        if restes:s.lance(b,(.35,.55,1.28),(.9,.35,1.5),2.6);s.fleche(b,(-.62,.2,.98),(-.8,.1,.9));s.fleche(b,(-.40,.75,1.1),(-.35,.6,1))
        for e in(-1,1):b.met(sph(.33,24,(1,.55,1)),OSM,(e*.33,-.20,.0),c=.34)
        b.met(sph(1,16,(.60,.80,.62)),OSM,(0,.30,.52),c=.2);A('crane',b);g,c=machoire();b=Bati();b.met(g,OSM,v=0,c=c);dents(b,False);A('mach',b)
        for e in(-1,1):b=Bati();b.met(sph(.05,16),BRAISE,(e*.31,-.60,.01));A(f'oeil{(e+1)//2}',b)
        gv=cachee('vertb',lambda:surface(f_vert,(-.75,-.5,-.45),(.75,1,.35),.026,relief_os(2,.012)))
        for i in range(5):
            b=Bati();b.met(gv[0],OSM,v=.05,c=gv[1]);A(f'lo{i}',b);b=Bati();
            with b.pousse(k=.74):b.met(gv[0],OSM,v=.05,c=gv[1])
            A(f'ce{i}',b)
        g,c=cachee('bassin2b',lambda:surface(f_bassin,(-2,-.9,-1.4),(2,1,1.4),.036,relief_os(1,.016)));b=Bati();b.met(g,OSM,v=0,c=c);A('bassin',b);s.thorax(restes,r)
        for e in(0,1):
            sg=e*2-1;b=Bati();g,c=os_long(3.6,.30,.27,.52,e);b.met(g,OSM,v=.03,c=c);b.met(sph(.27,18),OSM,(-sg*.12,0,.02));restes and s.petits(b,r,5,(0,0,-.3),.26,.32);A(f'hu{e}',b)
            b=Bati();g,c=os_long(2.95,.19,.25,.50,2+e);b.met(g,OSM,(.13*sg,0,0),v=.03,c=c);g,c=os_long(3.05,.24,.14,.48,4+e);b.met(g,OSM,(-.15*sg,.03,.10),v=.03,c=c);restes and s.lambeau(b,(0,.1,-.9),1.7,.5,r);A(f'av{e}',b)
            b=Bati();g,c=cachee('carpeb',lambda:surface(f_carpe,(-.5,-.2,-.5),(.5,.2,.1),.024));b.met(g,OSM,v=0,c=c)
            for i in range(4):
                g,c=os_long([1.12,1.16,1.06,.96][i],.135,.135,.55,6+i,14);b.met(g,OSM,(sg*(-.33+.215*i),0,-.40),(0,sg*(.10-.075*i),0),c=c)
            A(f'ma{e}',b)
            for i in range(5):
                for k in range(3 if i else 2):L=s.PH[i][k];b=Bati();g,c=os_long(L,.120-.018*k-.01*(i==4),.105-.022*k,.55,10+i*3+k,14);b.met(g,OSM,c=c);k==(2 if i else 1) and b.met(lathe([(0,-L-.20),(.03,-L-.12),(.07,-L+.0),(.085,-L+.12),(.05,-L+.2),(0,-L+.22)],12),mat('#4a3c28',.35,coat=.4),e and(0,0,0) or (0,0,0));A(f'd{e}{i}{k}',b)
            if jambes:
                b=Bati();g,c=os_long(5.2,.36,.40,.50,20+e);b.met(g,OSM,c=c);b.met(sph(.30,18),OSM,(-sg*.30,0,.16));A(f'fe{e}',b);b=Bati();g,c=os_long(4.5,.40,.27,.48,22+e);b.met(g,OSM,c=c);g,c=os_long(4.4,.17,.19,.5,24+e);b.met(g,OSM,(sg*.34,.12,-.1),c=c);b.met(sph(.20,14,(1,.6,1.2)),OSM,(0,-.42,.05));A(f'ti{e}',b)
                b=Bati();b.met(sph(.34,16,(.9,1.35,.8)),OSM,(0,.30,-.22))
                for i in range(5):
                    L=1.25-.08*i
                    with b.pousse((sg*(-.30+.16*i),-.10,-.22),(-1.35,0,sg*(-.10+.06*i))):g,c=os_long(L,.13,.12,.55,30+i,12);b.met(g,OSM,c=c)
                    with b.pousse((sg*(-.30+.16*i)*1.25,-.10-L,-.46),(-1.5,0,0)):g,c=os_long(.62,.11,.07,.6,36+i,12);b.met(g,OSM,c=c)
                A(f'pi{e}',b)
        for o in s.o.values():o.rotation_mode='QUATERNION'
        s.k=1
    PH=[[.62,.50],[.78,.52,.36],[.86,.60,.38],[.80,.55,.37],[.62,.42,.32]]
    def lance(s,b,p,d,L):
        d=Vector(d).normalized();q=d.to_track_quat('Z','Y').to_euler();BO=mat('#4a2e1c',.7,'bois',3,.5,.4)
        with b.pousse(p,q):b.met(cyl(.035,.03,L,10),BO,(0,0,-.2));b.met(tube([(0,0,L-.2),(.05,.02,L-.02)],[.03,.008],7),BO);b.met(cyl(.055,.055,.22,12),mat('#7a1c18',.6),(0,0,L*.62))
    def fleche(s,b,p,d):
        q=Vector(d).normalized().to_track_quat('Z','Y').to_euler()
        with b.pousse(p,q):
            b.met(cyl(.013,.013,.95,8),mat('#5c3b22',.6),(0,0,-.12))
            for a in range(3):b.met(boite(.004,.075,.24,.002,1),mat('#d8d0c0',.8),(.04*math.cos(a*2.1),.04*math.sin(a*2.1),.70),(0,0,a*2.1+PI/2))
    def petits(s,b,r,n,c,e,k):
        """vrais cranes humains pris dans la masse"""
        g,cc=cachee('petitb',lambda:surface(f_crane,(-1.05,-1.25,-.95),(1.05,1.45,1.50),.055))
        for _ in range(n):
            a=r.uniform(0,2*PI);p=Vector(c)+Vector((math.cos(a)*e,math.sin(a)*e,r.uniform(-e,e)*1.2));d=Vector((math.cos(a),math.sin(a),r.uniform(-.3,.3)))
            q=(d.to_track_quat('-Y','Z')@Euler((r.uniform(-.5,.5),r.uniform(-.8,.8),0)).to_quaternion()).to_euler()
            with b.pousse(p,q,k*r.uniform(.8,1.1)):b.met(g,OSM,v=.12,c=cc*.92)
    def lambeau(s,b,p,L,l,r):
        """etoffe dechiree pendante"""
        n,m=26,9;u=np.linspace(0,1,n);w=np.linspace(-.5,.5,m);U,W_=np.meshgrid(u,w,indexing='ij');g=r.randrange(99);bas=1-.35*np.abs(bruit(np.stack([w*7,w*0,w*0],1),1,2,g))*1.6;Z=-U*L*bas;X=W_*l*(1-.45*U)+.12*np.sin(U*4+g);Y=.10*np.sin(U*6+W_*9+g)*U+.05*np.sin(W_*22)
        V=np.stack([X,Y,Z],2).reshape(-1,3);i,j=np.meshgrid(np.arange(n-1),np.arange(m-1),indexing='ij');i,j=i.ravel(),j.ravel();k=r.random();ok=~((bruit(np.stack([i*.5,j*.9,i*0],1),.7,2,g)>.18)&(i>8));F=np.stack([i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1],1)[ok];b.met((V,lisse(V,F),F),mat('#5a1f22' if k<.5 else '#2c2a30',.95,'toile',3,.6,.5),p,(0,0,r.uniform(-1,1)))
    def thorax(s,restes,r):
        b=Bati();gv=_c['vertb'];Y=lambda z:.75*math.sin(max(0,min(1,z/4.4))*PI)*.55
        for i in range(12):
            z=.18+i*.36
            with b.pousse((0,Y(z)+.0,z),(0,0,0),.86-.012*i):b.met(gv[0],OSM,v=.05,c=gv[1])
        for i in range(12):
            z=4.15-i*.345;w=[.62,.95,1.22,1.42,1.56,1.66,1.70,1.68,1.60,1.46,1.22,.95][i];y=Y(z);dr=[.35,.55,.75,.95,1.12,1.25,1.35,1.42,1.35,1.2,.9,.6][i];fr=[-.55,-.75,-.92,-1.02,-1.08,-1.10,-1.06,-.95,-.72,-.40,.1,.4][i]
            for sg in(-1,1):
                if (i,sg) in((7,1),(4,-1)) and restes:cut=.55
                else:cut=1
                P=courbe((sg*.16,y+.18,z),(sg*w*.55,y+.62,z+.04),(sg*w*.96,y+.30,z-dr*.28),(sg*w,-.30+y*.3,z-dr*.62),(sg*w*.72,fr*.86,z-dr*.92),*([(sg*.24,fr,z-dr*(.92 if i<3 else .74)+.02)] if i<9 else []),n=9);P=P[:max(8,int(len(P)*cut))];t=np.linspace(0,1,len(P));R=(.092+.03*np.exp(-((1-t)/.1)**2)+.02*np.exp(-(t/.08)**2))*(1+.13*bruit(np.c_[t*7+i,t*0+sg,t*0],1,2,i));V,N,F=tube(P,R,12);C=P.mean(0)*[0,1,1];V=V+N*(.022*bruit(V,2.6,3,i))[:,None];q=V-0;k=np.clip(.62+.55*((V-C)*N).sum(1)/(np.linalg.norm(V-C,axis=1)+1e-6),.28,1.05);b.met((V,lisse(V,F),F),OSM,v=.09,c=k)
        P=[(0,-.58,3.95),(0,-.86,3.35),(0,-1.04,2.6),(0,-1.12,1.95),(0,-1.08,1.55)];V,N,F=tube(courbe(*P,n=7),np.interp(np.linspace(0,1,29),[0,.12,.3,.85,1],[.30,.34,.20,.24,.07]),16);V=V*[1,1,1];b.met((V,N,F),OSM)
        g,c=cachee('omopc',lambda:surface(f_omop,(-.8,-.5,-1.6),(1.2,.6,1.0),.032,relief_os(1.3,.014)))
        for sg in(-1,1):
            V,N,F=g
            if sg<0:V=V*[-1,1,1];N=N*[-1,1,1];F=F[:,::-1]
            b.met((V,N,F),OSM,(sg*1.30,.92,3.35),(.12,0,sg*.30),v=0,c=c);P=courbe((sg*.16,-.62,3.98),(sg*.75,-.72,4.22),(sg*1.4,-.05,4.22),(sg*2.02,.45,4.06),n=9);b.met(tube(P,np.interp(np.linspace(0,1,len(P)),[0,.3,.7,1],[.17,.11,.10,.16]),12),OSM)
        if restes:
            s.petits(b,r,9,(0,.55,3.6),.55,.33);s.petits(b,r,7,(1.75,.5,3.8),.30,.30);s.petits(b,r,7,(-1.75,.5,3.8),.30,.30);s.petits(b,r,8,(0,.5,1.2),.42,.30)
            for p,L,l in[((1.1,-.9,2.9),2.8,.8),((-1.25,-.6,2.4),3.4,.9),((.4,-1.1,1.6),2.2,.6),((-1.9,.3,4.05),2.6,.7),((1.8,.6,4.0),3.2,.9),((-.5,-1.0,1.9),1.8,.5)]:s.lambeau(b,p,L,l,r)
            s.lance(b,(1.2,.7,3.9),(.6,.8,1.3),4.2);s.lance(b,(-1.0,.9,3.7),(-.5,1,1.1),3.6);s.lance(b,(-1.4,.7,3.2),(-1.2,.9,.8),3.0)
            for p,d in[((.9,-1.0,2.8),(.4,-1,.2)),((-.7,-1.05,2.3),(-.3,-1,.3)),((1.5,-.3,3.0),(1,-.5,.3))]:s.fleche(b,p,d)
        s.o['thorax']=b.fin('thorax')
    def pose(s,p=(0,0,0),r=(0,0,0),k=1.,lomb=(0,0,0),thor=(0,0,0),cou=(0,0,0),tete=(0,0,0),mach=.0,bras=(None,None),doigts=((.35,.35),(.35,.35)),jambes=None,yeux=1.,etale=(.08,.08),gt=1.25):
        """angles en radians ; bras : ((epaule),(coude),(poignet)) en FK, ou dict(but=point monde du poignet, pole=direction du coude, main=euler monde)"""
        M=lambda p=(0,0,0),r=(0,0,0),k=1:Matrix.LocRotScale(Vector(p),Euler(r),Vector((k,)*3));P={};R=M(p,r,k);s.k=k;P['bassin']=R;c=R@M((0,.35,.62));q=[x/5 for x in lomb]
        for i in range(5):P[f'lo{i}']=c@M((0,0,.2));c=c@M((0,0,SL),q)
        T=c@M((0,0,-.05),thor);P['thorax']=T;c=T@M((0,0,4.42));q=[x/5 for x in cou]
        for i in range(5):P[f'ce{i}']=c@M((0,0,.14));c=c@M((0,-.04,.285),q)
        C=c@M((0,-.32*gt,.42*gt),tete,gt);P['crane']=C
        for e in(0,1):P[f'oeil{e}']=C@M(k=max(1e-3,yeux)) if 0 else C
        a=mach;J=Vector((0,.10,-.24));P['mach']=C@Matrix.Translation(J)@Euler((a,0,0)).to_matrix().to_4x4()@Matrix.Translation(-J)@M((0,-.03*a,.075-.10*min(1,a*4)));ob=lambda o,m:P.__setitem__(o,m)
        for e in(0,1):
            sg=e*2-1;E=T@Vector((sg*2.12,.42,3.66));b=bras[e] or ((-.15,0,sg*.12*0),(-.25,0,0),(0,0,0))
            if isinstance(b,dict):
                L1,L2=3.6*k,3.1*k;D_=Vector(b['but'])-E;d=min(D_.length,(L1+L2)*.999);u=D_.normalized();a1=(L1*L1+d*d-L2*L2)/(2*L1*d);h=math.sqrt(max(0,1-a1*a1));po=Vector(b.get('pole',(sg,.4,-.3)));po=(po-u*po.dot(u)).normalized();K=E+u*(a1*L1)+po*(h*L1);W_=E+u*d
                def ax(o,z,y):z=z.normalized();x=y.cross(z).normalized();y=z.cross(x);m=Matrix((x,y,z)).transposed().to_4x4();return Matrix.Translation(o)@m@Matrix.Scale(k,4)
                P[f'hu{e}']=ax(E,E-K,-po);P[f'av{e}']=ax(K,K-W_,-po);H=Matrix.Translation(W_)@Euler(b['main']).to_matrix().to_4x4()@Matrix.Scale(k,4)
            else:
                m=T@M((sg*2.12,.42,3.66),b[0]);P[f'hu{e}']=m;m=m@M((0,0,-3.6),b[1]);P[f'av{e}']=m;H=m@M((0,0,-3.12),b[2])
            H=H@Matrix.Scale(1.32,4);P[f'ma{e}']=H;f1,f2=doigts[e];et=etale[e]
            for i in range(5):
                if i==0:m=H@M((-sg*.36,-.0,-.32),(f1*.5+.15,-sg*(-.75-et),sg*.5*0))
                else:L=[0,1.12,1.16,1.06,.96][i];an=sg*(.10-.075*(i-1));m=H@M((sg*(-.33+.215*(i-1))-math.sin(an)*L,0,-.40-L*math.cos(an)),(f1*(.8+.12*i),sg*(et*(2.4-i)+.10-.075*(i-1)),0))
                for j in range(3 if i else 2):P[f'd{e}{i}{j}']=m;m=m@M((0,0,-s.PH[i][j]+.02),(f2*(1.1 if j==0 else .8),0,0))
            if f'fe{e}' in s.o:
                h,g,pi=jambes[e] if jambes else (0,0,0);m=R@M((sg*1.12,-.12,-.34),(h,0,0));P[f'fe{e}']=m;m=m@M((0,0,-5.2),(g,0,0));P[f'ti{e}']=m;P[f'pi{e}']=m@M((0,0,-4.55),(pi,0,0))
        for n,m in P.items():
            o=s.o.get(n)
            if o:l,q,z=m.decompose();o.location=l;q.make_compatible(o.rotation_quaternion);o.rotation_quaternion=q;o.scale=z
        s.P=P;return s
    def tete_a(s,but):
        """deplace tout le squelette pour que le crane occupe la matrice monde donnee"""
        A=but@s.P['crane'].inverted()
        for o in s.tous():
            l,q,z=(A@Matrix.LocRotScale(o.location,o.rotation_quaternion,o.scale)).decompose();o.location=l;q.make_compatible(o.rotation_quaternion);o.rotation_quaternion=q;o.scale=z
    def yeux(s,v):next(n for n in BRAISE.node_tree.nodes if n.type=='EMISSION').inputs[1].default_value=34*v
    def tous(s):return list(s.o.values())
    def cle(s,f):
        for o in s.tous():o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_quaternion',frame=f);o.keyframe_insert('scale',frame=f)
