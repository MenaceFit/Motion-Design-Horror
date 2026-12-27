"""Socle : geometrie numpy (normales exactes), materiaux, brume, ciel, lumiere, camera, animation cle par cle."""
import bpy,math,random,os,sys,numpy as np
from mathutils import Vector,Matrix,Euler
from scipy.ndimage import map_coordinates
D=bpy.data;PI=math.pi;ICI=os.path.dirname(os.path.abspath(__file__));TMP=os.environ.get('STUDIO_TMP','/tmp/studio');os.makedirs(TMP,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;COL=S.collection
mix=lambda a,b,u:a+(b-a)*u
def ss(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
def outC(u):u=min(1,max(0,u));return 1-(1-u)**3
def back(u):u=min(1,max(0,u));return 1+2.7*(u-1)**3+1.7*(u-1)**2
def lin(h):
    if not isinstance(h,str):return tuple(h[:3])
    h=h.lstrip('#');h=h if len(h)==6 else ''.join(q*2 for q in h);c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
_lat=np.random.default_rng(3).random((32,32,32))
def bruit(p,f=1.,o=3,s=0):
    p=np.asarray(p,float);r=0;a=1;t=0
    for k in range(o):r=r+a*map_coordinates(_lat,(p*f+s*7.3+k*11.7).T,order=1,mode='grid-wrap');t+=a;a*=.5;f*=2.03
    return r/t*2-1
# ---------- primitives : (V,N,F) ----------
def rot(rx=0,ry=0,rz=0):return np.array(Euler((rx,ry,rz)).to_matrix())
_bt={}
def boite(sx,sy,sz,r=.03,s=2,n=0):
    """pave arrondi ; n>0 : faces subdivisees (tissu)"""
    r=min(r,min(sx,sy,sz)*.499);h=np.array([sx,sy,sz])/2-r;k=(s,n)
    if k not in _bt:
        a=[(-1,-math.tan(PI/4*(1-i/s))) for i in range(s)]+[(-1,0)]+[(-1+2*(i+1)/(n+1),0) for i in range(n)]+[(1,0)]+[(1,math.tan(PI/4*(i+1)/s)) for i in range(s)]
        m=len(a);I=[];O=[];F=[]
        for ax in range(3):
            for sg in(-1,1):
                b=len(I)
                for i in range(m):
                    for j in range(m):
                        p=[0]*3;o=[0]*3;p[ax]=sg;o[ax]=sg;u,v=(ax+1)%3,(ax+2)%3;p[u],o[u]=a[i];p[v],o[v]=a[j];I.append(p);O.append(o)
                for i in range(m-1):
                    for j in range(m-1):
                        q=[b+i*m+j,b+(i+1)*m+j,b+(i+1)*m+j+1,b+i*m+j+1];F.append(q if sg>0 else q[::-1])
        O=np.array(O,float);O/=np.linalg.norm(O,axis=1)[:,None];_bt[k]=(np.array(I,float),O,np.array(F))
    I,O,F=_bt[k];return I*h+O*r,O.copy(),F
def lathe(prof,n=24,lisse=True):
    """prof : [(r,z),...] de bas en haut"""
    p=np.array(prof,float);d=np.gradient(p,axis=0);nr=np.stack([d[:,1],-d[:,0]],1);nr/=np.linalg.norm(nr,axis=1)[:,None]+1e-9
    a=np.arange(n)*2*PI/n;c,s=np.cos(a),np.sin(a);V=np.stack([np.outer(p[:,0],c),np.outer(p[:,0],s),np.repeat(p[:,1:],n,1)],2).reshape(-1,3);N=np.stack([np.outer(nr[:,0],c),np.outer(nr[:,0],s),np.repeat(nr[:,1:],n,1)],2).reshape(-1,3)
    i,j=np.meshgrid(np.arange(len(p)-1),np.arange(n),indexing='ij');i,j=i.ravel(),j.ravel();k=(j+1)%n;return V,N,np.stack([i*n+j,i*n+k,(i+1)*n+k,(i+1)*n+j],1)
def cyl(r1,r2,h,n=24,b=.02):
    b=min(b,h*.3,max(r1,r2)*.4);P=[(0,0),(max(r1-b,0),0)]+[(r1-b+b*math.sin(q*PI/6),b-b*math.cos(q*PI/6)) for q in(0.01,1,2,3)]+[(r2-b+b*math.cos(q*PI/6),h-b+b*math.sin(q*PI/6)) for q in(0,1,2,2.99)]+[(max(r2-b,0),h),(0,h)];return lathe([(max(a,0),c) for a,c in P],n)
def sph(r=1,n=20,e=(1,1,1)):
    a=np.linspace(-PI/2,PI/2,n//2+1);V,N,F=lathe(np.stack([np.cos(a),np.sin(a)],1),n);N=V.copy();e=np.array(e);N=N/e;N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;return V*e*r,N,F
def tube(P,R,n=8,bouts=True):
    P=np.array(P,float);R=np.broadcast_to(np.array(R,float),(len(P),)).copy();T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    if bouts:P=np.vstack([P[:1]-T[:1]*R[0]*.6,P[:1]-T[:1]*R[0]*.35,P,P[-1:]+T[-1:]*R[-1]*.35,P[-1:]+T[-1:]*R[-1]*.6]);R=np.r_[0,R[0]*.72,R,R[-1]*.72,0];T=np.vstack([T[:1],T[:1],T,T[-1:],T[-1:]])
    u=np.cross(T[0],[0,0,1.]);u=u if np.linalg.norm(u)>.1 else np.cross(T[0],[1.,0,0]);u/=np.linalg.norm(u);V=[];N=[];a=np.arange(n)*2*PI/n
    for p,r,t in zip(P,R,T):
        u=u-t*np.dot(u,t);u/=np.linalg.norm(u)+1e-9;v=np.cross(t,u);d=np.outer(np.cos(a),u)+np.outer(np.sin(a),v);V.append(p+d*r);N.append(d)
    V,N=np.vstack(V),np.vstack(N);i,j=np.meshgrid(np.arange(len(P)-1),np.arange(n),indexing='ij');i,j=i.ravel(),j.ravel();k=(j+1)%n;return V,N,np.stack([i*n+j,i*n+k,(i+1)*n+k,(i+1)*n+j],1)
def courbe(*p,n=10):
    """Catmull-Rom"""
    p=np.array(p,float);q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);o=[]
    for i in range(1,len(q)-2):
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*q[i])+(-q[i-1]+q[i+1])*t+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*t*t+(-q[i-1]+3*q[i]-3*q[i+1]+q[i+2])*t**3))
    return np.vstack([o,p[-1]])
