"""Matieres v2 : tissus a motif, cuir, bois peint ecaille, coutures et liseres. Tout est genere, aucune image de tiers."""
from base import *
from base import _img,_tuile
import cv2
n_=1024
_pr=prisme
def prisme(poly,h,b=.02):
    """prisme dont le contour est remis dans le bon sens (sinon la face devient noire)"""
    p=np.array(poly,float);q=np.roll(p,-1,0);return _pr(poly if (p[:,0]*q[:,1]-q[:,0]*p[:,1]).sum()>0 else poly[::-1],h,b)
def _xy(n=n_):y,x=np.mgrid[0:n,0:n]/n;return x,y
def _col(h):return np.array(lin(h))
def _srgb(a):a=np.clip(a,0,1);return np.where(a<=.0031308,a*12.92,1.055*a**(1/2.4)-.055)
def _toile(x,y,k=128):return .5+.25*np.sin(x*2*PI*k)*np.sign(np.sin(y*PI*k))+.25*np.sin(y*2*PI*k)
def _m2(a,b,t):t=np.clip(t,0,1)[...,None];return a*(1-t)+b*t
def _pas(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
# chaque motif rend (couleur lineaire n,n,3 ; relief n,n)
def rayures(c1,c2,nb=8,ep=.16):
    x,y=_xy();f=(x*nb+.006*np.sin(y*2*PI*3))%1;t=_pas(ep,ep-.05,np.abs(f-.5)*1.);h=_toile(x,y);return _m2(_col(c1),_col(c2),t*(.75+.25*h))*(.86+.2*h)[...,None],h
def chevron(c1,c2,nb=8,k=64):
    x,y=_xy();u=x*nb;s=np.where(np.floor(u)%2>0,1,-1);w=(y*k+s*(u%1)*k/nb*1.)%1;t=_pas(.40,.60,np.abs(w-.5)*2);b=_pas(.0,.05,np.minimum(u%1,1-u%1));h=t*b;return _m2(_col(c1),_col(c2),t*(.55+.45*b))*(.80+.32*_tuile(n_,64,3,21))[...,None],.6*h+.4*_toile(x,y)
def cotele(c1,c2,nb=30):
    x,y=_xy();h=np.abs(np.sin(x*PI*nb))**.55;q=_tuile(n_,90,2,22);return _m2(_col(c2),_col(c1),h*(.72+.4*q)),h*.9+.1*q
def vichy(c1,c2,nb=10):
    x,y=_xy();a=(np.floor(x*nb*2)%2)*.5+(np.floor(y*nb*2)%2)*.5;h=_toile(x,y);return _m2(_col(c1),_col(c2),a)*(.85+.2*h)[...,None],h
def jean(c1,c2):
    x,y=_xy();t=(x*150+y*150)%1;g=_tuile(n_,220,2,23);u=_tuile(n_,5,5,24);w=_pas(.52,.72,np.abs(t-.5)+.35*g);return _m2(_col(c1),_col(c2),w*.38+.16*_pas(.5,1.,u)),.6*np.abs(t-.5)*2+.4*g
def tricot(c1,c2,nb=22):
    """mailles en V, jointives"""
    x,y=_xy();u=x*nb;f=u%1;d=np.abs(f-.5);v=(y*nb*1.0+d*1.15)%1;h=np.sqrt(np.clip(1-((v-.5)/.52)**2,0,1))*_pas(0,.13,np.minimum(d,.5-d)+.02);q=.82+.3*_tuile(n_,130,2,25);return _m2(_col(c2),_col(c1),h*1.05)*q[...,None],h
def cuir(c1,c2):
    g=_tuile(n_,46,3,26);r=1-np.abs(_tuile(n_,26,3,27)-.5)*2;u=_tuile(n_,4,5,28);h=.35*g+.3*(1-r**6);return _m2(_col(c1),_col(c2),.32*_pas(.40,.90,u)+.10*g),h
def bois_peint(c='#4f7f8c',c2='#8fb39a',bois='#8a6a4a',us=.5):
    """deux couches de peinture qui s'ecaillent dans le sens du fil ; u : travers, v : fil"""
    n=2048;y,x=np.mgrid[0:n,0:n]/n
    def fil(f,g,s):r=np.random.default_rng(s).random((g,f));return map_coordinates(r,[y.ravel()*g,x.ravel()*f],order=1,mode='grid-wrap').reshape(n,n)
    F=.5*fil(420,9,31)+.3*fil(160,5,32)+.2*fil(900,24,33);G=_tuile(n,5,6,34);P=.52*G+.30*fil(120,6,35)+.18*F;P=(P-P.min())/(P.max()-P.min());e=np.quantile(P,us*.36);e2=np.quantile(P,us*.80);a=_pas(e-.012,e+.012,P);b=_pas(e2-.010,e2+.010,P)
    w=_m2(_col(bois)*.42,_col(bois)*1.12,F*1.1-.05);C=_m2(w,_m2(_col(c2)*.80,_col(c2)*1.08,F),a);C=_m2(C,_m2(_col(c)*.74,_col(c)*1.10,.55*F+.45*G),b)
    fe=_pas(.80,.86,fil(150,4,36))*_pas(.5,.62,fil(12,3,37));C=C*(1-.55*fe)[...,None];return C,.30*F+.32*a+.34*b-.35*fe
_mo={}
def motif(f,*a,e=1.,r=.8,b=.5,sheen=0,coat=0,sale=.18,dist=.03,met=0,plat=False):
    """materiau a partir d'un motif ; e : repetitions par unite ; plat : projection de face seulement (planches)"""
    k=(f.__name__,a,e,r,b,sheen,coat,sale,plat)
    if k in _mo:return _mo[k]
    import hashlib;nom='mo_'+f.__name__+hashlib.md5(repr(a).encode()).hexdigest()[:8];p=[f'{TMP}/{nom}_{q}.png' for q in 'ch']
    if not all(os.path.exists(q) for q in p):C,h=f(*a);cv2.imwrite(p[0],(_srgb(C)[...,::-1]*255+.5).astype('u1'));cv2.imwrite(p[1],(np.clip((h-h.min())/(np.ptp(h)+1e-9),0,1)*65535).astype('u2'))
    m=D.materials.new(nom);m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;P=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');I=P.inputs;co=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(e,)*3;l(co.outputs['Object'],mp.inputs[0]);S_=[]
    for q,cs in zip(p,('sRGB','Non-Color')):i=n.new('ShaderNodeTexImage');i.image=D.images.load(q,check_existing=True);i.image.colorspace_settings.name=cs;i.projection='BOX';i.projection_blend=.06;l(mp.outputs[0],i.inputs[0]);S_.append(i)
    a_=n.new('ShaderNodeAttribute');a_.attribute_name='v';no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.3;no.inputs['Detail'].default_value=5;l(co.outputs['Object'],no.inputs['Vector']);mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=.32;mr.inputs[2].default_value=.68;mr.inputs[3].default_value=1-sale;mr.inputs[4].default_value=1+sale*.4;l(no.outputs[0],mr.inputs[0]);x=n.new('ShaderNodeMath');x.operation='MULTIPLY';l(mr.outputs[0],x.inputs[0]);l(a_.outputs['Fac'],x.inputs[1])
    h=n.new('ShaderNodeHueSaturation');l(S_[0].outputs[0],h.inputs['Color']);l(x.outputs[0],h.inputs['Value']);l(h.outputs[0],I['Base Color']);u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=b;u.inputs['Distance'].default_value=dist;l(S_[1].outputs[0],u.inputs['Height']);l(u.outputs[0],I['Normal']);I['Roughness'].default_value=r;I['Specular IOR Level'].default_value=.35;I['Metallic'].default_value=met
    if sheen:I['Sheen Weight'].default_value=sheen;I['Sheen Roughness'].default_value=.35
    if coat:I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.18
    g=n.new('ShaderNodeGroup');g.node_tree=BR;l(P.outputs[0],g.inputs[0]);l(g.outputs[0],out.inputs[0]);m['p']=P.name;_mo[k]=m;return m
# ---------- finitions
def chemin(P,pas):
    """reechantillonne une ligne a pas constant ; rend points et tangentes"""
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];k=max(2,int(d[-1]/pas)+1);s=np.linspace(0,d[-1],k);Q=np.stack([np.interp(s,d,P[:,i]) for i in range(3)],1);T=np.gradient(Q,axis=0);return Q,T/(np.linalg.norm(T,axis=1)[:,None]+1e-9)
def couture(b,P,m,pas=.085,long=.055,r=.011,n=(0,-1,0)):
    """points de couture visibles poses le long d'une ligne ; n : cote du spectateur"""
    Q,T=chemin(P,pas);n=np.array(n,float)
    for p,t in zip(Q[:-1],T[:-1]):b.met(tube([p,p+t*long*.5+n*r*.9,p+t*long],[r*.8,r,r*.8],6),m,v=.04)
