"""Exterieurs : mer animee, lune, nuages, port en pente, jetee, barque, et l'umibozu (grand et petit).
Repere : la mer est a z=0 ; la jetee va de y=0 a y=24 ; la rue descend de y=-60 (z=15) a y=0."""
from musee import *
from musee import _skia
# ---------- MER ----------
class Mer:
    """anneaux concentriques autour du point utile : fins devant la camera, larges a l'horizon"""
    A=256
    def __init__(s):
        r=[0.,.25]
        while r[-1]<520:r.append(r[-1]*(1+2*PI/s.A*(1.0 if r[-1]<60 else 1.7))+.02)
        r=np.array(r);a=np.arange(s.A)*2*PI/s.A;s.X=np.outer(r,np.cos(a)).ravel();s.Y=np.outer(r,np.sin(a)).ravel();s.R=np.repeat(r,s.A);n=len(r)
        i,j=np.meshgrid(np.arange(n-1),np.arange(s.A),indexing='ij');i,j=i.ravel(),j.ravel();k=(j+1)%s.A;F=np.stack([i*s.A+j,(i+1)*s.A+j,(i+1)*s.A+k,i*s.A+k],1)
        me=s.me=D.meshes.new('mer');me.vertices.add(len(s.X));me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.update(calc_edges=True)
        s.at=me.attributes.new('ec','FLOAT','POINT');s.o=D.objects.new('mer',me);COL.objects.link(s.o);me.materials.append(s._mat())
    def _mat(s):
        m=D.materials.new('mer');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;p=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL')
        a=n.new('ShaderNodeAttribute');a.attribute_name='ec';g=n.new('ShaderNodeNewGeometry');z=n.new('ShaderNodeTexNoise');z.noise_dimensions='4D';z.inputs['Scale'].default_value=1.6;z.inputs['Detail'].default_value=4;l(g.outputs['Position'],z.inputs['Vector']);s.w=z.inputs['W']
        e=n.new('ShaderNodeMath');e.operation='MULTIPLY';l(a.outputs['Fac'],e.inputs[0]);mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=.42;mr.inputs[2].default_value=.62;l(z.outputs[0],mr.inputs[0]);ad=n.new('ShaderNodeMath');ad.operation='ADD';ad.inputs[1].default_value=.25;l(mr.outputs[0],ad.inputs[0]);l(ad.outputs[0],e.inputs[1]);e.use_clamp=True
        x=n.new('ShaderNodeMix');x.data_type='RGBA';s.fond=x.inputs[6];x.inputs[6].default_value=(*lin('#0a3a44'),1);x.inputs[7].default_value=(*lin('#d8eef0'),1);l(e.outputs[0],x.inputs[0]);l(x.outputs[2],p.inputs['Base Color'])
        r=n.new('ShaderNodeMix');r.inputs[2].default_value=.09;r.inputs[3].default_value=.75;l(e.outputs[0],r.inputs[0]);l(r.outputs[0],p.inputs['Roughness'])
        c=n.new('ShaderNodeCameraData');d=n.new('ShaderNodeMapRange');d.inputs[1].default_value=4;d.inputs[2].default_value=110;d.inputs[3].default_value=.34;d.inputs[4].default_value=.04;l(c.outputs['View Distance'],d.inputs[0]);b=n.new('ShaderNodeBump');b.inputs['Distance'].default_value=.25;l(d.outputs[0],b.inputs['Strength']);l(z.outputs[0],b.inputs['Height']);l(b.outputs[0],p.inputs['Normal'])
        q=n.new('ShaderNodeGroup');q.node_tree=BR;l(p.outputs[0],q.inputs[0]);l(q.outputs[0],out.inputs[0]);return m
    VA=[(.36,.10,.30,.10,1.1),(-.22,.30,.42,.075,1.5),(.62,-.35,.75,.045,1.9),(-.8,.66,1.1,.028,2.4),(1.5,.9,1.9,.013,3.1),(-1.1,1.9,2.4,.010,3.6)]
    def h(s,x,y,t,k=1.,G=None):
        """hauteur de l'eau ; G=(x,y,rayon,force) : remous autour du geant"""
        z=0
        for i,(a,b,_,c,w) in enumerate(s.VA):p=a*x+b*y+w*t+i*1.7;z=z+c*(np.sin(p)+.22*np.sin(2*p+.6))
        z=z*k*1.7
        if G:d=np.hypot(x-G[0],y-G[1])-G[2];z=z+G[3]*np.exp(-np.abs(d)/(G[2]*.9))*np.cos(d*(3.4/G[2])-t*2.6)*(d>-G[2]*.6)
        return z
    def met(s,c,t,k=1.,G=None,ec=0,cercles=()):
        x,y=s.X+c[0],s.Y+c[1];z=s.h(x,y,t,k,G);z=z*np.clip((420-s.R)/250,0,1)
        e=np.clip((z/(.42*k+.01)-.62)*1.4,0,1)*ec*.6
        if G:d=np.hypot(x-G[0],y-G[1])-G[2];e=e+np.exp(-(d/(G[2]*.16))**2)*1.1+np.exp(-((d-G[2]*.45)/(G[2]*.12))**2)*.5
        for cx,cy,r,f in cercles:d=np.hypot(x-cx,y-cy);e=e+f*np.exp(-((d-r)/(.10+.05*r))**2);z=z+f*.05*np.exp(-((d-r)/(.15+.05*r))**2)
        s.me.vertices.foreach_set('co',np.stack([x,y,z],1).astype(np.float32).ravel());s.at.data.foreach_set('value',np.clip(e,0,1).astype(np.float32));s.me.update();s.w.default_value=t*.55
# ---------- GOUTTES ----------
def eau_claire(a=.55):
    m=D.materials.new('eau');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;p=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');p.inputs['Base Color'].default_value=(*lin('#e4f1f3'),1);p.inputs['Roughness'].default_value=.06;p.inputs['Coat Weight'].default_value=1;p.inputs['Emission Color'].default_value=(*lin('#cfe6ea'),1);p.inputs['Emission Strength'].default_value=.08
    lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.45;f=n.new('ShaderNodeMapRange');f.inputs[3].default_value=1-a;f.inputs[4].default_value=1;l(lw.outputs['Facing'],f.inputs[0]);tr=n.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.86,.97,1,1);x=n.new('ShaderNodeMixShader');g=n.new('ShaderNodeGroup');g.node_tree=BR;l(p.outputs[0],g.inputs[0]);l(f.outputs[0],x.inputs[0]);l(tr.outputs[0],x.inputs[1]);l(g.outputs[0],x.inputs[2]);l(x.outputs[0],out.inputs[0]);return m