def prisme(poly,h,b=.02):
    """polygone (x,y) convexe ou presque, extrude en z, bord chanfreine"""
    p=np.array(poly,float);n=len(p);c=p.mean(0)
    def ret(d):
        e=np.roll(p,-1,0)-p;q=np.stack([e[:,1],-e[:,0]],1);q/=np.linalg.norm(q,axis=1)[:,None]+1e-9;m=q+np.roll(q,1,0);m/=np.linalg.norm(m,axis=1)[:,None]+1e-9;return p-m*d,m
    A,m=ret(0);B,_=ret(b);z=lambda P,q:np.c_[P,np.full(n,q)];N0=np.c_[m,np.zeros(n)];N1=np.c_[m*.7,np.full(n,.7)];up=np.tile([0,0,1.],(n,1))
    V=np.vstack([z(A,0),z(A,h-b),z(ret(b*.3)[0],h-b*.3),z(B,h),z(B,h)]);N=np.vstack([N0,N0,N1,up,up]);F=[]
    for k in range(3):F+=[[k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i] for i in range(n)]
    return V,N,F+[list(range(4*n,5*n))]
def lisse(V,F):
    F3=np.array([f[:3] for f in F]);N=np.zeros_like(V);k=np.unique(np.round(V,5),axis=0,return_inverse=True)[1].ravel();fn=np.cross(V[F3[:,1]]-V[F3[:,0]],V[F3[:,2]]-V[F3[:,0]]);A=np.zeros((k.max()+1,3))
    for c in range(4 if len(F[0])==4 else 3):np.add.at(A,k[np.array([f[c] for f in F])],fn)
    N=A[k];return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
