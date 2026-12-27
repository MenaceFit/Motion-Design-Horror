"""Le colosse endormi : visage de 100 m en jade fissure d'or, ville accrochee, foret d'erables, mer de nuages. Unites : metres, face -Y, menton z=0."""
from heros import *
from scipy.interpolate import PchipInterpolator as PC
from scipy.spatial import cKDTree
_cd=CAM.data;_cd.clip_end=2500
G2=lambda x,s:np.exp(-(x/s)**2)
_w=PC([-30,-8,0,10,22,40,60,78,90,97,100],[16,15,17,22,26.5,30,29.5,27,20,10,.5]);_d=PC([-30,-8,0,10,22,40,60,78,90,97,100],[12,12,15,18,20,22,23,22,16.5,8,.5])
OEIL=[np.array([q*12.,-12.2,52.]) for q in(-1,1)];RO=8.;LASH=-24.
def relief(x,z):
    """ce que le visage avance (+) ou creuse (-) vers -Y"""
    ax=np.abs(x);t=np.clip((60-z)/26,0,1);bas=1/(1+np.exp(-(z-31.6)/.55));nez=bas*np.clip((63-z)/4,0,1)*(2.2+9.5*t**1.25)*np.exp(-(ax/(2.3+3.0*t**2))**2.6)
    ailes=bas*4.6*G2(ax-4.7,2.0)*G2(z-35.0,2.6);sou=4.6*G2(z-(63.5-.018*(ax-12)**2),2.7)*np.exp(-((ax-12.5)/9.5)**4)
    orb=-6.0*np.exp(-((ax-12)/8.2)**4-((z-52)/7.0)**4);joue=3.2*G2(ax-17,7.5)*G2(z-37,8);zb=z-.013*x*x
    lev=np.exp(-(x/9.5)**4)*(3.6*G2(zb-26.0,1.75)+4.1*G2(zb-21.2,2.0)-1.2*G2(x,1.2)*G2(zb-27.8,1.2))-3.2*np.exp(-(x/9.8)**6)*G2(zb-23.7,.62)
    men=4.6*G2(x,8)*G2(z-9,6);sil=-1.5*np.exp(-((ax-(8.2+.10*(34-z)))/1.0)**2)*np.exp(-((z-29)/6)**4);return nez+ailes+sou+orb+joue+lev+men+sil
def surface(a,z,grain=1):
    a,z=np.broadcast_arrays(np.asarray(a,float),np.asarray(z,float));sg=np.sign(np.cos(a));x=_w(z)*np.sign(np.sin(a))*np.abs(np.sin(a))**.86;y=-_d(z)*sg*np.abs(np.cos(a))**.72;p=np.stack([x,y-relief(x,z)*np.clip(np.cos(a)*2.2,0,1),z],-1)
    if grain:p=p+np.stack([np.sin(a),-np.cos(a),0*a],-1)*(.55*bruit(p.reshape(-1,3),.11,4).reshape(a.shape)+.22*bruit(p.reshape(-1,3),.6,3,4).reshape(a.shape))[...,None]
    return p
def pose_sur(x,z):
    """point et cap (normale horizontale) du visage de face, a l'abscisse x"""
    w=float(_w(z));a=math.copysign(math.asin(min(.999,(abs(x)/w)**(1/.86))),x);p=surface(a,z);e=.05;q=surface(np.array([a-e,a+e]),z);t=q[1]-q[0];return p,math.atan2(t[1],t[0])