class Filet:
    """coulee d'eau continue : tube balistique ride de haut en bas"""
    A,B=26,46
    def __init__(s):
        i,j=np.meshgrid(np.arange(s.B-1),np.arange(s.A),indexing='ij');i,j=i.ravel(),j.ravel();k=(j+1)%s.A;F=np.stack([i*s.A+j,i*s.A+k,(i+1)*s.A+k,(i+1)*s.A+j],1);me=s.me=D.meshes.new('filet');me.vertices.add(s.A*s.B);me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.update(calc_edges=True);s.o=D.objects.new('filet',me);COL.objects.link(s.o);me.materials.append(eau_claire(.62))
    def met(s,t,p=None,v=(0,0,0),r=.3,T=1.,k=1.):
        """p depart, v vitesse, r rayon, T duree de chute, k part deja tombee"""
        if p is None:V=np.zeros((s.A*s.B,3));V[:,2]=-900
        else:
            q=np.linspace(0,1,s.B)*T*k;C=np.array(p,float)+np.outer(q,v);C[:,2]-=4.9*q*q;a=np.arange(s.A)*2*PI/s.A;aa=np.tile(a,s.B);qq=np.repeat(q,s.A);rr=r*(1-.28*qq/T)*(1+.16*np.sin(3*aa+7*qq-t*2)+.13*np.sin(5*aa-11*(qq-t)*1.6)+.12*np.sin(2*aa+23*(qq-t)))*np.clip((k*T-qq)/(.06*T)+.05,0,1);V=np.repeat(C,s.A,0);V[:,0]+=rr*np.cos(aa);V[:,1]+=rr*.7*np.sin(aa)
        s.me.vertices.foreach_set('co',V.astype(np.float32).ravel());s.me.update()
class Gouttes:
    """jets d'eau sans etat : chaque goutte se recalcule a partir du temps"""
    N=2600
    def __init__(s):
        v=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),*[(a*.62,b*.62,c*.62) for a in(-1,1) for b in(-1,1) for c in(-1,1)]],float);from scipy.spatial import ConvexHull
        f=ConvexHull(v).simplices;c=v[f].mean(1);n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);f[np.sum(n*c,1)<0]=f[np.sum(n*c,1)<0][:,::-1];s.v=v;k=len(v);F=(f[None]+np.arange(s.N)[:,None,None]*k).reshape(-1,3)
        me=s.me=D.meshes.new('gouttes');me.vertices.add(s.N*k);me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.update(calc_edges=True);me.attributes.new('v','FLOAT','POINT').data.foreach_set('value',np.ones(s.N*k,np.float32));s.o=D.objects.new('gouttes',me);COL.objects.link(s.o);me.materials.append(eau_claire());s.g=np.random.default_rng(11).random((s.N,7))
    def met(s,t,jets):
        """jet=dict(o=[points],n,v=(vitesse),e=ecart,vie,r=taille,g=gravite,depuis=t0)"""
        P=np.zeros((s.N,3));P[:,2]=-900;Vv=np.tile([0,0,1.],(s.N,1));R=np.full(s.N,.001);i=0
        for j in jets:
            n=min(j['n'],s.N-i);q=s.g[i:i+n];vie=j.get('vie',.8);T=t-j.get('depuis',-99);c=T/vie+q[:,0];age=(c%1)*vie;ok=T>age
            if j.get('coup'):age=np.full(n,max(T,0.))*(.8+.4*q[:,0]);ok=np.full(n,0<T<vie)
            o=np.array(j['o'],float);k=(np.floor(c*7.3+q[:,1]*len(o)).astype(int))%len(o);v=np.array(j.get('v',(0,0,0)),float)+(q[:,2:5]-.5)*2*np.array(j.get('e',(.2,.2,.2)));g=j.get('g',9.8);p=o[k]+v*age[:,None];p[:,2]-=.5*g*age**2;w=v.copy();w[:,2]-=g*age
            P[i:i+n][ok]=p[ok];Vv[i:i+n]=w;R[i:i+n]=j.get('r',.03)*(.25+1.6*q[:,5]**2.5)*np.clip((vie-age)/(vie*.25),0,1);i+=n
        L=np.linalg.norm(Vv,axis=1);d=Vv/(L[:,None]+1e-6);a=np.cross(d,[1,.02,0]);a/=np.linalg.norm(a,axis=1)[:,None]+1e-6;b=np.cross(d,a);e=1+np.minimum(5.,L*.035/np.maximum(R,.004)*.30);v=s.v
        C=P[:,None]+(v[None,:,0:1]*a[:,None]+v[None,:,1:2]*b[:,None]+v[None,:,2:3]*d[:,None]*e[:,None,None])*R[:,None,None];s.me.vertices.foreach_set('co',C.astype(np.float32).ravel());s.me.update()