def tissu(sx,sy,sz,r=.1,n=14,amp=.03,f=1.1,g=0,plis=None):
    V,N,F=boite(sx,sy,sz,r,3,n);w=bruit(V*[1,1,.6],f,2,g);d=amp*(1-np.abs(w)*2.4)
    if plis:
        for z0,a,l in plis:d=d+a*np.exp(-((V[:,2]-z0)/l)**2)*np.sin(V[:,2]*28+6*bruit(V,.9,1,g+3)*2)*(.6+.4*bruit(V,.7,1,g+5))
    V=V+N*d[:,None];return V,lisse(V,F),F
# ---------- assembleur ----------
class Bati:
    def __init__(s):s.V=[];s.N=[];s.F=[];s.M=[];s.C=[];s.n=0;s.mats=[];s.pile=[(np.eye(3),np.zeros(3),1.)];s.r=random.Random(5)
    def pousse(s,p=(0,0,0),r=(0,0,0),k=1.):R,T,K=s.pile[-1];s.pile.append((R@rot(*r),T+R@(np.array(p,float)*K),K*k));return s
    def __enter__(s):return s
    def __exit__(s,*a):s.pile.pop()
    def met(s,g,m,p=(0,0,0),r=(0,0,0),v=.06,c=None):
        V,N,F=g;R,T,K=s.pile[-1]
        if any(r):q=rot(*r);V=V@q.T;N=N@q.T
        V=(V+np.array(p))*K@R.T+T;N=N@R.T
        if m not in s.mats:s.mats.append(m)
        s.V.append(V);s.N.append(N);s.F.append((F,s.n));s.M.append((s.mats.index(m),len(F)));q=1+s.r.uniform(-v,v);s.C.append(np.ones(len(V))*q*(1 if c is None else c));s.n+=len(V)
    def box(s,x,y,z,m,p=(0,0,0),r=(0,0,0),b=.02,g=1,v=.06):s.met(boite(x,y,z,b,g),m,p,r,v)
    def fin(s,nom,parent=None,montre=True):
        if not s.V:return None
        V=np.vstack(s.V);N=np.vstack(s.N);me=D.meshes.new(nom);L=[];st=[];nb=0
        for F,o in s.F:
            if isinstance(F,np.ndarray):L.append((F+o).ravel());st.append(np.full(len(F),F.shape[1]))
            else:
                for f in F:L.append(np.array(f)+o);st.append([len(f)])
        L=np.concatenate(L).astype(np.int32);st=np.concatenate(st).astype(np.int32);me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype(np.float32).ravel());me.loops.add(len(L));me.loops.foreach_set('vertex_index',L);me.polygons.add(len(st));me.polygons.foreach_set('loop_start',np.r_[0,np.cumsum(st)[:-1]].astype(np.int32))
        me.polygons.foreach_set('material_index',np.concatenate([np.full(k,i) for i,k in s.M]).astype(np.int32));me.polygons.foreach_set('use_smooth',np.ones(len(st),bool));me.update(calc_edges=True);me.validate()
        me.normals_split_custom_set_from_vertices(N.astype(np.float32));a=me.attributes.new('v','FLOAT','POINT');a.data.foreach_set('value',np.concatenate(s.C).astype(np.float32))
        for m in s.mats:me.materials.append(m)
        o=D.objects.new(nom,me);COL.objects.link(o)
        if parent:o.parent=parent
        return o