def jade():
    """pierre peinte : jade, coulures sombres, mousse, veines d'or qui s'allument ('eveil')"""
    m=D.materials.new('jade');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;p=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');g=n.new('ShaderNodeNewGeometry')
    def bru(e,det,sc=(1,1,1),src=None):
        mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc;l(src or g.outputs['Position'],mp.inputs[0]);q=n.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=e;q.inputs['Detail'].default_value=det;q.inputs['Roughness'].default_value=.62;l(mp.outputs[0],q.inputs['Vector']);return q
    def rampe(f,*st):
        r=n.new('ShaderNodeValToRGB');l(f,r.inputs[0]);e=r.color_ramp.elements
        while len(e)<len(st):e.new(.5)
        for k,(x,c) in enumerate(st):e[k].position=x;e[k].color=(*lin(c),1) if isinstance(c,str) else (c,c,c,1)
        return r.outputs[0]
    def mel(f,a,b,mode='MIX'):
        q=n.new('ShaderNodeMix');q.data_type='RGBA';q.blend_type=mode;(l(f,q.inputs[0]) if not isinstance(f,(int,float)) else setattr(q.inputs[0],'default_value',f));l(a,q.inputs[6]);l(b,q.inputs[7]);return q.outputs[2]
    A=bru(.09,5);B=bru(.55,6);C=bru(.35,4,(1,1,.07));E=bru(3.2,4)
    c=rampe(A.outputs[0],(.30,'#1f8f8a'),(.46,'#3db3a4'),(.58,'#74cdb4'),(.74,'#a9dfc4'));c=mel(rampe(C.outputs[0],(.50,0.),(.66,.75)),c,rampe(B.outputs[0],(.3,'#0f5560'),(.7,'#1d7a7c')));c=mel(rampe(B.outputs[0],(.60,0.),(.68,.8)),c,rampe(E.outputs[0],(.3,'#d9a878'),(.7,'#efd2a4')))
    # veines d'or : bord de voronoi deforme
    w=n.new('ShaderNodeVectorMath');w.operation='MULTIPLY_ADD';l(bru(.22,3).outputs['Color'],w.inputs[0]);w.inputs[1].default_value=(7,7,7);l(g.outputs['Position'],w.inputs[2]);v=n.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=.085;l(w.outputs[0],v.inputs['Vector']);ve=rampe(v.outputs[0],(.0,1.),(.006,1.),(.0105,0.));ve2=rampe(v.outputs[0],(.0,1.),(.075,0.))
    c=mel(ve,c,rampe(E.outputs[0],(.3,'#d99a26'),(.7,'#ffd76a')));l(c,p.inputs['Base Color']);l(rampe(ve,(0,.62),(1,.24)),p.inputs['Roughness']);l(ve,p.inputs['Metallic']);p.inputs['Specular IOR Level'].default_value=.4
    ev=n.new('ShaderNodeValue');ev.name='eveil';ev.outputs[0].default_value=0;mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';l(ve,mu.inputs[0]);l(ev.outputs[0],mu.inputs[1]);m2=n.new('ShaderNodeMath');m2.operation='MULTIPLY_ADD';l(ve2,m2.inputs[0]);hh=n.new('ShaderNodeMath');hh.operation='MULTIPLY';hh.inputs[1].default_value=.035;l(ev.outputs[0],hh.inputs[0]);l(hh.outputs[0],m2.inputs[1]);l(mu.outputs[0],m2.inputs[2]);p.inputs['Emission Color'].default_value=(*lin('#ff5a0c'),1);l(m2.outputs[0],p.inputs['Emission Strength'])
    b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.75;b.inputs['Distance'].default_value=.35;ad=n.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';l(B.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=1.;q=n.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=.35;l(E.outputs[0],q.inputs[0]);l(q.outputs[0],ad.inputs[2]);s2=n.new('ShaderNodeMath');s2.operation='SUBTRACT';l(ad.outputs[0],s2.inputs[0]);q=n.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=.25;l(ve,q.inputs[0]);l(q.outputs[0],s2.inputs[1]);l(s2.outputs[0],b.inputs['Height']);l(b.outputs[0],p.inputs['Normal'])
    x=n.new('ShaderNodeGroup');x.node_tree=BR;l(p.outputs[0],x.inputs[0]);l(x.outputs[0],out.inputs[0]);return m,ev.outputs[0]
