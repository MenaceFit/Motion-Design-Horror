"""« Gashadokuro » : python gashadokuro.py essai plan:u,u | rendu [plans] | estampe [u,u] (STUDIO_TMP, LARG, HAUT, ECH)
Les claquements viennent de motion/scenes/gasha-temps.json, partages avec le montage et la bande-son."""
from squelette import *
import json,cv2
TPS=json.load(open(f'{ICI}/../motion/scenes/gasha-temps.json'));CL=TPS['claques'];FPS=24;cd=CAM.data
def machoire_t(t,amp=.30):
    """fermee pile sur chaque claquement, ouverte entre deux"""
    a=[c for c in CL if c<=t+1e-6];b=[c for c in CL if c>t+1e-6];u=t-a[-1] if a else 9;v=b[0]-t if b else 9
    if u+v>1.2:return amp*.12*min(1,u*3) if v>.28 else amp*ss(.28,.08,v)*(1 if v>.07 else v/.07)
    return amp*min(1,u/.10)*min(1,v/.055)*min(1,(u+v)/.26)
# ---------- images peintes ----------
def tex_lune():
    n=1024;y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j];r=np.hypot(x,y);q=_t(n,3,6,21);m=_t(n,6,5,22);k=np.clip(1.02-.42*np.clip(q-.42,0,1)*2.2-.18*(m-.5),.35,1.1)*(1-.30*r**3);a=np.clip((.985-r)/.012,0,1);im=np.zeros((n,n,4));im[...,2]=1.0*k;im[...,1]=(.30+.16*(1-r)+.05*m)*k;im[...,0]=(.13+.05*(1-r))*k;im[...,3]=a;return im
def _t(n,f,o,s):
    from base import _tuile
    return _tuile(n,f,o,s)
def tex_brume():
    n=1024;a=_t(n,4,6,31);b=_t(n,8,5,33);y,x=np.mgrid[0:1:n*1j,0:1:n*1j];e=np.clip(np.sin(PI*x),0,1)**.7*np.clip(np.sin(PI*np.clip(y,0,1)),0,1)**1.4;im=np.ones((n,n,4));im[...,3]=np.clip((.62*a+.38*b-.30)*2.0,0,1)*e;return im
