"""« La corde » : descente dans l'eau noire. python corde.py essai [plan:u,u] | rendu [plans]
(STUDIO_TMP, TEXT = dossier de corde-textures.mjs, LARG, HAUT, ECH)"""
from base import *
from dessins import matimg,image
import time,math
from mathutils import Matrix
cd=CAM.data;FPS=24;P=16.                      # tout ce qui defile est periodique : 16 m
def per(p,f,o,s=0):
    """bruit fractal exactement periodique de 16 m"""
    from base import _lat
    p=np.asarray(p,float)*2*f;r=0;a=1;t=0
    for k in range(o):r=r+a*map_coordinates(_lat,(p+s*7+k*11).T,order=1 if k>1 else 2,mode='grid-wrap');t+=a;a*=.52;p=p*2
    return r/t*2-1
def relief(x,z):
    """hauteur de la paroi vers la camera (-y) : plis, crevasses, cratères"""
    q=np.stack([x,z*0,z],1);w=per(q,.5,3,1);pl=1-np.abs(per(np.stack([x*.35+w*.5,z*0+3,z],1),1,3,2))*2.2
    cr=np.clip(per(np.stack([x,z*0+9,z],1),2,2,5)-.18,0,1);return .55*per(q,.25 if 0 else .5,4)+.30*pl-.55*cr+.05*per(q,4,2,3)
def grille(X,Y,Z):
    n,m=X.shape;V=np.stack([X,Y,Z],2).reshape(-1,3);i,j=np.meshgrid(np.arange(n-1),np.arange(m-1),indexing='ij');i,j=i.ravel(),j.ravel();F=np.stack([i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1],1);return V,lisse(V,F),F
def eau(d,k2=1):
    k=math.exp(-max(0,d-6)/34);c=lambda a,b:tuple(mix(x,y,k) for x,y in zip(lin(a),lin(b)));return dict(ciel=[c('#010409','#0a5478'),c('#010409','#0d6a92'),c('#02060c','#2aa6cc'),c('#04101a','#c8f6ff')],sol=((.25,-.35,1),'#bfeeff',4.2*k,9),halo=('#d8fbff',.5*k,2.2*k),astre=(0,.12,1),brume=(c('#010409','#0a5478'),.6,mix(9,4.2,k),.97),brume_s=c('#02060c','#1f8fb8'),amb=mix(.35,1.15,k),contre=((0,-1,-.3),'#2a7fa8',.25*k),expo=mix(.9,.35,k))