def lisere(b,P,m,r=.026,n=8):b.met(tube(chemin(P,.05)[0],r,n),m,v=0)
def corde(b,P,m,r=.07,pas=.30,brins=3):
    """cordage toronne"""
    Q,T=chemin(P,.035);s=np.arange(len(Q))*.035
    for k in range(brins):
        a=s*2*PI/pas+k*2*PI/brins;u=np.cross(T,[.13,.21,.97]);u/=np.linalg.norm(u,axis=1)[:,None];w=np.cross(T,u);b.met(tube(Q+(u*np.cos(a)[:,None]+w*np.sin(a)[:,None])*r*.55,r*.60,8),m,v=.03)
def bouton(b,p,m,r=.085,fil=None):
    """bouton a quatre trous, face -Y"""
    with b.pousse(p,(PI/2,0,0)):
        b.met(lathe([(0,0),(r,0),(r*1.02,.014),(r*.96,.034),(r*.80,.036),(r*.72,.024),(0,.022)],24),m,v=0)
        for x in(-1,1):
            for y in(-1,1):b.met(cyl(r*.13,r*.13,.006,10,.001),mat('#120c0a',.9),(x*r*.26,y*r*.26,.021),v=0)
        if fil:
            for x in(-1,1):b.met(tube([(x*r*.26,-r*.28,.028),(x*r*.26,0,.034),(x*r*.26,r*.28,.028)],r*.07,6),fil,v=0)