# ---------- UMIBOZU ----------
def _surf(az,el,k=1.):return np.stack([np.sin(az)*np.cos(el)*k,-np.cos(az)*np.cos(el)*.95*k,1.15*np.sin(el)*k],-1)
class Umi:
    """tete de moine, noire et mouillee ; yeux ronds ; gueule tracee sur la peau. Unite : rayon de la tete"""
    NU=56
    def __init__(s,nom,petit=False):
        s.r=vide(nom);s.petit=petit;Pe=mat('#0c1519',.13,'grain',1.1,.35,.25,coat=1,spec=.8);s.Pe=Pe;R=random.Random(4)
        if petit:
            P=[sph(1,28,(1,.95,1.15)),D3(sph(1,20,(.78,.68,.85)),(0,.02,-1.35))]
            for q in(-1,1):P+=[tube(courbe((q*.6,-.05,-1.05),(q*.95,-.25,-1.25),(q*.78,-.75,-1.35),n=6),[.2]*13,10),D3(sph(.20,12),(q*.74,-.80,-1.35)),tube([(q*.36,0,-1.8),(q*.38,-.02,-2.2)],.24,10),D3(sph(.3,12,(1.05,1.3,.4)),(q*.40,-.16,-2.32))]+[tube([(q*.40,-.2,-2.33),(q*.40+x,-.68,-2.36)],.09,8) for x in(-.24,0,.24)]
            g=sculpte(P,.05,5,.006,2)
        else:
            P=[sph(1,28,(1,.95,1.15)),D3(sph(1,26,(1.45,1.05,.95)),(0,.25,-1.55)),D3(sph(1,26,(2.35,1.25,1.0)),(0,.45,-2.35))]
            for i in range(9):a=-1.2+i*.3;P.append(D3(sph(R.uniform(.10,.2),12),(math.sin(a)*1.9,.2-math.cos(a)*.7,-1.9+R.uniform(-.2,.3))))
            g=sculpte(P,.055,7,.018,2.2)
        b=Bati();b.met(g,Pe,v=0);b.fin(nom+'_p',s.r);s.oe=[];ce=.30 if petit else .245;s.ce=ce
        Bl=D.materials.new('oeil');Bl.use_nodes=True;pp=next(q for q in Bl.node_tree.nodes if q.type=='BSDF_PRINCIPLED');pp.inputs['Base Color'].default_value=(*lin('#f4efcf'),1);pp.inputs['Roughness'].default_value=.12;pp.inputs['Coat Weight'].default_value=1;pp.inputs['Emission Color'].default_value=(*lin('#f7edbe'),1);s.em=pp.inputs['Emission Strength'];s.em.default_value=.5;nt=Bl.node_tree;at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='v';cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(*lin('#5d1f1c'),1);cr.color_ramp.elements[0].position=.12;cr.color_ramp.elements[1].color=(*lin('#f4efcf'),1);cr.color_ramp.elements[1].position=.62;nt.links.new(at.outputs['Fac'],cr.inputs[0]);nt.links.new(cr.outputs[0],pp.inputs['Base Color']);nt.links.new(cr.outputs[0],pp.inputs['Emission Color']);No=mat('#050608',.08,coat=1);Ce=mat('#2b1a2e',.35,'grain',1.5,.4,.2,coat=.5)
        for q in(-1,1):
            az,el=q*.44,.16;p=_surf(np.array(az),np.array(el),.90 if not petit else .86);o=vide('oe%d'%q,s.r,tuple(p));o.rotation_euler=(-el*.6,0,az);b=Bati();gg=sph(ce,48,(1,.62,1.06));dd=np.hypot(gg[0][:,0],gg[0][:,2])/ce;b.met(gg,Bl,v=0,c=np.clip((1.02-dd)*1.9+.12*bruit(gg[0]/ce,2.6,3),0,1));b.fin(nom+'_o',o);b=Bati();b.met(tube([(math.cos(a)*ce*1.05,-.10*ce,math.sin(a)*ce*1.12) for a in np.linspace(0,2*PI,33)],ce*.17,10,False),Ce if not petit else Pe,v=0);b.fin(nom+'_c',o)
            pu=vide('pu%d'%q,o);b=Bati();b.met(sph(1,20,(1,.30,1)),No,v=0);b.met(sph(.24,10,(1,.5,1)),lum('#ffffff',3,True),(-.38,-.24,.42),v=0);b.fin(nom+'_pu',pu)
            pa=[]
            for sg in(1,-1):
                h=vide('pa',o);V,N,F=sph(ce*1.10,32,(1,.80,1.0));k=[i for i,f in enumerate(F) if V[f][:,2].min()>-.02];b=Bati();b.met((V*[1,1,sg],N*[1,1,sg],F[k] if sg>0 else F[k][:,::-1]),Pe,v=0);b.fin(nom+'_pa',h);pa.append(h)
            s.oe.append((o,pu,pa))
        # gueule : fond sombre + deux rangees d'aiguilles
        n=s.NU;me=s.gm=D.meshes.new('gueule');s.nd=30;K=s.K=7;F=[(i*K+j,(i+1)*K+j,(i+1)*K+j+1,i*K+j+1) for i in range(n-1) for j in range(K-1)];b0=K*n;Fm=[0]*len(F)
        for k in range(s.nd*2):c=b0+k*4;F+=[(c,c+1,c+3),(c+1,c+2,c+3),(c+2,c,c+3)];Fm+=[1]*3
        me.from_pydata([(0,0,0)]*(b0+s.nd*8),[],F);me.attributes.new('v','FLOAT','POINT').data.foreach_set('value',np.r_[np.tile(np.array([1,.55,.16,.06,.16,.55,1]),n),np.ones(s.nd*8)].astype(np.float32));me.materials.append(mat('#6a0a0c',.35,emit=.30,coat=.6));me.materials.append(mat('#efe6cc',.25,coat=.8,emit=.22));me.polygons.foreach_set('material_index',np.array(Fm,np.int32));s.go=D.objects.new('gueule',me);COL.objects.link(s.go);s.go.parent=s.r;s.de=np.random.default_rng(2).random((s.nd*2,3))
    def visage(s,ouv=1.,rx=0,ry=0,pup=1.,go=0.,sou=.5,larg=1.,lueur=.5,bas=0.,inc=0.):
        """ouv : paupieres 0..1.2 ; go : ouverture de la gueule ; sou : courbure ; bas : paupiere du dessous ; inc : air inquiet"""
        ce=s.ce;s.em.default_value=lueur
        for k,(o,pu,pa) in enumerate(s.oe):
            q=(-1,1)[k];r=ce*(.27 if not s.petit else .46)*pup;x,z=rx*ce*.52,ry*ce*.5;y=-ce*.62*math.sqrt(max(.05,1-(x/ce)**2-(z/ce)**2))*.97;pu.location=(x,y,z);pu.scale=(r,r,r);pu.rotation_euler=(z/ce*.8,0,x/ce*.9)
            pa[0].rotation_euler=(mix(.04,-1.5,min(1.,ouv)),q*inc*.35,0);pa[1].rotation_euler=(mix(-.04,1.5,min(1.,ouv))*(1-bas),0,0)
        n=s.NU;u=np.linspace(-1,1,n);az=.86*larg*u;m=(-.36 if not s.petit else -.30)+sou*.34*u**2-.03;h=go*.36*(1-u**2)**.55+.004;a,b=m+h*.75,m-h*1.15;K=s.K;V=np.empty((K*n+s.nd*8,3))
        for j in range(K):V[j:K*n:K]=_surf(az,a+(b-a)*j/(K-1),1.02)
        for k in range(s.nd*2):
            hb=k%2;i=k//2;c=-1+2*(i+.5+.25*(s.de[k,0]-.5))/s.nd;w=.72/s.nd*larg;L=(np.interp(c,u,h)*2)*(.24+.46*s.de[k,1]);e=np.interp(c,u,b if hb else a);sg=1 if hb else -1;t=K*n+k*4
            V[t]=_surf(np.array((c-w*1.25)*.86*larg),np.array(e-sg*.012),1.025);V[t+1]=_surf(np.array((c+w*1.25)*.86*larg),np.array(e-sg*.012),1.025);V[t+2]=_surf(np.array(c*.86*larg),np.array(e),1.075);V[t+3]=_surf(np.array((c+.02*(s.de[k,2]-.5))*.86*larg),np.array(e+sg*L*.92),1.05)
        s.gm.vertices.foreach_set('co',V.astype(np.float32).ravel());s.gm.update()