def commun_():
    G={};RO=mat('#4d5a58',.7,'grain',.5,.9,.55,coat=.05)
    x=np.linspace(-22,22,330);z=np.linspace(-32,32,520);X,Z=np.meshgrid(x,z,indexing='ij');h=relief(X.ravel(),Z.ravel()).reshape(X.shape);b=Bati();b.met(grille(X,2.35-h,Z),RO,v=0);G['mur']=b.fin('mur')
    def corde(b,z0,z1,r,m,c=None,pas=.16):
        z=np.arange(z0,z1,.022)
        for k in range(3):a=z/pas*2*PI+k*2*PI/3;b.met(tube(np.stack([np.cos(a)*r*.52,np.sin(a)*r*.52,z],1),r*.56,7),m,v=.02)
    CO=mat('#d9b36a',.85,'maille',3,.8,.35);b=Bati();corde(b,-24,24,.022,CO);G['corde']=b.fin('corde');b=Bati();corde(b,0,8,.022,CO);
    # noeud, plaque 100 m
    for k in range(5):
        t=np.linspace(0,2*PI,26);b.met(tube(np.stack([.036*np.cos(t),.036*np.sin(t),-.05+k*.028+.012*np.sin(t+k)],1),.017,8),CO)
    G['fin']=b.fin('fin')
    CH=mat('#a3262a',.35,'grain',7,.9,.4,sss=.35,coat=.6);z=np.linspace(-14,-.02,700);b=Bati();b.met(tube(np.stack([.016*np.sin(z*5),.016*np.cos(z*4.1),z],1),.030+.007*np.sin(z*23)+.005*np.sin(z*61),12),CH,v=0)
    for k in range(3):
        t=np.linspace(0,1,60);a=t*22+k*2.1;b.met(tube(np.stack([(.05-.02*t)*np.cos(a),(.05-.02*t)*np.sin(a),-.12+t*.26],1),.0085*(1-t*.6),7),CH,v=.1)
    G['chair']=b.fin('chair')
    b=Bati();b.met(boite(.17,.012,.095,.008,3),mat('#e8c22e',.4,'enduit',2,.5,.3,coat=.3),(.115,-.03,.17),(.1,.05,.12));V=texte('100 m',.034,.006);b.met(V,mat('#101010',.5),(.115,-.043,.17),(.1,.05,.12));b.met(tube([(0,0,.2),(.03,-.02,.205),(.045,-.03,.2)],.004,6),mat('#222222',.4));G['plaque']=b.fin('plaque')
    # neige marine
    r=np.random.default_rng(4);b=Bati();m=mat('#cfe6ee',.9,emit=.05);n0=420
    for q in r.random((n0,3)):
        p=np.array([(q[0]-.5)*5,(q[1]-.45)*4.2,q[2]*4]);k=.0022+.0045*r.random()**3
        if abs(p[0])<.3 and p[1]<.2:continue
        for o in(-4,0):b.met(sph(k,6,(1,1,1+r.random())),m,(*p[:2],p[2]+o))
    G['neige']=b.fin('neige')
    # jambes et palmes
    NE=mat('#0c0f13',.6,'maille',6,.4,.25);GR=mat('#c8402a',.5,'maille',6,.4);JA=mat('#f0c21c',.32,'grain',2,.12,.1,coat=.5);NO=mat('#0c0d10',.4)
    for s in(-1,1):
        b=Bati();h,k,c=(0,0,0),(s*.05,.36,-.30),(s*.06,.40,-.74);L=courbe(h,(s*.03,.19,-.12),k,(s*.06,.40,-.52),c,n=10);n=len(L);b.met(tube(L,np.interp(np.linspace(0,1,n),[0,.42,.5,.7,1],[.092,.066,.066,.063,.044]),22),NE,v=0)
        b.met(tube(L[3:18]+np.array([s*.05,.0,.055]),.007,6),GR,v=0);b.met(sph(.072,20,(1,1.05,1.15)),mat('#15191e',.45,'grain',8,.4),(s*.05,.375,-.31))
        with b.pousse((s*.06,.42,-.80),(-.12,0,-s*.16)):
            b.met(sph(.062,18,(.8,1.6,.72)),NO,(0,.03,0));po=[(-.052,.05),(.052,.05),(.112,.50),(.095,.56),(.03,.535),(0,.55),(-.03,.535),(-.095,.56),(-.112,.50)];b.met(prisme(po,.012,.004),JA,(0,.03,-.012))
            for e in(-1,1):b.met(tube([(e*.05,.06,0),(e*.078,.32,.004),(e*.104,.54,0)],[.013,.010,.006],8),NO,(0,.03,0))
            for e in(-.03,0,.03):b.met(tube([(e*.8,.14,.004),(e*1.5,.5,.002)],.004,6),mat('#c99c10',.4),(0,.03,0))
        G[f'j{(s+1)//2}']=b.fin(f'j{s}')
    # main gantee, paume vers +y
    b=Bati();gl=[sph(.05,18,(.95,.42,1.05))]
    for i,(a,l) in enumerate([(-.30,.080),(-.08,.095),(.12,.088),(.34,.07)]):x0=-.034+i*.0225;gl.append(tube(courbe((x0,0,.028),(x0+math.sin(a)*l*.5,-.012,.03+math.cos(a)*l*.55),(x0+math.sin(a)*l,.008,.03+math.cos(a)*l*1.02),n=8),[.0125]*12+[.0105]*5,12))
    gl.append(tube(courbe((-.035,0,-.02),(-.075,-.008,.012),(-.092,.004,.05),n=8),.0125,12));V,N,F=sculpte(gl,.0038,3);b.met((V,N,F),NE,v=0);b.met(tube([(.004,-.004,-.03),(.03,-.10,-.16),(.10,-.34,-.40)],[.036,.045,.062],22),NE,v=0);b.met(tube([(.012,-.035,-.075),(.02,-.066,-.112)],[.046,.049],22),GR,v=0);G['main']=b.fin('main')
    # plongeur vu d'en dessous
    b=Bati();b.met(sph(.2,22,(1,.7,1.7)),NE,(0,0,.28));b.met(sph(.125,20),NO,(0,.05,.72));b.met(cyl(.09,.09,.55,20),mat('#6d7a82',.3,met=.8),(0,-.22,.02))
    for s in(-1,1):b.met(tube(courbe((s*.2,0,.5),(s*.34,.16,.36),(s*.10,.30,.62),n=8),[.055]*9+[.04]*8,14),NE)
    G['corps']=b.fin('corps')
    # oeil : deux paupieres deformables, globe texture
    x=np.linspace(-4.4,4.4,170);v=np.concatenate([np.linspace(0,.5,34)[:-1],np.linspace(.5,4.6,62)]);G['pau']=[]
    for sg in(1,-1):
        X,Vv=np.meshgrid(x,v,indexing='ij');b=Bati();b.met(grille(*((X,X*0,sg*Vv) if sg>0 else (X[::-1],X*0,sg*Vv))),mat('#46514f',.5,'grain',.5,.9,.55,coat=.18),v=0);o=b.fin('paup');G['pau'].append((o,X if sg>0 else X[::-1],Vv,sg))
    V,N,F=sph(1.62,96);me=D.meshes.new('oeil');me.from_pydata(V.tolist(),[],[list(map(int,f)) for f in F]);u=me.uv_layers.new();co=np.array([V[l.vertex_index] for l in me.loops]);uu=np.c_[co[:,0]/3.24+.5,co[:,2]/3.24+.5];u.data.foreach_set('uv',uu.astype(np.float32).ravel())
    for f in me.polygons:f.use_smooth=True
    G['mi']=matimg('iris0',.08,.16,alpha=False);pr=G['mi'].node_tree.nodes[next(q.name for q in G['mi'].node_tree.nodes if q.type=='BSDF_PRINCIPLED')];pr.inputs['Coat Weight'].default_value=1;pr.inputs['Coat Roughness'].default_value=.03;me.materials.append(G['mi']);o=D.objects.new('oeil',me);COL.objects.link(o);G['oeil']=o
    l=D.lights.new('l','SPOT');l.color=lin('#eaf6ff');l.spot_blend=.75;l.shadow_soft_size=.03;G['lampe']=D.objects.new('l',l);COL.objects.link(G['lampe']);G['pt']=lampe('#9fe4ff',0,(0,0,0),.25);b=Bati();b.met(sph(.05,14),lum('#dff6ff',60,True));G['phare']=b.fin('phare');G['fond']=lampe('#3f9ad0',0,(0,0,0),.8);return G