def vide(nom,parent=None,p=(0,0,0)):o=D.objects.new(nom,None);COL.objects.link(o);o.parent=parent;o.location=p;return o
def _sculpte(pieces,voxel,lissage=5,amp=0,f=3):
    """fusionne des volumes en une matiere continue (cheveux, monstre) ; rend (V,N,F)"""
    b=Bati();m=D.materials.new('x')
    for g in pieces:b.met(g,m,v=0)
    o=b.fin('_s');q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=voxel;q=o.modifiers.new('l','SMOOTH');q.factor=.5;q.iterations=lissage
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();V=np.empty(len(e.vertices)*3,np.float32);e.vertices.foreach_get('co',V);V=V.reshape(-1,3).astype(float);n=len(e.polygons);F=np.empty(len(e.loops),np.int32);e.loops.foreach_get('vertex_index',F);F=F.reshape(-1,4)
    D.objects.remove(o,do_unlink=True);N=lisse(V,F)
    if amp:V=V+N*(amp*bruit(V,f,3))[:,None];N=lisse(V,F)
    return V,N,F
# ---------- textures ----------
def sculpte(pieces,voxel,lissage=5,amp=0,f=3):
    """memorise le resultat sur disque : un personnage se reconstruit en une seconde"""
    import hashlib;h=hashlib.md5(repr((voxel,lissage,amp,f)).encode())
    for V,_,F in pieces:h.update(np.ascontiguousarray(np.round(np.asarray(V,float),5)).tobytes());h.update(repr(len(F)).encode())
    d=TMP+'/sculpt';os.makedirs(d,exist_ok=True);p=f'{d}/{h.hexdigest()}.npz'
    if os.path.exists(p):z=np.load(p);return z['V'],z['N'],z['F']
    V,N,F=_sculpte(pieces,voxel,lissage,amp,f);F_=np.array(F)
    if F_.dtype!=object:np.savez(p+f'.{os.getpid()}.npz',V=V,N=N,F=F_);os.replace(p+f'.{os.getpid()}.npz',p)
    return V,N,F
def _img(nom,a,couleur=True):
    p=f'{TMP}/{nom}.png'
    if not os.path.exists(p):
        import cv2;cv2.imwrite(p,(np.clip(a() if callable(a) else a,0,1)*255).astype(np.uint8))
    i=D.images.load(p,check_existing=True);i.colorspace_settings.name='Non-Color';return i
def _tuile(n,f,o=5,s=0):
    y,x=np.mgrid[0:n,0:n]/n;r=0;a=1;t=0;g=np.random.default_rng(s)
    for k in range(o):
        L=g.random((f,f));r=r+a*map_coordinates(L,[y.ravel()*f,x.ravel()*f],order=3 if k<3 else 1,mode='grid-wrap').reshape(n,n);t+=a;a*=.55;f*=2
    r=r/t;return (r-r.min())/(r.max()-r.min())
def _brique():
    n=1024;y,x=np.mgrid[0:n,0:n]/n;ny,nx=16,8;j=np.floor(y*ny);xx=(x*nx+(j%2)*.5)%nx;i=np.floor(xx);fx=xx-i;fy=y*ny-j;q=_tuile(n,16,4,2)*.05;d=np.minimum(np.minimum(fx,1-fx)*2,np.minimum(fy,1-fy))-q;h=np.clip((d-.03)/.07,0,1);g=np.random.default_rng(1).random((ny,nx));c=g[j.astype(int),i.astype(int)];return h*(.62+.3*c+.08*_tuile(n,32,3,4))
TEX={'grain':(lambda:_img('grain',lambda:_tuile(1024,8,6,1)),.5),'enduit':(lambda:_img('enduit',lambda:.55*_tuile(1024,4,7,5)+.45*_tuile(1024,40,3,6)),.35),'asphalte':(lambda:_img('asphalte',lambda:np.clip(.35*_tuile(1024,6,4,7)+.65*np.random.default_rng(2).random((1024,1024))**1.5,0,1)),.5),'brique':(lambda:_img('brique',_brique),.5),
 'maille':(lambda:_img('maille',lambda:(lambda y,x:.5+.5*np.sin(x*2*PI*64+np.abs(np.sin(y*PI*64))*2)*np.abs(np.sin(y*PI*64)))(*np.mgrid[0:1024,0:1024]/1024.)),1.),'toile':(lambda:_img('toile',lambda:(lambda y,x:.5+.25*np.sin(x*2*PI*90)*np.sign(np.sin(y*2*PI*45))+.25*np.sin(y*2*PI*90)+.15*_tuile(1024,16,4,8)-.07)(*np.mgrid[0:1024,0:1024]/1024.)),1.),'bois':(lambda:_img('bois',lambda:(lambda y,x:np.clip(.5+.5*np.sin(40*(x+.12*_tuile(1024,3,3,9))+3*_tuile(1024,5,3,10))*.5+.3*(_tuile(1024,64,2,11)-.5),0,1))(*np.mgrid[0:1024,0:1024]/1024.)),.6)}