def main_umi(nom,e=0.):
    """trois doigts palmes dont les bouts se rejoignent a l'origine ; l'avant-bras repart en arriere et plonge"""
    Pe=mat('#0c1519',.13,'grain',1.1,.35,.25,coat=1,spec=.8);P=[D3(sph(1,20,(.62,.55,.72)),(0,.85,1.35))];T=[]
    for x,y,z in((-.52,-.42,.30),(0,-.62,.42),(.50,-.40,.30)):
        c=courbe((x*.9,.65,1.55),(x*1.25,y*.4,1.45),(x*(1.0+.7*e),y*(1.25+.6*e),.85),(x*(.22+1.7*e),y*(.35+1.5*e),.06),n=8);P.append(tube(c,np.interp(np.linspace(0,1,len(c)),[0,.35,.45,.7,.85,1],[.24,.17,.21,.14,.15,.07]),12));T.append(c)
    c=courbe((.1,1.1,1.0),(.25,.75+.3*e,.55),(.05,.28+.75*e,.02),n=8);P.append(tube(c,np.interp(np.linspace(0,1,len(c)),[0,.5,1],[.26,.17,.08]),12))
    for a,b in((T[0],T[1]),(T[1],T[2])):
        for i in range(2,13):P.append(tube([a[i],(a[i]+b[i])/2+[0,.05,-.02],b[i]],.055,6))
    c=courbe((0,1.0,1.45),(0,2.2,1.9),(0,3.8,1.2),(0,5.0,-2.2),(0,5.4,-10.),n=8);P.append(tube(c,np.interp(np.linspace(0,1,len(c)),[0,.3,1],[.44,.42,.62]),16));b=Bati();b.met(sculpte(P,.05,5,.012,3),Pe,v=0);r=vide(nom);b.fin(nom+'_m',r);return r
# ---------- ACCESSOIRES ----------
def seau(nom):
    r=vide(nom);Zn=mat('#9fb0b8',.32,'grain',1.6,.25,.25,met=.9);Ro=mat('#8a4a2a',.8,'grain',2,.5,.4);b=Bati()
    b.met(lathe([(.085,.012),(.155,.0),(.165,.012),(.21,.30),(.222,.305),(.222,.322),(.205,.322),(.150,.03),(.085,.022),(.085,.012)],40),Zn,v=0)
    for z,q in((.09,.180),(.21,.200)):b.met(tube([(q*math.cos(a),q*math.sin(a),z) for a in np.linspace(0,2*PI,41)],.008,6,False),Zn,v=0,c=.8)
    b.met(tube([(.087*math.cos(a),.087*math.sin(a),.012) for a in np.linspace(0,2*PI,31)],.009,6,False),Ro,v=0)
    for q in(-1,1):b.met(sph(.026,10),Zn,(q*.222,0,.285),v=0,c=.7)
    b.fin(nom+'_m',r);an=vide(nom+'an',r,(0,0,.285));b=Bati();b.met(tube([(.222*math.cos(a),0,.25*math.sin(a)) for a in np.linspace(0,PI,21)],.009,8),Zn,v=0);b.met(tube([(.06*math.cos(a)*1.0,0,.25) for a in(PI,PI*.5,0)],.018,8),mat('#b0573a',.6,'bois',2,.3),v=0);b.fin(nom+'an_m',an);return r,an
def serpilliere(nom):
    r=vide(nom);b=Bati();b.met(tube([(0,0,.1),(0,0,1.75)],.022,10),mat('#c98a4a',.6,'bois',2,.3,.25),v=0);b.met(cyl(.05,.035,.12,14),mat('#c2303a',.4,coat=.4),(0,0,.12),v=0);q=random.Random(8);Fi=mat('#e9e2d0',.95,'maille',1.2,.4,.2,sheen=.5)
    for i in range(46):a=q.uniform(0,2*PI);l=q.uniform(.10,.24);b.met(tube(courbe((.03*math.cos(a),.03*math.sin(a),.14),(l*.6*math.cos(a),l*.6*math.sin(a),.10),(l*math.cos(a+q.uniform(-.3,.3)),l*math.sin(a),-.0),n=4),.014,5),Fi,v=.12)
    b.fin(nom+'_m',r);return r
def tonneau(nom):
    r=vide(nom);b=Bati();Bz=mat('#7a4a28',.55,'bois',1.4,.45,.35,coat=.15);Fe=mat('#3a4046',.4,'grain',1,.2,met=.8)
    for i in range(16):
        a=i*PI/8;V,N,F=boite(.40,.09,1.9,.03,2,6);k=1.0-.20*(V[:,2]/.95)**2;V=np.c_[V[:,0]*k,(V[:,1]-.98)*k,V[:,2]];b.met((V,N,F),Bz,(0,0,0),(0,0,a),v=.18)
    for z,q in((-.75,.92),(-.35,1.03),(.35,1.03),(.75,.92)):b.met(tube([(q*math.cos(a),q*math.sin(a),z) for a in np.linspace(0,2*PI,49)],.045,8,False),Fe,v=0)
    b.met(cyl(.80,.80,.06,36),Bz,(0,0,-.86),v=0,c=.7);b.fin(nom+'_m',r);return r