OE=(0,1.55,1.62)                                # centre de l'oeil dans son repere
def paupieres(G,o,f):
    G['mi'].node_tree.nodes['im'].image=image(f'iris{min(7,int(8*ss(.55,1.,o)*.999))}')
    for ob,X,Vv,sg in G['pau']:
        B=np.clip(1-(X/1.75)**2,0,1)**.62*(1.02 if sg>0 else .74)*o;z=sg*(Vv-.03*(1-min(1,o*8))+B*np.exp(-Vv/.55));r2=X**2/3.6+z**2/2.2;bo=1.05*np.exp(-r2*.75);le=.16*np.exp(-Vv/.10)*(np.abs(X)<1.9);pli=.06*np.sin(Vv*16-np.abs(X)*1.6)*np.exp(-Vv/1.0)*np.exp(-(X/2)**2)
        y=2.35-relief(X.ravel(),(sg*Vv).ravel()).reshape(X.shape)*(1-.93*np.exp(-r2*.42))-bo+le*.6*(.15+.85*o)-pli;V=np.stack([X,y,z],2).reshape(-1,3);me=ob.data;me.vertices.foreach_set('co',V.astype(np.float32).ravel());n,m=X.shape;q=me.attributes['v'];c=(1-.55*np.exp(-Vv/.09)*(np.abs(X)<1.8)).ravel();q.data.foreach_set('value',c.astype(np.float32));me.normals_split_custom_set_from_vertices(np.tile([0,-1.,0],(len(V),1)).astype(np.float32)) if 0 else None
        i,j=np.meshgrid(np.arange(n-1),np.arange(m-1),indexing='ij');i,j=i.ravel(),j.ravel();F=np.stack([i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1],1);N=lisse(V,F);N=N if N[:,1].mean()<0 else -N;me.normals_split_custom_set_from_vertices(N.astype(np.float32));me.update()
MOB='mur corde fin chair plaque neige j0 j1 main corps oeil phare'.split()
G={};prof=0
def scene(d,base,montre,lam=0,cible=None,a=62,d0=(.10,.12)):
    """d profondeur, base : decalage periodique fige pour l'image en cours"""
    global prof;prof=d;z=d-base
    for k in MOB:voir(G[k],k in montre)
    for o,*_ in G['pau']:voir(o,'oeil' in montre);o.location=(0,0,0)
    G['mur'].location.z=z;G['corde'].location=(0,.62,z);G['neige'].location=(0,0,(d-math.floor(base/4)*4)-0 if 0 else z%4 if 0 else d-4*math.floor(base/4+.0));G['lampe'].data.energy=lam;G['pt'].data.energy=G['fond'].data.energy=0
    CAM.rotation_mode='XYZ'