# ---------- materiaux : tous passent par la brume ----------
BR=D.node_groups.new('brume','ShaderNodeTree');BR.interface.new_socket('s',in_out='INPUT',socket_type='NodeSocketShader');BR.interface.new_socket('s',in_out='OUTPUT',socket_type='NodeSocketShader')
def _brume():
    n=BR.nodes;l=BR.links.new;i=n.new('NodeGroupInput');o=n.new('NodeGroupOutput');cd=n.new('ShaderNodeCameraData');lp=n.new('ShaderNodeLightPath');g=n.new('ShaderNodeNewGeometry')
    def ma(op,a,b=None,cl=False):
        m=n.new('ShaderNodeMath');m.operation=op;m.use_clamp=cl
        for k,q in enumerate((a,b)):
            if q is None:continue
            if isinstance(q,(int,float)):m.inputs[k].default_value=q
            else:l(q,m.inputs[k])
        return m
    d=ma('SUBTRACT',cd.outputs['View Distance'],10);d.name='debut';xz=n.new('ShaderNodeSeparateXYZ');l(g.outputs['Position'],xz.inputs[0]);hz=ma('MULTIPLY',ma('MAXIMUM',xz.outputs[2],0).outputs[0],-.1);hz.name='alt';lo=ma('SUBTRACT',1,ma('MULTIPLY',ma('SUBTRACT',1,ma('EXPONENT',hz.outputs[0]).outputs[0]).outputs[0],0).outputs[0]);lo.inputs[1].links[0].from_node.name='altk';e=ma('MULTIPLY',ma('MULTIPLY',ma('MAXIMUM',d.outputs[0],0).outputs[0],lo.outputs[0]).outputs[0],-.01);e.name='dens';f=ma('SUBTRACT',1,ma('EXPONENT',e.outputs[0]).outputs[0]);f2=ma('MULTIPLY',f.outputs[0],.9);f2.name='max';f3=ma('MULTIPLY',f2.outputs[0],lp.outputs['Is Camera Ray'])
    v=n.new('ShaderNodeVectorMath');v.operation='DOT_PRODUCT';l(g.outputs['Incoming'],v.inputs[0]);v.name='soleil';p=ma('POWER',ma('MAXIMUM',ma('MULTIPLY',v.outputs['Value'],-1).outputs[0],0).outputs[0],6);m=n.new('ShaderNodeMix');m.data_type='RGBA';m.name='coul';l(p.outputs[0],m.inputs[0]);em=n.new('ShaderNodeEmission');l(m.outputs[2],em.inputs[0]);x=n.new('ShaderNodeMixShader');l(f3.outputs[0],x.inputs[0]);l(i.outputs[0],x.inputs[1]);l(em.outputs[0],x.inputs[2]);l(x.outputs[0],o.inputs[0])