def barque(nom):
    r=vide(nom);b=Bati();Bz=mat('#a3683a',.55,'bois',1.0,.4,.35,coat=.25);Bl=mat('#e8e0cc',.55,'bois',1.0,.35,.2,coat=.3);Ro=mat('#b0333a',.5,'bois',1.0,.3,.2,coat=.4);ns,nc=41,15;S_=np.linspace(-1,1,ns);A_=np.linspace(-1,1,nc)
    def coque(e):
        V=[]
        for q in S_:
            w=.78*(1-abs(q)**2.8)**.75+.03;z0=.18+.34*abs(q)**2.6;hb=.62+.26*abs(q)**2.2
            for a in A_:p=abs(a)**.62;V.append(((w-e)*np.sign(a)*min(1,1.12*p),q*(1.95-e),z0*(1)-.24+(hb-z0+.24)*abs(a)**2.4+e*(1-abs(a))))
        return np.array(V)
    F=np.array([(i*nc+j,(i+1)*nc+j,(i+1)*nc+j+1,i*nc+j+1) for i in range(ns-1) for j in range(nc-1)]);V=coque(0);W_=coque(.05);b.met((V,lisse(V,F),F),Bl,v=0);b.met((W_,lisse(W_,F[:,::-1]),F[:,::-1]),Bz,v=0,c=.9)
    for k,m in((0,Ro),(nc-1,Ro)):b.met(tube(V.reshape(ns,nc,3)[:,k]+[0,0,.01],.045,8),m,v=0)
    for k in(2,3,11,12):b.met(tube(V.reshape(ns,nc,3)[1:-1,k],.012,5),Bz,v=0,c=.7)
    for y in(-.95,.15,1.05):b.box(1.36 if y==.15 else 1.15,.30,.05,Bz,(0,y,.36))
    for q in(-1,1):
        T_=texte('INSUBMERSIBLE',.15,.012,'fira-sans-700');V0=T_[0].copy();X_=V0[:,0]*q;Z_=V0[:,2]+.46;w_=.78*(1-np.abs(X_/1.95)**2.8)**.75+.03;zb=.18+.34*np.abs(X_/1.95)**2.6-.24;hb=.62+.26*np.abs(X_/1.95)**2.2;aa=np.clip((Z_-zb)/(hb-zb),0,1)**(1/2.4);b.met((np.c_[q*(w_*np.minimum(1,1.12*aa**.62)+.012-V0[:,1]*.3),X_,Z_],np.tile([float(q),0,0],(len(V0),1)),T_[2]),mat('#22304a',.6),v=0)
    b.met(tube(courbe((0,1.72,.7),(0,1.80,1.5),(0,1.62,1.95),(0,1.28,1.96),n=8),.025,8),Bz,v=0);b.fin(nom+'_m',r)
    la=vide(nom+'la',r,(0,1.28,1.90));b=Bati();Or_=Or();b.met(tube([(0,0,0),(0,0,-.10)],.008,6),Or_,v=0);b.met(cyl(.10,.03,.08,18),Or_,(0,0,-.18),v=0);b.met(cyl(.10,.10,.03,18),Or_,(0,0,-.44),v=0);[b.met(tube([(.085*math.cos(a),.085*math.sin(a),-.18),(.085*math.cos(a),.085*math.sin(a),-.42)],.007,5),Or_,v=0) for a in np.arange(6)*PI/3];b.met(sph(.036,14,(1,1,1.7)),lum('#ffc05a',12,True),(0,0,-.33),v=0);o=b.fin(nom+'la_m',la);o.visible_shadow=False;return r,la
def rame(nom):
    r=vide(nom);b=Bati();b.met(tube([(0,0,-.75),(0,0,1.75)],.026,10),mat('#c98a4a',.6,'bois',2,.3,.25),v=0);b.met(boite(.17,.03,.55,.014,2),mat('#b0333a',.5,'bois',1.0,.3,.2,coat=.4),(0,0,1.9),v=0);b.fin(nom+'_m',r);return r
def traces_rue():
    b=Bati();m=mat('#0f2a33',.04,coat=1,spec=.9);y=-58.;k=.24;L=[];i=0
    while y<-3:
        q=1 if i%2 else -1;x=q*min(1.0,.34*k**.6);trace(b,(x,y,RUE(y)+.022),k,PI+q*.10,m,i,math.atan(.235));L.append((x,y,k));y+=1.02*k+.42;k*=1.155;i+=1
    return b.fin('traces_rue'),L
def _oeil_eau(cv,l,h):
    cv.clear(skia.ColorTRANSPARENT)
    for r,c,a,f in((215,'#7fd0c8',.35,38),(165,'#eef6d2',.95,16),(42,'#041018',1.,7)):p=P_(c,a);p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,f));cv.drawCircle(256,256,r,p)
def trace(b,p,k,rz,m,q=1,rx=0):
    """empreinte mouillee a trois doigts"""
    with b.pousse(p,(rx,0,rz),k):
        b.met(sph(.5,22,(.62,.80,.028)),m,(0,.22,0),v=0);[b.met(sph(.5,16,(.24,.62,.030)),m,(x*.36,-.42+.10*abs(x),0),(0,0,x*.38),v=0) for x in(-1,0,1)]
        for i in range(5):b.met(sph(.05+.03*(i%3),10,(1,1,.15)),m,(math.sin(i*2.4+q)*.75,math.cos(i*2.9)*.8,0),v=0)