def torche(cible,e,a=60,d=(.10,.12)):
    M=Matrix.LocRotScale(CAM.location,CAM.rotation_euler,None);p=M@Vector((d[0],d[1],0));l=G['lampe'];l.location=p;l.rotation_euler=(p-Vector(cible)).to_track_quat('Z','Y').to_euler();l.data.energy=e;l.data.spot_size=math.radians(a)
def jambes(t,k=1):
    for s in(0,1):o=G[f'j{s}'];o.location=((s*2-1)*.125,.02,-.62);o.rotation_euler=(.16*k*math.sin(t*2.1+s*2.6),.04*math.sin(t*1.3+s),0)
B=lambda d:P*math.floor(d/P)
prof_=lambda t:8+ (54*ss(0,8,t)*1.0)            # 0..8 s : 8 -> 62 m
def a1(u,t,b):
    d=6+t*1.6;scene(d,b,['mur','corde','neige','j0','j1']);jambes(t);cadre((.02*math.sin(t*1.1),-.14,.26+.02*math.sin(t*1.4)),(.03*math.sin(t*.7),.40,-1.6),62,.05*math.sin(t*.8),f=6,net=1.35,t=t,tremble=.5);G['corde'].location.y=.50
def plongeur(t,x,y,z,sens=1):
    for s in(0,1):o=G[f'j{s}'];o.location=(x+(s*2-1)*.12,y+.05,z);o.rotation_euler=(-.35+.38*math.sin(t*2.6+s*PI),0,0)
    G['corps'].location=(x,y,z);G['phare'].location=(x+.03,y+.17,z+.78)
def a2(u,t,b):
    d=14+50*(u**1.25);scene(d,b,['mur','corde','neige','j0','j1','corps','phare']);plongeur(t,.12,.0,0);G['neige'].location.x=-9;cadre((mix(-11.5,-9.5,u),mix(-6.2,-5.4,u),mix(4.6,-1.6,u)),(.6,mix(-.5,-.2,u),mix(-.6,.35,u)),50,.03*math.sin(t*.7),f=8,t=t,tremble=.35);G['pt'].location=(.1,.8,.75);G['pt'].data.energy=mix(20,120,u)
def a3(u,t,b):
    d=96+4.0*outC(t/2.0);scene(d,b,['mur','neige','fin','plaque','chair']);z=d-100;
    for k in('fin','plaque','chair'):G[k].location=(0,.62,z)
    e=ss(.42,.85,u);cadre((mix(-.10,.12,u),mix(-.30,-.12,e),mix(.06,-.16,e)),(mix(.03,.0,e),.62,mix(.09,-.32,e)),44,.05*math.sin(t),f=3.2,net=mix(.92,.80,e),t=t,tremble=.6);torche((0,.62,mix(.08,-.28,e)),13,58)
def a4(u,t,b):
    d=100+212*u**1.7;scene(d,b,['mur','neige','j0','j1','chair']);G['chair'].location=(0,.62,4+.0);k=ss(0,.12,u);jambes(t*3,1.8);cadre((.03*math.sin(t*17)*k,-.12,.1),(.08*math.sin(t*5),1.3,-1.25),mix(66,84,k),.16*math.sin(t*3.1),f=6,net=1.6,t=t,tremble=2.4*k);torche((0,1.6,-1.5),90,80)
def a5(u,t,b):
    d=312;scene(d,b,['mur','neige','main']);G['neige'].location.z+=.05*t;w=ss(.18,.5,u);cadre((mix(-.25,-.05,u),mix(.35,.62,u),.02*math.sin(t*1.5)),(.12,2.2,-.05),58,.03*math.sin(t),f=4,net=1.0,t=t,tremble=.55);G['main'].location=(.10+.004*math.sin(t*9)*w,mix(1.0,1.50,w),mix(-.35,-.03,w)-.0);G['main'].rotation_euler=(mix(.5,.06,w),0,-.15);G['main'].scale=(1.15,)*3;torche((mix(-.3,.25,ss(0,.4,u)),2.1,mix(.4,0,ss(0,.4,u))),26,54)