_brume();_mc={}
def mat(c,r=.6,t=None,e=1.,b=.25,var=.18,met=0,emit=0,sheen=0,sss=0,coat=0,trans=0,alpha=None,spec=.5,nom=None):
    k=(str(c),r,t,e,b,var,met,emit,sheen,sss,coat,trans,alpha,spec)
    if k in _mc:return _mc[k]
    m=D.materials.new(nom or 'm');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;p=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');c=(*lin(c),1);I=p.inputs;I['Roughness'].default_value=r;I['Metallic'].default_value=met;I['Specular IOR Level'].default_value=spec
    a=n.new('ShaderNodeAttribute');a.attribute_name='v';h=n.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=c;f=a.outputs['Fac']
    if t:
        co=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(e,)*3;l(co.outputs['Object'],mp.inputs[0]);im=n.new('ShaderNodeTexImage');im.image=TEX[t][0]();im.projection='BOX';im.projection_blend=.15;l(mp.outputs[0],im.inputs[0])
        q=n.new('ShaderNodeMapRange');q.inputs['To Min'].default_value=1-var;q.inputs['To Max'].default_value=1+var*.6;l(im.outputs[0],q.inputs[0]);w=n.new('ShaderNodeMath');w.operation='MULTIPLY';l(q.outputs[0],w.inputs[0]);l(f,w.inputs[1]);f=w.outputs[0]
        if b:u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=min(1,b);u.inputs['Distance'].default_value=.02/e*TEX[t][1]*2;l(im.outputs[0],u.inputs['Height']);l(u.outputs[0],I['Normal'])
        if r>.3:q2=n.new('ShaderNodeMapRange');q2.inputs['To Min'].default_value=min(1,r+.12);q2.inputs['To Max'].default_value=r-.1;l(im.outputs[0],q2.inputs[0]);l(q2.outputs[0],I['Roughness'])
    l(f,h.inputs['Value']);l(h.outputs[0],I['Base Color'])
    if sheen:I['Sheen Weight'].default_value=sheen;I['Sheen Roughness'].default_value=.4
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(1,.35,.2);I['Subsurface Scale'].default_value=.06
    if coat:I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12
    if trans:I['Transmission Weight'].default_value=trans
    if emit:l(h.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=emit
    g=n.new('ShaderNodeGroup');g.node_tree=BR;l(p.outputs[0],g.inputs[0]);l(g.outputs[0],out.inputs[0]);m['p']=p.name;_mc[k]=m;return m
LUMS=[];_lm={}
def lum(c,f=5,fixe=False):
    if (c,f,fixe) in _lm:return _lm[(c,f,fixe)]
    m=D.materials.new('lum');m.use_nodes=True;T=m.node_tree;out=next(q for q in T.nodes if q.type=='OUTPUT_MATERIAL');e=T.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*lin(c),1);e.inputs[1].default_value=f;_lm[(c,f,fixe)]=m;fixe or LUMS.append((e,f));g=T.nodes.new('ShaderNodeGroup');g.node_tree=BR;T.links.new(e.outputs[0],g.inputs[0]);T.links.new(g.outputs[0],out.inputs[0]);return m
def decal(img,r=.45,emit=0):
    m=D.materials.new('decal');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;p=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');t=n.new('ShaderNodeTexImage');t.image=D.images.load(img,check_existing=True);t.extension='CLIP';l(t.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=r;p.inputs['Specular IOR Level'].default_value=.3
    g=n.new('ShaderNodeGroup');g.node_tree=BR;l(p.outputs[0],g.inputs[0]);tr=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeMixShader');l(t.outputs[1],x.inputs[0]);l(tr.outputs[0],x.inputs[1]);l(g.outputs[0],x.inputs[2]);l(x.outputs[0],out.inputs[0]);return m
def plan(nom,w,h,m,parent=None,p=(0,0,0),r=(PI/2,0,0)):
    me=D.meshes.new(nom);me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]);u=me.uv_layers.new()
    for i,q in enumerate([(0,0),(1,0),(1,1),(0,1)]):u.data[i].uv=q
    me.materials.append(m);o=D.objects.new(nom,me);COL.objects.link(o);o.parent=parent;o.location=p;o.rotation_euler=r;o.visible_shadow=False;return o
_fo={}
def texte(t,h=.4,prof=.05,police='outfit-800-3d'):
    """texte en relief, centre, dans le plan XZ face a -Y"""
    if police not in _fo:_fo[police]=D.fonts.load(f'{ICI}/../studio/polices/{police}.ttf')
    c=D.curves.new('t','FONT');c.body=t;c.font=_fo[police];c.size=h*1.4;c.extrude=prof/2;c.bevel_depth=min(.012,h*.02);c.bevel_resolution=1;c.align_x='CENTER';c.align_y='CENTER';c.resolution_u=4;o=D.objects.new('t',c);COL.objects.link(o);me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    V=np.array([v.co for v in me.vertices]);F=[list(q.vertices) for q in me.polygons];N=np.array([q.normal for q in me.polygons]);W=[];M=[];G=[]
    for f,n in zip(F,N):
        b=len(W);W+=[V[i] for i in f];M+=[n]*len(f);G.append(list(range(b,b+len(f))))
    D.objects.remove(o,do_unlink=True);q=rot(PI/2);return np.array(W)@q.T,np.array(M)@q.T,G