# ---------- CIEL ----------
def disque(nom,r,p,peins,force):
    m=D.materials.new(nom);m.use_nodes=True;T=m.node_tree;n=T.nodes;out=next(q for q in n if q.type=='OUTPUT_MATERIAL');t=n.new('ShaderNodeTexImage');t.image=D.images.load(_skia(nom,512,512,peins),check_existing=True);e=n.new('ShaderNodeEmission');e.inputs[1].default_value=force;tr=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeMixShader');T.links.new(t.outputs[0],e.inputs[0]);T.links.new(t.outputs[1],x.inputs[0]);T.links.new(tr.outputs[0],x.inputs[1]);T.links.new(e.outputs[0],x.inputs[2]);T.links.new(x.outputs[0],out.inputs[0])
    o=plan(nom,2*r,2*r,m,None,p);o.rotation_euler=(Vector(p)).to_track_quat('-Z','Y').to_euler();o.rotation_euler=(PI/2,0,-math.atan2(p[0],p[1]));o.visible_diffuse=False;return o
def _lune(cv,l,h):
    cv.clear(skia.ColorTRANSPARENT);cv.drawCircle(256,256,250,P_('#fdf6e0'));cv.save();q=skia.Path();q.addCircle(256,256,250);cv.clipPath(q,True);R=random.Random(3)
    for i in range(26):x,y,r=R.uniform(40,470),R.uniform(40,470),R.uniform(14,78);p=P_('#c9bfae',.30);p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7));cv.drawOval(skia.Rect.MakeXYWH(x-r,y-r*.8,2*r,1.6*r),p)
    p=P_('#8f93a0',.35);p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,60));cv.drawCircle(420,430,190,p);cv.restore()
def _soleil(cv,l,h):
    cv.clear(skia.ColorTRANSPARENT);cv.drawCircle(256,256,240,P_('#ff9a2e'))
def nuage_geo(g):
    R=np.random.default_rng(g);P=[]
    for i in range(34):
        x=R.uniform(-1.6,1.6);e=1-(abs(x)/1.75)**1.6;r=R.uniform(.22,.52)*(.45+.65*e);P.append(D3(sph(r,16),(x,R.uniform(-.45,.45),R.uniform(0,.85)*e*(1.2 if g%2 else .8))))
    P.append(D3(sph(1,20,(1.7,.6,.22)),(0,0,-.02)));V,N,F=sculpte(P,.034,2);d=.075*(1-np.abs(bruit(V,3.1,3,g))*2.6);V=V+N*d[:,None];return V,lisse(V,F),F