def piece(b,x,y,z,w,h,m,fil,a=0,ep=.045):
    """piece cousue a gros points"""
    with b.pousse((x,y,z),(0,a,0)):
        b.met(tissu(w,ep,h,.018,10,.010,2.2,int(x*9+z*7)),m,v=0);R=random.Random(int(w*100+z*10))
        for q,L,ax in((-h/2,w,0),(h/2,w,0),(-w/2,h,1),(w/2,h,1)):
            k=max(3,int(L/.085))
            for i in range(k):
                s=-L/2+(i+.5)*L/k;c=(s,0,q) if ax==0 else (q,0,s);d=np.array((R.uniform(-.012,.012),0,.042) if ax==0 else (.042,0,R.uniform(-.012,.012)));c=np.array(c)+[0,-ep*.5-.004,0];b.met(tube([c-d,c+[0,-.012,0],c+d],.0105,6),fil,v=0)
def boucle(b,p,m,w=.20,h=.17,a=0):
    with b.pousse(p,(0,a,0)):
        P=[(x*w/2*min(1,1.25*abs(math.cos(t))**.4),0,h/2*np.sign(math.sin(t))*min(1,1.25*abs(math.sin(t))**.4)) for t in np.linspace(0.01,2*PI+.01,41) for x in(np.sign(math.cos(t)),)];b.met(tube(P,.020,8,False),m,v=0);b.met(tube([(-w*.5,-.012,0),(w*.42,-.022,0)],.014,8),m,v=0)