def tex_nuages():
    h,w=512,2048;q=cv2.resize(_t(1024,5,7,41),(w*2,h//2))[:h//2,:w];q=cv2.resize(q,(w,h));z=cv2.resize(_t(1024,3,6,44),(w,h));y,x=np.mgrid[0:1:h*1j,0:1:w*1j];d=np.clip((q*.62+z*.5-.50)*3.2,0,1);im=np.ones((h,w,4));s=np.clip(np.gradient(q,axis=0)*60+.5,.25,1);im[...,:3]=s[...,None];im[...,3]=d*np.clip(np.sin(PI*y),0,1)**.8*np.clip(np.sin(PI*x)*3,0,1);return im
def imgtex(nom,f):
    p=f'{TMP}/{nom}.png'
    if not os.path.exists(p):cv2.imwrite(p,(np.clip(f(),0,1)*255).astype(np.uint8))
    return D.images.load(p,check_existing=True)
def voile(nom,f,coul,force,al=1.,brume=False,glisse=0):
    """plan lumineux a transparence peinte ; rend le materiau et ses reglages"""
    m=D.materials.new(nom);m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;[n.remove(q) for q in list(n) if q.type=='BSDF_PRINCIPLED'];out=next(q for q in n if q.type=='OUTPUT_MATERIAL');im=n.new('ShaderNodeTexImage');im.image=imgtex(nom.split('_')[0],f);im.extension='REPEAT';co=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.name='map';l(co.outputs['UV'],mp.inputs[0]);l(mp.outputs[0],im.inputs[0]);mu=n.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;l(im.outputs[0],mu.inputs[6]);mu.inputs[7].default_value=(*lin(coul),1);mu.name='teinte'
    e=n.new('ShaderNodeEmission');e.name='em';e.inputs[1].default_value=force;l(mu.outputs[2],e.inputs[0]);tr=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeMixShader');a=n.new('ShaderNodeMath');a.operation='MULTIPLY';a.name='al';a.inputs[1].default_value=al;l(im.outputs[1],a.inputs[0]);l(a.outputs[0],x.inputs[0]);l(tr.outputs[0],x.inputs[1]);l(e.outputs[0],x.inputs[2]);l(x.outputs[0],out.inputs[0]);return m
# ---------- vegetation, architecture ----------
def lames(b,P,D_,L,l,m,c,courb=.3,seg=3,g=0):
    """brins effiles : P pied, D_ direction, L longueur, l largeur (vectorise)"""
    n=len(P);r=np.random.default_rng(g);u=np.linspace(0,1,seg+1);D_=D_/np.linalg.norm(D_,axis=1)[:,None];s=np.cross(D_,[0,0,1.])+1e-3;s/=np.linalg.norm(s,axis=1)[:,None];a=r.random(n)*PI;t=np.cross(D_,s);s=s*np.cos(a)[:,None]+t*np.sin(a)[:,None];V=[]
    for q in u:
        c0=P+D_*(L*q)[:,None]-np.array([0,0,1.])*(courb*L*q*q)[:,None];w=(l*(1-q*.93)**.8)[:,None]*s*.5;V+=[c0-w,c0+w]
    V=np.stack(V,1).reshape(-1,3);k=(seg+1)*2;i=np.arange(n)[:,None]*k;F=np.concatenate([i+np.array([[2*j,2*j+1,2*j+3,2*j+2]]) for j in range(seg)]);nn=np.repeat(np.cross(D_,s),k,0)*.35+np.array([0,-.3,.8]);nn/=np.linalg.norm(nn,axis=1)[:,None];co=np.repeat(c,k)*np.tile(np.repeat(.45+.65*u,2),n);b.met((V,nn,F),m,v=0,c=co)
RIZ=mat('#6f8f3a',.55,sheen=.2);HERBE=mat('#4c5f2c',.7);PAILLE=mat('#a8874e',.85,sheen=.2);CHAUME=mat('#7a6644',.95,'bois',.8,.9,.5);BOISN=mat('#33261c',.75,'bois',1.2,.6,.5);TERRE=mat('#1b1817',.8,'grain',.6,1,.5)
def cedre(g):
    r=np.random.default_rng(g);b=Bati();H=11+4*r.random();b.met(tube([(0,0,-1),(.1,0,H*.5),(0,0,H)],[.34,.2,.03],10),BOISN);n=2600;h=r.random(n)**.8;z=2.0+h*(H-2.1);R=(1-h)**.75*2.5*(.75+.5*np.abs(np.sin(z*2.6+g)));a=r.random(n)*2*PI;P=np.stack([np.cos(a)*R*.25,np.sin(a)*R*.25,z],1);D_=np.stack([np.cos(a),np.sin(a),-.25+.0*a],1);lames(b,P,D_,R*(.75+.4*r.random(n))+.25,.55+.0*a,mat('#2f4a3a',.85),.55+.6*r.random(n),.35,3,g);return b.fin(f'cedre{g}')
def minka(g,w=7.5,p=5.6):
    b=Bati();r=random.Random(g);LU=lum('#ff9a42',3.0);MU=mat('#8d7f69',.9,'enduit',.4,.4,.5)
    b.box(w,p,2.5,MU,(0,0,1.45),b=.03)
    for x in np.linspace(-w/2,w/2,6):
        for y in(-p/2,p/2):b.box(.18,.18,2.7,BOISN,(x,y,1.45),b=.02)
    b.box(w+1.2,p+1.4,.18,BOISN,(0,-.1,.32),b=.03)
    for k in range(5):
        x=-w/2+w*(k+.5)/5
        if k in(1,2) or (g+k)%4==0:
            b.box(w/5-.24,.04,1.75,LU,(x,-p/2-.03,1.55),b=.005)
            for q in np.linspace(-.5,.5,5):b.box(.03,.05,1.75,BOISN,(x+q*(w/5-.24),-p/2-.07,1.55),b=.004)
            for q in np.linspace(-.8,.8,5):b.box(w/5-.24,.05,.03,BOISN,(x,-p/2-.07,1.55+q),b=.004)
        else:b.box(w/5-.2,.08,1.9,BOISN,(x,-p/2-.04,1.5),b=.01)
    # toit de chaume epais, bord arrondi
    n,m=60,42;u=np.linspace(-1,1,n);v=np.linspace(-1,1,m);U,W_=np.meshgrid(u,v,indexing='ij');X=U*(w/2+1.3);Y=W_*(p/2+1.35);e=np.maximum(np.abs(W_),np.clip((np.abs(U)-.55)/.45,0,1)*.98);Z=2.55+3.6*(1-e**1.08)+.10*bruit(np.stack([X.ravel()*4,Y.ravel()*.6,X.ravel()*0],1),1,3,g).reshape(X.shape)-.35*np.clip(e-.93,0,1)*6;V=np.stack([X,Y,Z],2).reshape(-1,3);i,j=np.meshgrid(np.arange(n-1),np.arange(m-1),indexing='ij');i,j=i.ravel(),j.ravel();F=np.stack([i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1],1);b.met((V,lisse(V,F),F),CHAUME,v=0);V2=V*[.97,.97,1]-np.array([0,0,.42]);b.met((V2,-lisse(V2,F),F[:,::-1]),CHAUME,v=0,c=.5)
    r2=np.random.default_rng(g);k=1500;a=r2.integers(0,4,k);t=r2.uniform(-1,1,k);PX=np.where(a<2,t*(w/2+1.28),np.sign(a-2.5)*(w/2+1.28));PY=np.where(a<2,np.sign(a-.5)*(p/2+1.33),t*(p/2+1.33));lames(b,np.stack([PX,PY,np.full(k,2.45)-r2.random(k)*.3],1),np.stack([PX*.08,PY*.08,-np.ones(k)],1),.25+.3*r2.random(k),np.full(k,.05),CHAUME,.6+.5*r2.random(k),0,2,g)
    b.met(tube([(-w*.30,0,6.12),(w*.30,0,6.12)],.24,12),CHAUME,c=.8)
    for x in np.linspace(-w*.27,w*.27,5):
        for s in(-1,1):b.met(tube([(x,-s*.35,6.55),(x,s*.75,5.55)],.07,7),BOISN)
    return b.fin(f'minka{g}')
def torii(h=5.2,l=4.6):
    b=Bati();R=mat('#b3261c',.55,'bois',1.,.5,.45,coat=.1);N=mat('#1a1614',.6,'bois',1,.5)
    for s in(-1,1):b.met(cyl(.24,.20,h,24),R,(s*l*.40,0,0),(0,-s*.03,0));b.met(cyl(.31,.29,.5,24),N,(s*l*.40,0,-.05),(0,-s*.03,0))
    b.box(l*1.06,.20,.34,R,(0,0,h*.76),b=.03);b.box(.30,.12,h*.13,R,(0,0,h*.86),b=.02)
    x=np.linspace(-1,1,40)
    for z0,e,m,la in((h*.955,.17,R,.62),(h*1.02,.09,N,.68)):
        V=[]
        for q in x:
            for y,z in((-.18,-e),(.18,-e),(.22,e),(-.22,e)):V.append((q*l*la,y,z0+z+.30*abs(q)**2.6))
        V=np.array(V);F=np.array([[4*i+a,4*i+4+a,4*i+4+(a+1)%4,4*i+(a+1)%4] for i in range(39) for a in range(4)]);F=np.vstack([F,[[3,2,1,0],[156,157,158,159]]]);W_=V[F.ravel()];FF=np.arange(len(W_)).reshape(-1,4);n=np.cross(W_[FF[:,1]]-W_[FF[:,0]],W_[FF[:,2]]-W_[FF[:,0]]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;b.met((W_,np.repeat(n,4,0),FF),m)
    P=courbe((-l*.38,-.24,h*.70),(0,-.26,h*.60),(l*.38,-.24,h*.70),n=14)       # corde sacree et papiers
    for k in range(2):t=np.arange(len(P));b.met(tube(P+.05*np.stack([t*0,np.cos(t*.9+k*PI),np.sin(t*.9+k*PI)],1),.055,8),PAILLE)
    for i in(5,11,17,23):
        q=P[i]
        for k in range(4):b.box(.13,.008,.16,mat('#e8e2d2',.8),(q[0]+(.05 if k%2 else -.03),q[1]-.02,q[2]-.12-k*.14),(0,.35 if k%2 else -.35,0),b=.002)
    return b.fin('torii')
def voyageur():
    """silhouette d'abord : grand chapeau, cape de paille, baton, lanterne ; visage dans l'ombre"""
    G={};r=np.random.default_rng(12);PE=mat('#b98a66',.6,sss=.1);IN=mat('#26324f',.9,'toile',5,.5,.3);BL=mat('#6d675b',.9,'toile',6,.5)
    b=Bati();b.met(sph(.105,20,(.9,1,1.15)),mat('#17151b',.95,'toile',6,.5),(0,0,1.47));b.met(sph(.13,16,(1,.95,.55)),mat('#5a1f22',.95,'toile',6,.5),(0,0,1.375));b.met(lathe([(.30,1.50),(.40,1.445),(.395,1.47),(.20,1.60),(.07,1.70),(.0,1.735)],48),PAILLE);k=1100;a=r.random(k)*2*PI;q=r.random(k);R=.03+.34*q;P=np.stack([np.cos(a)*R,np.sin(a)*R,1.725-R*.68],1);lames(b,P,np.stack([np.cos(a),np.sin(a),-.62+0*a],1),.10+.05*r.random(k),.016+0*a,PAILLE,.55+.7*r.random(k),0,1,1);b.met(tube(courbe((-.10,-.03,1.50),(0,-.10,1.375),(.10,-.03,1.50),n=8),.008,6),BL)
    b.met(lathe([(.0,.62),(.21,.62),(.20,.85),(.17,1.1),(.15,1.28),(.06,1.36),(0,1.37)],24),IN)
    for et,(z,R0,L) in enumerate([(.92,.17,.36),(1.12,.15,.38),(1.32,.08,.40)]):
        k=900;a=r.random(k)*2*PI;P=np.stack([np.cos(a)*R0,np.sin(a)*R0*.85,z+r.normal(0,.02,k)],1);lames(b,P,np.stack([np.cos(a)*(.55 if et<2 else .75),np.sin(a)*(.5 if et<2 else .7),-np.ones(k)],1),L*(.8+.4*r.random(k)),.017+0*a,PAILLE,(.4+.7*r.random(k))*[.7,.85,1][et],.12,2,2+et)
    G['corps']=b.fin('v_corps')
    for s in(0,1):
        b=Bati();b.met(tube([(0,0,0),(0,-.015,-.34)],[.085,.07],14),IN);b.met(tube([(0,-.015,-.30),(0,.01,-.62)],[.062,.045],14),BL);b.met(boite(.085,.24,.05,.02,3),PAILLE,(0,-.05,-.67));b.met(sph(.05,12,(.8,1.6,.7)),BL,(0,-.05,-.635));G[f'jb{s}']=b.fin(f'v_j{s}')
    b=Bati();b.met(tube([(-.18,0,1.24),(-.26,-.10,1.05),(-.24,-.26,1.02)],[.065,.055,.04],12),IN);b.met(sph(.04,12),PE,(-.24,-.29,1.02));b.met(tube([(-.235,-.30,0),(-.24,-.29,1.65)],.014,8),BOISN);G['baton']=b.fin('v_baton')
    b=Bati();b.met(tube([(.18,0,1.24),(.27,-.12,1.08),(.26,-.30,1.12)],[.065,.055,.04],12),IN);b.met(sph(.04,12),PE,(.26,-.33,1.12));b.met(tube([(.26,-.28,1.10),(.265,-.62,1.24)],.011,8),BOISN);G['bras']=b.fin('v_bras')
    b=Bati();n=30;z=np.linspace(0,1,n);R=.105*np.sin(np.clip(z*.86+.07,0,1)*PI)**.55+.006*np.cos(z*PI*2*9);b.met(lathe(np.stack([R,-.05-.30*(1-z)],1),28),mat('#ff8a34',.9,emit=2.9),v=0,c=np.repeat((.62+.30*np.cos(z*PI*2*9))*(.55+.75*np.sin(np.clip(z,0,1)*PI)),28));
    for q in(-.05,-.35):b.met(cyl(.055,.055,.03,18),mat('#15100c',.4),(0,0,q-.015))
    b.met(tube([(0,0,.0),(0,0,-.05)],.004,5),BOISN);G['lant']=b.fin('v_lant');G['feu']=lampe('#ff8a30',38,(0,0,0),.10);return G
def marche(G,p,rz,t,k=1.,bal=1.):
    """pas a 1,6 Hz ; k=0 : immobile"""
    w=2*PI*.8*t;B=Matrix.LocRotScale(Vector(p)+Vector((0,0,.028*k*abs(math.sin(w)))),Euler((.05*k,0,rz)),None);G['corps'].matrix_world=B@Euler((0,.02*k*math.sin(w),0)).to_matrix().to_4x4()
    for s in(0,1):G[f'jb{s}'].matrix_world=B@Matrix.LocRotScale(Vector(((s*2-1)*.09,0,.70)),Euler((.42*k*math.sin(w+s*PI),0,0)),None)
    G['baton'].matrix_world=B@Euler((.10*k*math.sin(w),0,0)).to_matrix().to_4x4();G['bras'].matrix_world=B;L=B@Vector((.265,-.62,1.235));G['lant'].matrix_world=Matrix.LocRotScale(L,Euler((.10*bal*math.sin(w*1+.6),.12*bal*math.sin(w*.5),rz)),None);G['feu'].location=L+Vector((0,0,-.2));G['L']=L
def monde():
    G={};r=np.random.default_rng(3)
    # eau
    EA=mat('#0a1418',.05,spec=.8,nom='eau');T=EA.node_tree;n=T.nodes;pr=n[EA['p']];no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.6;no.inputs['Detail'].default_value=3;tc=n.new('ShaderNodeNewGeometry');mp=n.new('ShaderNodeMapping');mp.name='onde';mp.inputs['Scale'].default_value=(1,.35,1);T.links.new(tc.outputs['Position'],mp.inputs[0]);T.links.new(mp.outputs[0],no.inputs[0]);bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.09;bu.inputs['Distance'].default_value=.05;T.links.new(no.outputs[0],bu.inputs['Height']);T.links.new(bu.outputs[0],pr.inputs['Normal']);G['ondem']=mp
    G['eau']=plan('eau',300,300,EA,p=(0,60,0),r=(0,0,0))
    # chemin central et diguettes
    b=Bati()
    def digue(b,a,c,l,h,g):
        a,c=np.array(a,float),np.array(c,float);L=np.linalg.norm(c-a);n=max(4,int(L/.35));u=np.linspace(0,1,n);w=np.linspace(-1,1,11);d=(c-a)/L;s=np.array([-d[1],d[0]]);U,Q=np.meshgrid(u,w,indexing='ij');XY=a+U[...,None]*(c-a)+s*(Q*l*(1+.12*np.sin(U*L*1.3+g)))[...,None];Z=h*np.clip(1-np.abs(Q)**3.2,0,1)-.06;P3=np.stack([XY[...,0],XY[...,1],Z],2);Z=Z+.06*bruit(P3.reshape(-1,3),1.4,3,g).reshape(Z.shape);V=np.stack([XY[...,0],XY[...,1],Z],2).reshape(-1,3);i,j=np.meshgrid(np.arange(n-1),np.arange(10),indexing='ij');i,j=i.ravel(),j.ravel();m=11;F=np.stack([i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1],1);N=lisse(V,F)
        if N[:,2].mean()<0:F=F[:,::-1];N=-N
        b.met((V,N,F),TERRE,v=0);k=int(L*70);q=r.random(k);e=np.sign(r.random(k)-.5)*(.55+.42*r.random(k));P=np.c_[a+q[:,None]*(c-a)+s*(e*l)[:,None],np.full(k,h*.55)];lames(b,P,np.stack([r.normal(0,.35,k),r.normal(0,.35,k),np.ones(k)],1),.12+.26*r.random(k)**2,.014+0*q,HERBE,.5+.7*r.random(k),.25,2,g)
    digue(b,(0,-14),(0,62),1.15,.34,1)
    q=r.random(1500);lames(b,np.c_[r.normal(0,.16,1500),-14+q*76*.6,np.full(1500,.27)],np.stack([r.normal(0,.5,1500),r.normal(0,.5,1500),np.ones(1500)],1),.05+.10*r.random(1500),.010+0*q,HERBE,.5+.6*q,.25,2,5)
    X0=[-34,-22,-11.5,11,21.5,33];Y0=[-9,0,9.5,20,31,44]
    for i,x in enumerate(X0):digue(b,(x,-12),(x+1.5*math.sin(i*3),58),.42,.26,2+i)
    for i,y in enumerate(Y0):digue(b,(-46,y+1.2*math.sin(i)),(-1,y),.40,.25,9+i);digue(b,(1,y+.6),(46,y+1.6*math.sin(i*2)),.40,.25,19+i)
    G['digues']=b.fin('digues')
    # riz : carreaux instancies
    car=[]
    for g in range(3):
        b=Bati();x,y=np.meshgrid(np.arange(0,5,.30),np.arange(0,4.5,.28));p=np.stack([x.ravel(),y.ravel()],1);p=p+r.normal(0,.03,p.shape);p=np.repeat(p,8,0)+r.normal(0,.025,(len(p)*8,2));k=len(p);lames(b,np.c_[p,np.full(k,-.02)],np.stack([r.normal(0,.28,k),r.normal(0,.28,k),np.ones(k)],1),.26+.20*r.random(k),.013+0*p[:,0],RIZ,.45+.75*r.random(k),.28,3,g);o=b.fin(f'riz{g}');o.location.z=-90;car.append(o)
    G['riz']=[]
    for a,c in zip([-45]+X0,X0+[45]):
        for d,e in zip([-12]+Y0,Y0+[56]):
            if (int(a*3+d*5)%5==0):continue                                    # parcelle miroir, sans riz
            x=a+.9
            while x<c-5.2 or x==a+.9:
                y=d+.9
                while y<e-4.8 or y==d+.9:
                    if not(x<11 and x+5>-11.5):q=D.objects.new('rz',car[int(r.integers(3))].data);COL.objects.link(q);q.location=(x,y,0);q.rotation_euler=(0,0,PI if r.random()<.5 else 0);q.rotation_euler[2] and setattr(q,'location',(x+5,y+4.5,0));G['riz'].append(q)
                    y+=4.75
                x+=5.2
    for x in(1.45,6.3,-6.45,-11.0):
        for y in np.arange(-11,50,4.75):q=D.objects.new('rz',car[int(r.integers(3))].data);COL.objects.link(q);q.location=(x,float(y),0);G['riz'].append(q)
    # collines et foret
    b=Bati();n,m=150,46;X,Y=np.meshgrid(np.linspace(-150,150,n),np.linspace(58,150,m),indexing='ij');q=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1);col=lambda X,Y:np.clip((Y-60)/26,0,1)**1.3*(7+9*np.abs(np.sin(X*.031+.8))+7*np.abs(X/70)**1.2)*np.clip(1-(Y-110)/60,.2,1)
    Z=col(X,Y)+1.2*bruit(q,.06,3,4).reshape(X.shape)-.4;V=np.stack([X,Y,Z],2).reshape(-1,3);i,j=np.meshgrid(np.arange(n-1),np.arange(m-1),indexing='ij');i,j=i.ravel(),j.ravel();F=np.stack([i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1],1);b.met((V,lisse(V,F),F),mat('#22301f',.95,'grain',.1,.6),v=0);G['coll']=b.fin('coll')
    ce=[cedre(g) for g in range(4)]
    for o in ce:o.location.z=-90
    G['arbres']=[]
    for _ in range(620):
        x=r.uniform(-120,120);y=62+r.random()**1.5*48
        if abs(x)<15+0*y and y<74:continue
        q=D.objects.new('cd',ce[int(r.integers(4))].data);COL.objects.link(q);q.location=(x,y,float(col(np.array(x),np.array(y)))-.5);k=r.uniform(.45,.95);q.scale=(k,k,k*r.uniform(.9,1.2));q.rotation_euler=(0,0,r.random()*6);G['arbres'].append(q)
    # village
    G['mais']=[];mk=[minka(g) for g in range(3)]
    for i,(x,y,rz,k) in enumerate([(-13,55,.25,1),(-25,60,.5,1.05),(12,57,-.2,.95),(25,59,-.45,1.1),(-39,58,.4,1),(40,57,-.5,1),(-5.5,66,.1,.9),(18,68,-.1,.9)]):
        q=mk[i] if i<3 else D.objects.new('mk',mk[i%3].data);i>=3 and COL.objects.link(q);q.location=(x,y,float(col(np.array(x),np.array(y)))*.6+.1);q.rotation_euler=(0,0,rz);q.scale=(k,)*3;G['mais'].append(q)
    G['torii']=torii();G['torii'].location=(0,15,.2)
    G['lune']=plan('lune',2,2,voile('lune',tex_lune,'#ffffff',2.6));G['nuages']=[plan(f'nu{i}',260,46,voile(f'nuages_{i}',tex_nuages,c,f,a)) for i,(c,f,a) in enumerate([('#3a5f8f',.55,.85),('#d0563a',.75,.7)])];G['brumes']=[plan(f'br{i}',l,h,voile(f'brume_{i}',tex_brume,c,.42,a)) for i,(l,h,c,a) in enumerate([(120,13,'#6f93c0',.85),(170,22,'#5f86b8',.85),(230,34,'#7a7fb0',.75),(34,2.6,'#7fa3cc',.55),(60,5,'#7fa3cc',.55)])]
    return G
# ---------- plans ----------
M={};Z={};V_={}
def lune(p,r,y=230):G=M['lune'];G.location=p;G.scale=(r,r,r);q=(CAM.location-Vector(p)).to_track_quat('Z','Y');G.rotation_euler=q.to_euler()
def nuit(expo=.35,brume=(26,.75,.80),rouge=1.7,bleu=1.15,nappe=(.75,16),ctr=(.15,1,.42),amb=.55):
    lumiere(dict(ciel=['#1d3a63','#142c54','#0a1a3a','#040a1c'],sol=((-.75,-.9,.8),'#a9c0ec',bleu,6),halo=('#d8482a',.10,.16),astre=ctr,brume=('#1c3358',brume[0],brume[1],brume[2]),brume_s='#6a3440',nappe=nappe,amb=amb,contre=(ctr,'#ff6e48',rouge),etoiles=.5,expo=expo));M['ctr']=ctr
def nues(y,z,dx,k=1,i=None):
    for j,q in enumerate(M['nuages']):q.location=(dx*(1+j*.5)+(-20 if j else 26),y+j*4,z+(j*15-6)*k);q.scale=(k,)*3;q.rotation_euler=(PI/2,0,0)
def bru(L):
    for q,(x,y,z,k) in zip(M['brumes'],L):q.location=(x,y,z);q.scale=(k,)*3
def visible(**k):
    for n in('eau','digues','riz','coll','arbres','mais','torii','lune','nuages','brumes'):
        o=M[n];v=k.get(n,True)
        for q in(o if isinstance(o,list) else [o]):q.hide_render=not v
    for o in Z['g'].tous():o.hide_render=not k.get('geant',True)
    for n,o in V_.items():
        if n!='L':o.hide_render=not k.get('voy',True)
def respire(t,a=1):return .018*a*math.sin(t*1.7),.012*a*math.sin(t*1.1+1)
def p1(u,t,T):
    visible();nuit();s,q=respire(t);Z['g'].pose(p=(1.5,104,-8),r=(.0,0,-.02),k=6.4,lomb=(.25,0,0),thor=(.12+s,0,.02*math.sin(t)),cou=(.10,0,0),tete=(.06+q,.03*math.sin(t*.9),.04*math.sin(t*.7)),mach=machoire_t(T),bras=(((-.55,-.25,-.35),(-.95,0,0),(-.3,0,0)),((-.75,.25,.35),(-.85,0,0),(-.3,0,0))),doigts=((.35,.45),(.3,.5)))
    marche(V_,(-.25,2.4-1.15*t,.30),0,T);cadre((.34,-4.6-.35*t,.80),(.05,6,mix(3.35,3.75,u)),52,f=5.6,net=mix(6.6,4.0,u),t=t,tremble=.18);lune((10,235,98),36);nues(170,64,t*1.2);bru([(-10,63,3.2,1),(12,74,9,1),(0,98,14,1),(-13,22,.5,1),(16,34,1.0,1)])
def p2(u,t,T):
    visible(torii=False,mais=False,voy=False,riz=False);nuit(expo=.45,brume=(60,.35,.7),rouge=4.2,bleu=1.15,ctr=(.45,1,.35));s,q=respire(t);Z['g'].pose(p=(0,104,-13),k=6.,lomb=(.25,0,0),thor=(.12+s,0,0),cou=(.14,0,.03*math.sin(t*.8)),tete=(.10+q,.07*math.sin(t*.9),mix(.34,.10,ss(0,1,u))),mach=machoire_t(T,.36),bras=(((-.55,-.25,-.35),(-.95,0,0),(-.3,0,0)),((-.75,.25,.35),(-.85,0,0),(-.3,0,0))))
    c=Z['g'].P['crane'].translation;cadre((c.x-9,c.y-78+7*u,c.z-20),(c.x+.2,c.y-3,c.z-2.2),mix(26.5,23,u),.03*math.sin(t*.6),f=1.2,t=t,tremble=.10);lune((c.x+24,235,c.z+38),30);nues(185,c.z+14,t*2);bru([(-10,60,4,1),(12,74,9,1),(0,90,c.z-26,1),(-13,22,.5,1),(16,34,1.0,1)])
def pas(t,v=.42):
    """marche lourde : (hanche,genou,cheville) x2, rebond"""
    w=2*PI*v*t;L=[]
    for s in(0,1):a=w+s*PI;h=-.12-.42*math.sin(a);g=.12+.62*max(0,math.cos(a))**1.3;L.append((h,g,-.05-.35*math.sin(a+.7)*.5))
    return L,abs(math.sin(w))
def p4(u,t,T):
    visible(torii=False);nuit(expo=.45,brume=(30,.6,.8),rouge=3.6,bleu=1.0,ctr=(.1,1,.30),nappe=(.8,10));L,h=pas(T);x=mix(-10.8,2.4,u);Z['g'].pose(p=(x,41,15.2+.5*h),r=(.10,0,1.25),k=1.75,lomb=(.35,0,.10*math.sin(2*PI*.42*T)),thor=(.22,0,-.22*math.sin(2*PI*.42*T)),cou=(-.10,0,-.45),tete=(.02,.05*math.sin(t*2),-.55+.25*math.sin(t*1.1)),mach=machoire_t(T,.34),bras=(((.45*math.sin(2*PI*.42*T)-.25,0,-.1),(-.45,0,0),(-.1,0,0)),((-.45*math.sin(2*PI*.42*T)-.25,0,.1),(-.45,0,0),(-.1,0,0))),jambes=L)
    marche(V_,(3.4-.5*t,9.6,.27),-PI/2,T);cadre((mix(-1.2,.6,u),-7.4,1.15),(mix(-1.5,1.5,u),40,12.6),46,f=8,net=30,t=t,tremble=.22);lune((20,240,96),36);nues(180,62,t*2.4);bru([(-10,63,3.2,1),(12,78,9,1),(0,98,14,1),(-3,16,.7,1),(6,34,1.6,1)])
def ecoute(u,t,T,geant):
    visible(torii=False,mais=True,geant=True);nuit(expo=.42,brume=(20,.8,.8),rouge=1.9,ctr=(-.5,1,.40));k=1-ss(.2,.7,t) if geant else 0;marche(V_,(.16,-.55 if 0 else mix(.0,-.35,ss(0,.7,t)) if geant else -.35,.30),.32,T if k else 0,k);V_['corps'].rotation_euler.z+=.10*math.sin(T*.7)
    cadre((-.10,mix(-4.55,-4.35,u),1.12),(-.02,.2,mix(1.86,1.92,u)),46,f=2.8,net=4.15,t=T,tremble=.16);lune((-15,235,104),36);nues(180,52,T*1.2);bru([(-10,63,3.2,1),(12,74,9,1),(0,98,14,1),(-13,22,.5,1),(16,34,1.0,1)])
def p5(u,t,T):
    ecoute(u,t,T,1);s,q=respire(t);Z['g'].pose(p=(-10,106,-10),r=(0,0,.10),k=6.2,lomb=(.25,0,0),thor=(.12+s,0,0),cou=(.10,0,0),tete=(.06+q,0,.30*math.sin(t*.9)),mach=machoire_t(T),bras=(((-.55,-.25,-.35),(-.95,0,0),(-.3,0,0)),((-.75,.25,.35),(-.85,0,0),(-.3,0,0))))
def p6(u,t,T):
    """meme cadre, montagne vide. Le crane glisse derriere lui sans un bruit ; les yeux ne s'allument qu'a la fin"""
    ecoute(1,t,T,0);e=doux(ss(1.25,3.1,t));al=0 if t<3.05 else (.7 if t<3.12 else .1 if t<3.2 else min(1,.4+(t-3.2)*4));k=1.5;Z['g'].yeux(al)
    Z['g'].pose(p=(0,0,0),k=k,lomb=(.5,0,0),thor=(.2,0,0),cou=(.15,0,0),mach=.10+.10*ss(3.0,4.2,t),bras=(None,None));Z['g'].tete_a(Matrix.LocRotScale(Vector((mix(8.8,.55,e),mix(10.5,5.6,e),mix(5.2,3.62,e))),Euler((mix(.05,.16,e),mix(-.35,.10,e)+.02*math.sin(t),mix(.75,.06,e))),Vector((k*1.25,)*3)))
    fl=1-.8*ss(1.9,2.4,t)*(.5+.5*math.sin(t*41)*math.sin(t*17));V_['feu'].data.energy=38*max(.12,fl)
doux=lambda u:u*u*(3-2*u)
def p7(u,t,T):
    """on leve les yeux le long du corps ; la gueule descend, s'ouvre, se referme sur l'image"""
    visible(torii=False,mais=False,riz=False,digues=False,arbres=False,coll=False,eau=False,brumes=False,voy=False);nuit(expo=.55,brume=(60,.1,.3),rouge=4.6,bleu=.75,ctr=(.45,.55,1),amb=.6);up=ss(0,.36,u);d=ss(.26,.95,u)**1.35;f=ss(.955,.992,u);k=1.55;o=mix(.05,.98,ss(.42,.88,u))*(1-f)
    Z['g'].pose(p=(0,0,0),k=k,mach=o,cou=(.25,0,0),lomb=(.2,0,0));Z['g'].tete_a(Matrix.LocRotScale(Vector((0,mix(2.6,-2.55,d),mix(14.5,3.55,d))),Euler((mix(.80,1.42,ss(.1,.9,u))+.03*math.sin(t*1.3),.05*math.sin(t*1.1),0)),Vector((k*1.25,)*3)))
    V_['feu'].hide_render=False;V_['feu'].location=(.7,-1.9,.7);V_['feu'].data.energy=48*(.8+.2*math.sin(t*37)*math.sin(t*13))
    cadre((0,-.6,1.6),(0,mix(9,.5,up),mix(4.4,11,up)),mix(54,76,d),.05*math.sin(t*.9),f=8,net=max(1.0,mix(12,1.6,d)),t=t,tremble=.5+1.2*ss(.6,.95,u));lune((-22,70,190),46);nues(60,150,t*2)
PLANS=[('p1',0,3.2,p1),('p2',3.2,6.4,p2),('p4',14.4,18.2,p4),('p5',18.2,21.6,p5),('p6',21.6,26,p6),('p7',26,30.4,p7)]
def main():
    mode,*a=sys.argv[1:];HD=mode=='hd';mode='essai' if HD else mode;w,h,sp=(270,480,12) if mode=='essai' and not HD else (int(os.environ.get('LARG','1080')),int(os.environ.get('HAUT','1920')),int(os.environ.get('ECH','4')));dos=f'{TMP}/{"essai" if mode=="essai" else "im"}';os.makedirs(dos,exist_ok=True)
    M.update(monde());Z['g']=Geant();V_.update(voyageur());moteur(w,h,sp,mode!='essai');c=S.cycles;c.diffuse_bounces=1;c.max_bounces=3;c.glossy_bounces=2;c.transparent_max_bounces=16;c.denoising_prefilter='FAST';objs=[*M['nuages'],M['lune'],CAM]+[o for n,o in V_.items() if n!='L']
    for nom,ta,tb,an in PLANS:
        if a and not any(q.split(':')[0]==nom for q in a):continue
        f0,f1=round(ta*FPS),round(tb*FPS);fr=list(range(f0,f1))
        if mode=='essai':us=[float(x) for q in a if q.startswith(nom+':') for x in q.split(':')[1].split(',')] or [.5];fr=[round(f0+u*(f1-1-f0)) for u in us]
        for f in fr:
            p=f'{dos}/{nom}_{f:04d}.png' if mode=='essai' else f'{dos}/{f:04d}.png'
            if mode=='rendu' and os.path.exists(p):continue
            V_['feu'].data.energy=38;Z['g'].yeux(1)
            for o in objs+Z['g'].tous():o.animation_data_clear()
            cd.animation_data_clear();pose=lambda x:an(max(0,(x/FPS-ta)/(tb-ta)),max(0,x/FPS-ta),x/FPS)
            if mode!='essai':
                for e in(-.3,.3):
                    pose(f+e);Z['g'].cle(f+e);cd.keyframe_insert('lens',frame=f+e);cd.dof.keyframe_insert('focus_distance',frame=f+e)
                    for o in objs:o.rotation_mode=='XYZ' and cle([o],f+e)
                lineaire()
            else:pose(f)
            M['ondem'].inputs['Location'].default_value=(f*.004,f*.012,f*.006)
            if mode!='essai':S.frame_set(f)
            S.render.filepath=p;bpy.ops.render.render(write_still=True);print('OK',p,flush=True)
if __name__=='__main__':main()