def iris_mat():
    """oeil : blanc veine, iris d'or en fibres, pupille reglable ('pup' en radians)"""
    m=D.materials.new('iris');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;p=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');tc=n.new('ShaderNodeTexCoord');nv=n.new('ShaderNodeVectorMath');nv.operation='NORMALIZE';l(tc.outputs['Object'],nv.inputs[0]);sx=n.new('ShaderNodeSeparateXYZ');l(nv.outputs[0],sx.inputs[0])
    def ma(op,a,b=None,cl=False):
        q=n.new('ShaderNodeMath');q.operation=op;q.use_clamp=cl
        for k,v in enumerate((a,b)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[k].default_value=v
            else:l(v,q.inputs[k])
        return q.outputs[0]
    r=ma('ARCCOSINE',ma('MULTIPLY',sx.outputs[1],-1));an=ma('ARCTAN2',sx.outputs[2],sx.outputs[0]);co=n.new('ShaderNodeCombineXYZ');l(ma('MULTIPLY',ma('COSINE',an),9),co.inputs[0]);l(ma('MULTIPLY',ma('SINE',an),9),co.inputs[1]);l(ma('MULTIPLY',r,2.2),co.inputs[2]);fi=n.new('ShaderNodeTexNoise');fi.inputs['Scale'].default_value=1.6;fi.inputs['Detail'].default_value=5;l(co.outputs[0],fi.inputs['Vector'])
    pu=n.new('ShaderNodeValue');pu.name='pup';pu.outputs[0].default_value=.2;RI=.62
    u=ma('DIVIDE',ma('SUBTRACT',r,pu.outputs[0]),ma('SUBTRACT',RI,pu.outputs[0]),True);u2=ma('ADD',u,ma('MULTIPLY',ma('SUBTRACT',fi.outputs[0],.5),.75))
    cr=n.new('ShaderNodeValToRGB');l(u2,cr.inputs[0]);e=cr.color_ramp.elements
    while len(e)<6:e.new(.5)
    for k,(x,c) in enumerate(((0,'#ffe98a'),(.22,'#ffb52b'),(.45,'#f0701a'),(.66,'#c2380f'),(.86,'#5a1410'),(1,'#1c0810'))):e[k].position=x;e[k].color=(*lin(c),1)
    bl=n.new('ShaderNodeTexNoise');bl.inputs['Scale'].default_value=.6;bl.inputs['Detail'].default_value=8;l(tc.outputs['Object'],bl.inputs['Vector']);cb=n.new('ShaderNodeValToRGB');l(bl.outputs[0],cb.inputs[0]);cb.color_ramp.elements[0].position=.36;cb.color_ramp.elements[0].color=(*lin('#c98a72'),1);cb.color_ramp.elements[1].position=.52;cb.color_ramp.elements[1].color=(*lin('#f3e3c4'),1)
    def mel(f,a,b):q=n.new('ShaderNodeMix');q.data_type='RGBA';l(f,q.inputs[0]);l(a,q.inputs[6]);(l(b,q.inputs[7]) if not isinstance(b,str) else setattr(q.inputs[7],'default_value',(*lin(b),1)));return q.outputs[2]
    bord=ma('MULTIPLY',ma('SUBTRACT',r,RI-.01),40,True);dp=ma('MULTIPLY',ma('SUBTRACT',ma('ADD',pu.outputs[0],.012),r),60,True);c=mel(bord,cr.outputs[0],cb.outputs[0]);c=mel(dp,c,'#050206');l(c,p.inputs['Base Color']);l(c,p.inputs['Emission Color']);fo=n.new('ShaderNodeValue');fo.name='lueur';fo.outputs[0].default_value=.6
    l(ma('MULTIPLY',ma('MULTIPLY',fo.outputs[0],ma('SUBTRACT',1,ma('MULTIPLY',bord,.88))),ma('SUBTRACT',1,dp)),p.inputs['Emission Strength']);p.inputs['Roughness'].default_value=.3;p.inputs['Coat Weight'].default_value=1;p.inputs['Coat Roughness'].default_value=.04
    x=n.new('ShaderNodeGroup');x.node_tree=BR;l(p.outputs[0],x.inputs[0]);l(x.outputs[0],out.inputs[0]);return m,pu.outputs[0],fo.outputs[0]
amande=lambda a:np.cos(np.clip(np.abs(a)/1.28,0,1)*PI/2)**.8
def calotte(R,e0,e1,n=72,k=40,ep=.6,arr=1.0):
    """paupiere : morceau de sphere entre deux elevations, bord epais arrondi"""
    az=np.linspace(-1.75,1.75,n);A,U=np.meshgrid(az,np.linspace(0,1,k)**1.3,indexing='ij');B0=e0*amande(A);E_=B0+(e1-B0)*U;D_=np.abs(E_-B0);q=np.clip(D_/.10,0,1);r=R-ep*(1-np.sqrt(1-(1-q)**2));V=np.stack([r*np.sin(A)*np.cos(E_),-r*np.cos(A)*np.cos(E_),r*np.sin(E_)],-1);V=V+(V/r[...,None])*(.16*bruit(V.reshape(-1,3),.5,4,2).reshape(A.shape)-.22*np.exp(-((D_-.62)/.045)**2)-.16*np.exp(-((D_-.9)/.05)**2))[...,None]
    V=V.reshape(-1,3);i,j=np.meshgrid(np.arange(n-1),np.arange(k-1),indexing='ij');i,j=i.ravel(),j.ravel();F=np.stack([i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1],1);F=F if e1>e0 else F[:,::-1];return V,lisse(V,F),F
class Colosse:
    def __init__(s,ville=True,nom='col',mats=None):
        J,s.ev=mats or jade();s.mat=(J,s.ev);a=np.linspace(-PI,PI,560);z=np.r_[np.linspace(-14,94,520),np.linspace(94.3,99.95,40)];A,Z=np.meshgrid(a,z,indexing='ij');P=surface(A,Z);n,k=A.shape;V=P.reshape(-1,3);i,j=np.meshgrid(np.arange(n-1),np.arange(k-1),indexing='ij');i,j=i.ravel(),j.ravel();F=np.stack([i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1],1)
        s.r=vide(nom);b=Bati();b.met((V,lisse(V,F),F),J,v=0)
        for q in(-1,1):                                                                           # oreilles, cou
            b.met(sculpte([tube(courbe((0,-3,-7),(2.5,-2,0),(3,-1,8),(.6,2,11),(-1,4,4)),np.linspace(2.0,1.7,41),12),D3(sph(6,24,(.35,.9,1.35)),(0,1,2)),D3(sph(2.3,16),(.3,-2.5,-8))],.45,4,.25,.3),J,(q*30.5,1,47),(0,0,0 if q>0 else 0),v=0)
        b.met(cyl(17,15,40,48,1),J,(0,4,-48),v=0);b.fin(nom+'_tete',s.r)
        M,s.pup,s.lueur=iris_mat();s.yeux=[];s.pau=[]
        for i,c in enumerate(OEIL):
            o=vide(nom+'oe%d'%i,s.r,tuple(c));b=Bati();b.met(sph(RO,72),M,v=0);b.fin('oeil%d'%i,o);s.yeux.append(o)
            b=Bati();b.met(calotte(RO+.55,-1.3,-.50),J,v=0);
            b2=Bati();b2.met(calotte(RO+.62,math.radians(LASH)-.02,-1.45),J,v=0);b2.fin('pb%d'%i,vide('pbv%d'%i,s.r,tuple(c)))
            p=vide(nom+'pa%d'%i,s.r,tuple(c));b=Bati();b.met(calotte(RO+.95,math.radians(LASH),1.75),J,v=0);N=mat('#2a1a22',.45,'bois',.6,.35,.25,coat=.3)
            for az in np.linspace(-1.0,1.0,13):
                q=lambda R,e:(R*math.sin(az)*math.cos(e),-R*math.cos(az)*math.cos(e),R*math.sin(e));e=math.radians(LASH)*float(amande(az));L=3.3*(1-.35*abs(az));b.met(tube(courbe(q(RO+.4,e+.03),q(RO+.8+L*.45,e-.07),q(RO+.8+L*.85,e-.03),q(RO+.8+L,e+.07),n=8),np.linspace(.36,.09,25),10),N,v=0)
            b.fin('pauh%d'%i,p);s.pau.append(p)
    def ouvre(s,g,d=None):
        for i,p in enumerate(s.pau):p.rotation_euler=(-math.radians(g if i or d is None else d),0,0)
def cil(g):
    """pointe du cil central de l'oeil droit ecran, paupiere levee de g degres"""
    e=math.radians(LASH+g);R=RO+.8+3.3*.85;return OEIL[1]+np.array([0,-R*math.cos(e-.03),R*math.sin(e-.03)])
# ---------- ville
MURS=['#f7ead2','#f2c879','#ef8f6b','#e9f0e4','#f6b9a0','#fbe3a6','#d95f4c'];TOITS=['#d63f2e','#e0532f','#b92f3a','#f0a02c','#c8402b','#e8622e']
BOI=lambda k=0:mat(['#8a5a34','#a8744a','#6e4427'][k],.65,'bois',.9,.35,.22);BLA=mat('#fdf6e8',.6,'toile',.7,.15)
def deck(b,w,p,y0=.4,g=0):
    R=random.Random(g);n=int(w/.34)
    for i in range(n):x=-w/2+(i+.5)*w/n;l=p*R.uniform(.96,1.05);b.box(w/n-.035,l+y0,.09,BOI(R.randrange(2)),(x,y0/2-l/2,-.045+R.uniform(-.012,.012)),b=.015,v=.14)
    for y in(-.35,-p+.3):b.box(w+.3,.16,.2,BOI(2),(0,y,-.2))
    for q in(-1,1):b.met(tube([(q*w*.42,-p+.3,-.25),(q*w*.36,.7,-p*.85-.3)],.10,8,False),BOI(2))
def garde(b,w,p,g=0,ouv=False):
    M=mat('#fbf1dc',.6,'bois',.9,.2,.1)
    for x in np.linspace(-w/2+.06,w/2-.06,max(3,int(w/.75))):b.met(cyl(.045,.045,.95,8,.01),M,(x,-p+.08,0))
    for h in(.92,.5):b.met(tube([(-w/2,-p+.08,h),(0,-p+.08,h-.02),(w/2,-p+.08,h)],.038,8),M)
    for q in(-1,1):
        for y in np.linspace(-p+.08,-.2,3):b.met(cyl(.045,.045,.95,8,.01),M,(q*(w/2-.06),y,0))
        b.met(tube([(q*(w/2-.06),-p+.08,.92),(q*(w/2-.06),0,.92)],.038,8),M)
def toit(b,w,d,h,c,z,g=0):
    R=random.Random(g);M=[mat(c,.5,'enduit',.6,.2,.2,coat=.15),mat(c,.6,'enduit',.7,.2,.25)];a=math.atan2(h,d/2);l=math.hypot(h,d/2)+.3
    for q in(-1,1):
        with b.pousse((0,0,z+h),(0,0,0 if q<0 else PI)):
            with b.pousse((0,0,0),(a,0,0)):
                ny=max(3,int(l/.36));nx=max(4,int((w+.5)/.32));b.box(w+.44,l,.08,BOI(2),(0,-l/2,-.05))
                for j in range(ny):
                    for i in range(nx):b.met(boite((w+.5)/nx*.97,l/ny*1.35,.07,.03,1),R.choice(M),(-(w+.5)/2+(i+.5)*(w+.5)/nx,-(j+.5)*l/ny,.03+R.uniform(0,.02)),(-.10,0,R.uniform(-.03,.03)),v=.22)
    b.met(tube([(-w/2-.26,0,z+h+.05),(w/2+.26,0,z+h+.05)],.11,10),mat(c,.5,coat=.2),c=.85)
def fen(b,x,z,y,w=.62,h=.8,c='#2f7f86',l=1,fl=0,g=0):
    b.box(w+.18,.12,h+.18,BLA,(x,y,z),b=.03);b.box(w,.1,h,lum('#ffd08a',1.6) if l else mat('#274a5c',.08,coat=.8),(x,y-.03,z));b.box(.05,.14,h,BLA,(x,y-.02,z));b.box(w,.14,.05,BLA,(x,y-.02,z))
    for q in(-1,1):b.box(w*.52,.06,h+.1,mat(c,.6,'bois',1.,.2,.15),(x+q*(w*.80),y-.03,z),(0,0,q*.12),.02)
    if fl:
        R=random.Random(g);b.box(w+.3,.24,.18,mat('#a4552f',.7),(x,y-.16,z-h/2-.14),b=.03)
        for k in range(16):b.met(sph(R.uniform(.05,.09),8),mat(R.choice(['#ff5a6e','#ffd23f','#5aa83f','#fff3f0','#4f9a3a']),.6),(x+R.uniform(-.5,.5)*(w+.2),y-.16+R.uniform(-.1,.08),z-h/2+R.uniform(-.02,.12)))
def maison(g):
    """origine : contre la paroi, sol du balcon a z=0"""
    R=random.Random(g*7+1);b=Bati();w=R.uniform(2.7,3.7);d=2.3;et=R.choice((1,1,2));h=2.35 if et==1 else 4.3;m=MURS[g%7];t=TOITS[g%6];p=d+1.25;deck(b,w+1.3,p,1.6,g);garde(b,w+1.3,p,g);M=mat(m,.8,'enduit',.7,.3,.14);cv=['#2f7f86','#c23b3b','#3c5fa8','#e0a020'][g%4]
    b.met(boite(w,d+1.5,h,.05,2),M,(0,-d/2+.75,h/2),v=.03)
    for q in(-1,1):b.box(.17,.17,h,BOI(2),(q*(w/2-.03),-d+.03,h/2))
    b.box(w+.12,.14,.16,BOI(2),(0,-d-.02,h-.06));b.box(w+.05,.1,.14,BOI(2),(0,-d-.02,.08))
    if et==2:b.box(w+.12,.14,.15,BOI(2),(0,-d-.02,2.15));fen(b,-w*.24,3.2,-d-.03,c=cv,fl=1,g=g);fen(b,w*.24,3.2,-d-.03,c=cv,l=g%2,g=g)
    px=w*.22*(1 if g%2 else -1);b.box(.95,.12,1.85,BLA,(px,-d-.02,.95),b=.04);b.box(.78,.14,1.72,mat(cv,.45,'bois',.9,.25,.15,coat=.3),(px,-d-.04,.90),b=.04);b.met(sph(.05,8),mat('#f2c14a',.25,met=1),(px+.26,-d-.14,.9));fen(b,-px*1.15,1.3,-d-.03,c=cv,fl=g%3==0,g=g)
    toit(b,w+.35,d+1.0,R.uniform(1.1,1.6),t,h+.02,g);b.met(boite(.42,.42,1.3,.04,2),mat('#c9866a',.8,'brique',.8,.4),(w*.28,-d*.25,h+1.3));b.met(cyl(.13,.16,.35,10,.02),mat('#a4552f',.7),(w*.28,-d*.25,h+1.95))
    if g%3==1:                                                                                    # auvent raye
        for i in range(7):b.met(boite(w/7*.99,1.15,.05,.02,1),mat(['#e23b34','#fdf6e8'][i%2],.75,'toile',.8,.15),(-w/2+(i+.5)*w/7,-d-.5,2.02),(.38,0,0),v=.03)
    if g%2==0:                                                                                    # linge
        x0,x1,y=-w/2-.4,w/2+.4,-p+.12;b.met(tube(courbe((x0,y,2.0),(0,y,1.86),(x1,y,2.0)),.015,5),BLA);[b.met(cyl(.04,.05,2.05,8,.01),BOI(1),(x,y,0)) for x in(x0,x1)]
        for i in range(5):b.met(tissu(.42,.03,.55,.012,8,.02,2,g+i),mat(['#fdf6e8','#e8503f','#4f8fd0','#f6c33c','#fdf6e8'][i],.8,'toile',.9,.2),(x0+.5+i*(x1-x0-1)/4,y,1.60),(R.uniform(-.2,.2),0,0))
    b.met(sph(.15,12,(1,1,1.2)),lum('#ffb84f',5),(px+.75,-d-.3,1.75));b.met(tube([(px+.75,-d,2.05),(px+.75,-d-.3,2.05),(px+.75,-d-.3,1.9)],.025,6),mat('#2a2430',.5));return b
def erable(g):
    R=random.Random(g);b=Bati();c=['#e2502a','#f08a24','#d8342f','#f6b52e'][g%4];b.met(tube(courbe((0,0,-1),(.1,0,1),(-.15,.1,2.2)),np.linspace(.32,.16,21),8),BOI(2));B=[((R.uniform(-1.5,1.5),R.uniform(-1.3,1.3),2.6+R.uniform(-.5,1.5)),R.uniform(.8,1.35)) for _ in range(8)]
    P=sculpte([D3(sph(r,14,(1,1,.8)),p) for p,r in B],.16,2,.16,2.2);b.met(P,mat(c,.75,'grain',.6,.4,.5),v=0)
    V,N,_=P;I=R.sample(range(len(V)),min(1500,len(V)));Q=[];F=[];rg=np.random.default_rng(g)
    for i in I:
        n=N[i]+rg.normal(0,.45,3);n/=np.linalg.norm(n);u=np.cross(n,rg.normal(0,1,3));u/=np.linalg.norm(u);v=np.cross(n,u);s=rg.uniform(.09,.17);c0=V[i]+N[i]*.05;k=len(Q);Q+=[c0-u*s,c0-v*s*.7,c0+u*s*1.2+n*.05,c0+v*s*.7];F.append((k,k+1,k+2,k+3))
    Q=np.array(Q);F=np.array(F);nn=np.repeat(N[I],4,0);b.met((Q,nn,F),mat(c,.6,sheen=.2),v=0,c=1.25);b.met((Q[::1]+nn*.07+rg.normal(0,.12,Q.shape)*0,nn,F),mat('#ffc64a' if g%2 else '#ff7a3a',.6),v=0);return b
def nuage(g):
    R=random.Random(g);P=[]
    for k in range(20):a=R.uniform(0,2*PI);r=R.uniform(0,1)**.6*7;h=max(.6,3.8*(1-r/8))*R.uniform(.7,1.2);P.append(D3(sph(h,16),(r*math.cos(a)*1.3,r*math.sin(a),h*.55+R.uniform(0,2.6)*(1-r/8))))
    return sculpte(P,.42,3,.42,.55)
def nuage_m():
    m=D.materials.new('nuage');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;p=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');p.inputs['Base Color'].default_value=(.93,.93,.95,1);p.inputs['Roughness'].default_value=1;p.inputs['Specular IOR Level'].default_value=0;e=p.inputs['Emission Color'];e.default_value=(.55,.68,.95,1);p.inputs['Emission Strength'].default_value=.18
    x=n.new('ShaderNodeGroup');x.node_tree=BR;l(p.outputs[0],x.inputs[0]);l(x.outputs[0],out.inputs[0]);return m,p.inputs['Emission Color'],p.inputs['Emission Strength']
def inst(me,p,rz=0,k=1.,parent=None,rx=0):
    o=D.objects.new(me.name+'i',me);COL.objects.link(o);o.location=p;o.rotation_euler=(rx,0,rz);o.scale=(k,)*3 if not hasattr(k,'__len__') else k;o.parent=parent;return o
def corde_(b,a,c,fl=1.5,r=.035,m=None,n=16):a,c=np.array(a),np.array(c);P=[a+(c-a)*u-np.array([0,0,fl*4*u*(1-u)]) for u in np.linspace(0,1,n)];b.met(tube(P,r,6),m or mat('#d8bd8c',.8));return P
def echelle(b,a,c,w=.6,m=None):
    a,c=np.array(a),np.array(c);L=np.linalg.norm(c-a);u=(c-a)/L;x=np.cross(u,[0,-1,0]);x/=np.linalg.norm(x);m=m or mat('#e8b04a',.55,'bois',.9,.25,.2)
    for q in(-1,1):b.met(tube([a+x*q*w/2,c+x*q*w/2],.055,8,False),m)
    for i in range(int(L/.45)):p=a+u*(.3+i*.45);b.met(tube([p-x*w/2,p+x*w/2],.038,6,False),m)
def fanions(b,a,c,fl=1.5,g=0):
    P=corde_(b,a,c,fl,.02,BLA,26);R=random.Random(g)
    for i in range(1,25):p,d=P[i],P[i]-P[i-1];V=np.array([p-d*.32,p+d*.32,p+[0,R.uniform(-.12,.05),-.62]]);V=np.vstack([V,V]);N=np.array([[0,-1,0]]*3+[[0,1,0]]*3,float);b.met((V,N,[[0,1,2],[5,4,3]]),mat(['#e8402f','#ffc83a','#3f8fd8','#fdf6e8','#f2784b'][i%5],.7),v=.05)