# ---------- ciel, soleil, camera ----------
W=D.worlds.new('w');S.world=W;W.use_nodes=True
def _ciel():
    n=W.node_tree.nodes;l=W.node_tree.links.new;bg=next(q for q in n if q.type=='BACKGROUND');tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');l(tc.outputs['Generated'],sp.inputs[0]);cr=n.new('ShaderNodeValToRGB');cr.name='deg';l(sp.outputs[2],cr.inputs[0])
    while len(cr.color_ramp.elements)<4:cr.color_ramp.elements.new(.5)
    v=n.new('ShaderNodeVectorMath');v.operation='DOT_PRODUCT';v.name='sol';l(tc.outputs['Generated'],v.inputs[0]);m1=n.new('ShaderNodeMath');m1.operation='MAXIMUM';m1.inputs[1].default_value=0;l(v.outputs['Value'],m1.inputs[0]);o=None
    for nom,e in(('large',5),('serre',60)):
        q=n.new('ShaderNodeMath');q.operation='POWER';q.inputs[1].default_value=e;l(m1.outputs[0],q.inputs[0]);a=n.new('ShaderNodeMix');a.data_type='RGBA';a.blend_type='ADD';a.name=nom;f=n.new('ShaderNodeMath');f.operation='MULTIPLY';f.name=nom+'_f';l(q.outputs[0],f.inputs[0]);l(f.outputs[0],a.inputs[0]);l((o or cr).outputs[2 if o else 0],a.inputs[6]);a.clamp_result=False;a.clamp_factor=False;o=a
    vo=n.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=95;l(tc.outputs['Generated'],vo.inputs[0]);s=n.new('ShaderNodeMapRange');s.inputs[1].default_value=.0;s.inputs[2].default_value=.055;s.inputs[3].default_value=1;s.inputs[4].default_value=0;l(vo.outputs['Distance'],s.inputs[0]);sf=n.new('ShaderNodeMath');sf.operation='MULTIPLY';sf.name='etoiles';sf.inputs[1].default_value=0;l(s.outputs[0],sf.inputs[0]);st=n.new('ShaderNodeMix');st.data_type='RGBA';st.blend_type='ADD';st.clamp_factor=False;l(sf.outputs[0],st.inputs[0]);l(o.outputs[2],st.inputs[6]);st.inputs[7].default_value=(.8,.9,1,1);l(st.outputs[2],bg.inputs[0])