def a6(u,t,b):
    d=312;scene(d,b,['oeil','neige']);G['neige'].location.z+=.05*t;o=ss(.24,.44,u)*(1-.93*math.exp(-((u-.64)/.022)**2));G['o']=o;G['oeil'].location=(0,3.10,.12);r=.30*ss(.70,.80,u);G['oeil'].rotation_euler=(-.05-.10*ss(.70,.80,u),0,mix(.34,-.06,ss(.46,.54,u)));e=ss(0,.75,u);cadre((mix(.25,-.05,e),mix(.1,-3.0,e),mix(.0,.1,e)),(0,2.2,.06),mix(52,58,e),.03*math.sin(t),f=5,net=mix(1.7,4.4,e),t=t,tremble=mix(.4,.9,o));torche((.1*math.sin(t*2),2.2,.1),mix(22,230,e),mix(62,50,e),(.25,.45))
def a7(u,t,b):
    d=300;scene(d,b,['corde','neige','j0','j1','corps','phare']);G['corde'].location=(0,.55,0);h=mix(8.5,3.6,u**1.1);x=.12*math.sin(t*.9);
    plongeur(t,x,0,h);G['pt'].location=(x+.1,.75,h+.9);G['pt'].data.energy=60;G['fond'].location=(0,1,h+4.5);G['fond'].data.energy=900;cadre((.35,-.55,-.4),(.05,.35,3.4),62,.10*math.sin(t*.8),f=5,net=h,t=t,tremble=.6)
PLANS=[('a1',0,3.5,a1),('a2',3.5,8,a2),('a3',11,16,a3),('a4',16,19.5,a4),('a5',19.5,23,a5),('a6',23,28,a6),('a7',32.5,36.5,a7)]
def profondeur(nom,u,t):return {'a1':6+t*1.6,'a2':14+50*(u**1.25),'a3':96+4*outC(t/2),'a4':100+212*max(0,u)**1.7,'a7':300}.get(nom,312)
def main():
    global G;mode,*a=sys.argv[1:];w,h,sp=(270,480,16) if mode=='essai' else (int(os.environ.get('LARG','900')),int(os.environ.get('HAUT','1600')),int(os.environ.get('ECH','4')));G=commun_();moteur(w,h,sp,mode!='essai');c=S.cycles;c.diffuse_bounces=1;c.max_bounces=3;c.glossy_bounces=1;c.denoising_prefilter='FAST';objs=[G[k] for k in MOB]+[G['lampe'],G['pt'],CAM];dos=f'{TMP}/{"essai" if mode=="essai" else "im"}';os.makedirs(dos,exist_ok=True)
    for nom,ta,tb,an in PLANS:
        if a and not any(q.split(':')[0]==nom for q in a):continue
        f0,f1=round(ta*FPS),round(tb*FPS);T=tb-ta;fr=list(range(f0,f1))
        if mode=='essai':us=[float(x) for q in a if q.startswith(nom+':') for x in q.split(':')[1].split(',')] or [.55];fr=[round(f0+u*(f1-1-f0)) for u in us]
        elif all(os.path.exists(f'{dos}/{f:04d}.png') for f in fr):continue
        def pose(x,f):t=x/FPS-ta;u=max(0,t/T);b=B(profondeur(nom,(f/FPS-ta)/T,f/FPS-ta));an(u,max(0,t),b)
        for f in fr:
            p=f'{dos}/{nom}_{f:04d}.png' if mode=='essai' else f'{dos}/{f:04d}.png'
            if mode=='rendu' and os.path.exists(p):continue
            for o in objs:o.animation_data_clear()
            cd.animation_data_clear()
            for e in(-.3,.3):pose(f+e,f);cle(objs,f+e);cd.keyframe_insert('lens',frame=f+e);cd.dof.keyframe_insert('focus_distance',frame=f+e)
            lineaire();pose(f,f);L=eau(prof);bc,b0,bd,bm=L['brume'];L['brume']=(bc,b0,bd*(.45 if nom in('a2','a1') else 1),bm);nom=='a6' and paupieres(G,G['o'],f)
            if nom=='a7':L=eau(62);L['brume']=(L['brume'][0],.6,3.2,.97)
            lumiere(L);SOL.hide_render=SOL.data.energy<.02
            if nom=='a7':S.view_settings.exposure=.6
            S.frame_set(f);t0=time.time();S.render.filepath=p+'.tmp.png';bpy.ops.render.render(write_still=True);os.replace(p+'.tmp.png',p);print(nom,f,round(time.time()-t0,1),flush=True)
if __name__=='__main__':main()