def nuage_mat():
    m=D.materials.new('nuage');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;out=next(q for q in n if q.type=='OUTPUT_MATERIAL');d=n.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.86,.88,.92,1);t=n.new('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(.85,.87,.95,1);x=n.new('ShaderNodeMixShader');x.inputs[0].default_value=.22;l(d.outputs[0],x.inputs[1]);l(t.outputs[0],x.inputs[2]);g=n.new('ShaderNodeGroup');g.node_tree=BR;l(x.outputs[0],g.inputs[0]);y=n.new('ShaderNodeMixShader');y.inputs[0].default_value=.38;l(x.outputs[0],y.inputs[1]);l(g.outputs[0],y.inputs[2]);l(y.outputs[0],out.inputs[0]);return m
# ---------- PORT ----------
RUE=lambda y:1.4+max(0,-y)*.235                                # hauteur de la rue
def maison(b,p,rz,k,g,h=1.):
    R=random.Random(g);Mu=mat(['#c9b79c','#b9a7a0','#a9b3ad','#d2bb93','#b58f7c','#9fa9b8'][g%6],.85,'enduit',.35,.45,.35);To=mat(['#5b3a34','#42505e','#6a4a34'][g%3],.8,'bois',.5,.6,.45);Bo=mat(['#3f5f6a','#7a3a34','#4a6a50','#6b4a2c'][g%4],.6,'bois',1.2,.4,.3);Cl=mat('#e2d6c0',.75,'enduit',.6,.3,.2);Lu=lum('#ffb04e',5);Ete=mat('#26343d',.15,coat=.6)
    with b.pousse(p,(0,0,rz),k):
        w,d,H=R.uniform(4.6,6.),5.,R.uniform(5.2,7.4)*h;b.box(w,d,H+6,Mu,(0,0,H/2-3),b=.08,v=.05);b.box(w+.12,d+.12,.22,Cl,(0,0,2.9),b=.04);r=R.uniform(1.7,2.5)
        for q in(-1,1):a=math.atan2(r,w/2+.35);L=math.hypot(r,w/2+.35)+.12;[b.box(L/6+.09,d+.9,.12,To,(q*(w/2+.35-(i+.5)*(w/2+.35)/6),0,H+(i+.5)*r/6+.05),(0,q*a,0),b=.03,v=.16) for i in range(6)]
        b.met(([(np.array(v)) for v in ((-w/2,-d/2,H),(w/2,-d/2,H),(0,-d/2,H+r),(-w/2,d/2,H),(w/2,d/2,H),(0,d/2,H+r))],[(0,-1,0)]*3+[(0,1,0)]*3,[(0,1,2),(4,3,5)]),Mu,v=0);b.box(.7,.7,1.7,Mu,(w*.26,.6,H+r*.75),b=.05);b.box(.86,.86,.16,Cl,(w*.26,.6,H+r*.75+.85))
        b.box(1.25,.18,2.4,Cl,(-w*.22,-d/2-.03,1.2));b.box(1.0,.22,2.2,Bo,(-w*.22,-d/2-.04,1.1));b.met(sph(.05,8),Or(),(-w*.22+.36,-d/2-.18,1.1))
        for z in np.arange(1.75,H-.6,2.35):
            for x in((w*.25,) if z<2.5 else(-w*.25,w*.25)):
                on=R.random()<.62;b.box(1.15,.16,1.45,Cl,(x,-d/2-.03,z));b.box(.92,.18,1.22,Lu if on else Ete,(x,-d/2-.035,z),b=.01);b.box(.06,.22,1.22,Cl,(x,-d/2-.04,z),b=.01);b.box(.92,.22,.06,Cl,(x,-d/2-.04,z),b=.01);b.box(1.3,.34,.09,Cl,(x,-d/2-.10,z-.76))
                for q in(-1,1):b.box(.52,.07,1.32,Bo,(x+q*.86,-d/2-.05,z),(0,0,q*.12))
                if R.random()<.5:b.box(1.1,.24,.2,To,(x,-d/2-.2,z-.62));[b.met(sph(.11,8),mat(['#c8485a','#e0a040','#7a9a5a'][i%3],.8),(x-.42+i*.17,-d/2-.22,z-.46)) for i in range(6)]
def port():
    M={};MER=Mer();GO=Gouttes();n0=set(D.objects);b=Bati();R=random.Random(12);Pi=[mat(c,.62,'enduit',.8,.5,.35,coat=.25) for c in('#8d8f8c','#7c8286','#9a948a')]
    # rue pavee en pente
    pe=math.atan(.235)
    for j in range(78):
        for i in range(8):
            y=-.4-j*.78;x=(i-3.5)*.74+(j%2)*.28;b.met(boite(.70,.74,.24,.07,2),Pi[(i*3+j*5)%3],(x,y,RUE(y)-.12+R.uniform(-.012,.012)),(-pe+R.uniform(-.012,.012),0,R.uniform(-.03,.03)),v=.16)
    b.box(9,62,1,mat('#4a5054',.9,'enduit',.5,.4),(0,-31,RUE(-31)-.75),(-pe,0,0),v=0)
    for q in(-1,1):b.box(.5,62,.4,mat('#a8a294',.8,'enduit',.5,.4,.3),(q*3.25,-31,RUE(-31)+.05),(-pe,0,0),b=.06,v=0)
    b.fin('rue')
    for i in range(8):
        for q in(-1,1):b=Bati();y=-4.5-i*6.6-(q>0)*2.2;maison(b,(q*(6.0+.25*(i%2)),y,RUE(y)-.2),-q*PI/2,1.,i*2+(q>0));b.fin('maison')
    b=Bati()
    for i in range(16):q=(-1,1)[i%2];y=-6-(i//2)*7.5;maison(b,(q*(12.5+R.uniform(0,3)+(i%3)*3.5),y,RUE(y)+R.uniform(.3,2.2)),-q*PI/2+R.uniform(-.2,.2),1.1,40+i,1.15)
    for i in range(9):x=-34+i*8.5;maison(b,(x+R.uniform(-1,1),-1.5-abs(x)*.12,.8),0+R.uniform(-.1,.1)+PI,1.05,70+i) if abs(x)>9 else None
    b.fin('ville')
    # musee en haut de la rue
    b=Bati();Cl=mat('#e9dcc2',.7,'enduit',.4,.35,.22);y0,z0=-64.,RUE(-62);b.box(24,10,16,Cl,(0,y0-6,z0+2),v=0);b.box(26,3.6,1.2,Cl,(0,y0,z0+.3));[b.box(12-.0*i,.5,.25,Cl,(0,y0+2.0+i*.5,z0+.75-i*.25)) for i in range(4)]
    for i in range(6):colonne(b,((i-2.5)*3.3,y0+.6,z0+.8),7.2,.48,Cl)
    b.box(20.5,3.4,1.1,Cl,(0,y0,z0+8.5));b.met(prisme([(-10.8,0),(10.8,0),(0,3.6)],3.2,.1),Cl,(0,y0+1.7,z0+9.05),(PI/2,0,0),v=0);b.met(texte('MUSÉE DES LÉGENDES',.72,.14,'fira-sans-700'),Or(),(0,y0+1.86,z0+8.5),(0,0,PI),v=0);Fb=mat('#4a3324',.5,'bois',.8,.3,.3);b.box(3.0,.4,5.0,Cl,(0,y0-1.0,z0+3.2));b.box(2.5,.4,4.6,Fb,(0,y0-.9,z0+3.1));[b.box(.92,.42,1.5,lum('#ffb85a',2.6),(q*.58,y0-.88,z0+zz)) for q in(-1,1) for zz in(1.9,3.6)]
    for x in(-6.6,-3.3,3.3,6.6):b.box(1.9,.4,3.4,Cl,(x,y0-1.,z0+4));b.box(1.5,.4,3,lum('#ffb85a',2.2),(x,y0-.9,z0+4));b.box(.09,.44,3,Fb,(x,y0-.88,z0+4));[b.box(1.5,.44,.09,Fb,(x,y0-.88,z0+zz)) for zz in(3.1,4.,4.9)]
    b.met(lathe([(5.2,0),(5.2,1.4),(4.9,1.7),(4.7,3.2),(3.8,5.0),(2.2,6.2),(.7,6.7),(.6,7.6),(0,8.4)],48),mat('#4f8a86',.45,'grain',.6,.3,.35,met=.5),(0,y0-6,z0+10),v=0);b.fin('facade')
    # jetee
    b=Bati();Bz=mat('#8b6a4a',.7,'bois',.8,.55,.45,coat=.15)
    for i in range(62):
        y=.2+i*.39;c=0 if i<57 else R.uniform(-.3,.3);b.box(3.5-(0 if i<57 else R.uniform(.3,1.6)),.36,.10,Bz,(c,y,1.35+R.uniform(-.012,.012)),(R.uniform(-.01,.01),R.uniform(-.008,.008),R.uniform(-.008,.008) if i<57 else R.uniform(-.2,.2)),b=.02,v=.2)
    for y in np.arange(1,24,3.2):
        for q in(-1,1):b.met(cyl(.17,.15,3.9,16,.05),Bz,(q*1.62,y,-1.9),v=.1,c=.75);b.met(sph(.17,12,(1,1,.4)),Bz,(q*1.62,y,2.0),v=0,c=.8);b.met(tube(courbe((q*1.62,y,1.85),(q*1.62,y+1.6,1.55),(q*1.62,y+3.2,1.85),n=8),.028,6),mat('#c9b38a',.9,'maille',2,.4),v=0) if y<20 else None
    b.fin('jetee')
    # reverberes : lumieres chaudes reelles
    M['feux']=[]
    for x,y,z in((-2.9,-4,None),(2.9,-15,None),(-2.9,-27,None),(2.9,-39,None),(-1.62,4.2,1.4),(1.62,13.8,1.4)):
        z=RUE(y) if z is None else z;b=Bati();Fe=mat('#25343c',.45,'grain',1,.2,met=.6);b.met(lathe([(0,0),(.16,0),(.16,.1),(.07,.2),(.05,.5),(.045,2.5),(.09,2.55),(.0,2.6)],16),Fe,(x,y,z),v=0);b.met(cyl(.10,.17,.42,8),lum('#ffcf80',14,True),(x,y,z+2.62),v=0);b.met(cyl(.24,.02,.22,8),Fe,(x,y,z+3.04),v=0);o=b.fin('reverbere');o.visible_shadow=False;M['feux'].append(lampe('#ffb35c',95 if y<0 else 45,(x*.86,y,z+2.8),.2))
    # phare
    b=Bati();b.met(lathe([(0,-3),(7,-3),(5.5,.6),(3.2,1.3),(0,1.4)],20),mat('#5a6264',.9,'enduit',.2,.8,.4),(-46,96,0),v=0)
    for i in range(6):b.met(cyl(2.0-.17*i,2.0-.17*(i+1),2.6,28,.02),mat('#d9cfbd' if i%2 else '#a83a3c',.6,'enduit',.4,.3,.3),(-46,96,1.2+2.6*i),v=0)
    b.met(cyl(1.5,1.5,.25,28),mat('#25343c',.5),(-46,96,16.8),v=0);b.met(cyl(.75,.75,1.5,20),lum('#ffe6a8',18,True),(-46,96,17.05),v=0);b.met(cyl(1.1,.1,1.0,20),mat('#a83a3c',.5),(-46,96,18.6),v=0);b.fin('phare')
    # nuages
    Nm=nuage_mat();G_=[]
    for g in range(4):b=Bati();b.met(nuage_geo(g),Nm,v=0);o=b.fin('nuage%d'%g);G_.append(o)
    M['nu']=[]
    for i,(x,y,z,k) in enumerate([(-120,330,34,42),(-52,390,20,40),(18,400,14,36),(95,360,24,46),(175,300,40,52),(-210,250,44,56),(-80,300,74,30),(120,290,92,34),(40,350,60,22),(250,160,60,60),(-270,90,60,60),(-150,-190,70,60),(60,-240,85,70),(190,-150,75,60),(-30,310,112,26)]):
        o=G_[i] if i<4 else instance(G_[i%4],(0,0,0));o.location=(x,y,z);o.scale=(k,k*.8,k*.72);o.rotation_euler=(0,0,-math.atan2(x,y)+(i%3-1)*.25);o.visible_shadow=False;M['nu'].append(o)
    M['lune']=disque('lune',44,(62,430,128),_lune,1.25);M['soleil']=disque('soleil',26,(40,300,58),_soleil,1.7)
    M['tout']=[o for o in D.objects if o not in n0]+[MER.o];M['mer']=MER;M['go']=GO;M['fi']=Filet();M['tout'].append(M['fi'].o);return M
NUITP=dict(ciel=['#86b6bf','#4f8798','#1f4a6e','#0b1f3d'],sol=((-.62,-.62,.55),'#a9d3e6',2.6,3),halo=('#cfe9f0',.07,.20),astre=(.14,1,.22),brume=('#4c7f8d',26,.55,.80),brume_s='#a8cfd0',amb=.75,expo=.45,lampes=1,etoiles=3.,contre=((.16,1,.34),'#cfeef5',4.2))
AUBE=dict(ciel=['#ffc98c','#f59c8e','#a88cc8','#5b7fc4'],sol=((.30,.85,.30),'#ffc68a',5.5,2),halo=('#ffe6b8',.35,.5),astre=(.09,1,.08),brume=('#eba898',30,.42,.62),brume_s='#ffd9a0',amb=.85,expo=.05,lampes=.5,etoiles=0,contre=((-.7,-.5,.6),'#cfd6ff',1.6))
if __name__=='__main__':                 # planche : python port.py dossier vue vue ...
    import time
    t0=time.time();M=port();U=Umi('U');u=Umi('u',True);H=main_umi('H');se,_=seau('se');sp=serpilliere('sp');to=tonneau('to');ba,la=barque('ba');MEo=[U.r,u.r,H,se,sp,to,ba];moteur(int(os.environ.get('LARG',360)),int(os.environ.get('HAUT',640)),4,False);M['go'].met(1,[]);print('scene',round(time.time()-t0,1),flush=True)
    def h(x,y,G=None):return float(M['mer'].h(x,y,2.,1,G))
    for v in sys.argv[2:]:
        t0=time.time();au=v.startswith('aube');M['soleil'].hide_render=not au;M['lune'].hide_render=au;lumiere(AUBE if au else NUITP);G=(0,152,13,.7) if v in('large','face') else None;y=120 if G or v=='objets' else 30;M['mer'].met((0,y),2.,1,G,1)
        for o in MEo:o.location=(0,0,-90);o.scale=(1,1,1)
        if G:U.r.scale=(7,)*3;U.r.location=(0,152,8);U.visage(go=.75,pup=.8);ba.location=(0,120,h(0,120,G))
        if v=='large':cadre((1.6,111,3.2),(0,135,7.5),62,f=16,net=9)
        if v=='face':cadre((0,126,4),(0,152,8.5),48,f=16)
        if v=='rue':cadre((0,-58,24),(0,0,2),52,f=16)
        if v=='jetee':cadre((.9,-1.5,3.4),(-.2,20,1.6),58,f=16)
        if v=='musee':cadre((1.5,-38,14),(0,-64,20),60,f=16)
        if v=='aube':ba.location=(1,34,h(1,34));cadre((-3.5,18,3.4),(1,40,2.6),50,f=16)
        if v=='objets':ba.location=(0,120,h(0,120));u.r.location=(1.7,118.6,1.1);u.r.scale=(.4,)*3;u.visage(go=.0,sou=-.3,pup=1);se.location=(-1.5,117.5,.6);sp.location=(-.9,117.8,.5);to.location=(-3.4,122,1.4);H.location=(2.6,121,2.0);H.scale=(.6,)*3;cadre((0,111.5,2.4),(0,120,1.2),44,f=16)
        S.render.image_settings.file_format='JPEG';S.render.filepath=f'{sys.argv[1]}/{v}.jpg';bpy.ops.render.render(write_still=True);print(v,round(time.time()-t0,1),flush=True)