_ciel()
_sl=D.lights.new('sol','SUN');SOL=D.objects.new('sol',_sl);COL.objects.link(SOL);_cl=D.lights.new('ctr','SUN');CTR=D.objects.new('ctr',_cl);COL.objects.link(CTR);_cl.use_shadow=True
def vers(o,d):o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
def lumiere(L):
    """ciel: 4 couleurs horizon->zenith ; sol: (direction,couleur,force,angle) ; halo ; brume:(couleur,debut,densite,max) ; nappe:(part de brume perdue en altitude,hauteur) ; expo"""
    n=W.node_tree.nodes;e=n['deg'].color_ramp.elements
    for k,(p,c) in enumerate(zip((0.,.1,.32,.8),L['ciel'])):e[k].position=p;e[k].color=(*lin(c),1)
    next(q for q in n if q.type=='BACKGROUND').inputs[1].default_value=L.get('amb',1);d,c,f,a=L['sol'];d=Vector(d).normalized();vers(SOL,d);_sl.color=lin(c);_sl.energy=f;_sl.angle=math.radians(a);g=Vector(L.get('astre',d)).normalized();n['sol'].inputs[1].default_value=g;hc,h1,h2=L['halo']
    for k,h in(('large',h1),('serre',h2)):n[k].inputs[7].default_value=(*lin(hc),1);n[k+'_f'].inputs[1].default_value=h
    n['etoiles'].inputs[1].default_value=L.get('etoiles',0);b=BR.nodes;bc,b0,bd,bm=L['brume'];b['debut'].inputs[1].default_value=b0;b['dens'].inputs[1].default_value=-bd/100;b['max'].inputs[1].default_value=bm;nz=L.get('nappe',(0,1));b['altk'].inputs[1].default_value=nz[0];b['alt'].inputs[1].default_value=-1/nz[1];b['coul'].inputs[6].default_value=(*lin(bc),1);b['coul'].inputs[7].default_value=(*lin(L.get('brume_s',hc)),1);b['soleil'].inputs[1].default_value=g
    k=L.get('contre');_cl.energy=k[2] if k else 0
    if k:vers(CTR,k[0]);_cl.color=lin(k[1]);_cl.angle=.3
    for e,f in LUMS:e.inputs[1].default_value=f*L.get('lampes',1)
    S.view_settings.exposure=L.get('expo',0)
_cd=D.cameras.new('c');CAM=D.objects.new('c',_cd);COL.objects.link(CAM);S.camera=CAM;_cd.sensor_fit='VERTICAL';_cd.sensor_height=36;_cd.clip_end=600;_cd.dof.use_dof=True;_cd.clip_start=.03
def cadre(p,cible,fov=45,roll=0,net=None,f=4,t=0,tremble=.12):
    j=lambda s:(math.sin(t*2.1+s)*.5+math.sin(t*4.7+s*2.3)*.3+math.sin(t*8.3+s*4.1)*.2)*math.radians(tremble);p=Vector(p);q=(Vector(cible)-p);CAM.location=p;r=q.to_track_quat('-Z','Y');CAM.rotation_euler=(r@Euler((j(1),j(2),roll+j(3)*.6)).to_quaternion()).to_euler('XYZ',CAM.rotation_euler);_cd.lens=18/math.tan(math.radians(fov)/2);_cd.dof.focus_distance=net if net else q.length;_cd.dof.aperture_fstop=f
def secoue(s,t0,a):
    if s>t0:k=a*math.exp(-(s-t0)*8);CAM.location+=Vector((math.sin(s*71)*k,0,math.cos(s*83)*k))
def lampe(c,f,p,r=.15):l=D.lights.new('l','POINT');l.color=lin(c);l.energy=f;l.shadow_soft_size=r;o=D.objects.new('l',l);COL.objects.link(o);o.location=p;return o
# ---------- enregistrement des cles ----------
def cle(objs,f):
    for o in objs:
        o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f);o.keyframe_insert('scale',frame=f)
def voir(o,v):
    for q in [o,*o.children_recursive]:q.hide_render=not v
def cache(o,h,f):
    for q in [o,*o.children_recursive]:q.hide_render=h;q.keyframe_insert('hide_render',frame=f)
def lineaire():
    for a in D.actions:
        try:cs=[c for l in a.layers for s in l.strips for b in s.channelbags for c in b.fcurves]
        except Exception:cs=a.fcurves
        for c in cs:
            k='CONSTANT' if c.data_path=='hide_render' else 'LINEAR'
            for q in c.keyframe_points:q.interpolation=k
def moteur(w=1080,h=1920,sp=14,flou=True):
    r=S.render;r.engine='CYCLES';c=S.cycles;c.samples=sp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_quality='BALANCED';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=8;c.caustics_reflective=c.caustics_refractive=False;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.sample_clamp_indirect=4;c.use_light_tree=False
    for m in D.materials:m.cycles.emission_sampling='NONE';r.use_persistent_data=True;r.resolution_x,r.resolution_y=w,h;r.fps=24;r.use_motion_blur=flou;r.motion_blur_shutter=.5
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';r.image_settings.file_format='PNG';r.image_settings.color_depth='8';r.image_settings.compression=30
