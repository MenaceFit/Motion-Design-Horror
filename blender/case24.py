"""« La case 24 » : calendrier de l'Avent en carton, un seul plan-sequence qui boucle.
python case24.py essai [t,t,t] | rendu [t0 t1] | trace   (STUDIO_TMP, TEXT = dossier de case-textures.mjs, LARG, HAUT, ECH)"""
from base import *
from dessins import matimg,image
from mathutils import Matrix
import time,json
cd=CAM.data;FPS=24;T=33.;TX=os.environ['TEXT'];CASES=json.load(open(TX+'/cases.json'));CL,CH=3.,5.46;C={c['n']:c for c in CASES}
def seg(t,a,b):return min(1,max(0,(t-a)/(b-a)))
def maille(nom,Q,parent=None):
    """Q : [(4 points, 4 uv ou None, materiau)] : aretes vives"""
    V=[];F=[];U=[];M=[];ms=[]
    for p,u,m in Q:
        F.append(tuple(range(len(V),len(V)+4)));V+=[tuple(q) for q in p];U+=u or [(0,0),(1,0),(1,1),(0,1)]
        if m not in ms:ms.append(m)
        M.append(ms.index(m))
    me=D.meshes.new(nom);me.from_pydata(V,[],F);u=me.uv_layers.new();u.data.foreach_set('uv',np.array(U,np.float32).ravel());me.polygons.foreach_set('material_index',np.array(M,np.int32));a=me.attributes.new('v','FLOAT','POINT');a.data.foreach_set('value',np.ones(len(V),np.float32))
    for m in ms:me.materials.append(m)
    o=D.objects.new(nom,me);COL.objects.link(o);o.parent=parent;return o
uvf=lambda x,z:(x/CL+.5,z/CH+.5)
EP=.018
LAY={20:[.42,.31,.20,.12,.03],21:[.42,.32,.22,.11,.025],22:[.40,.29,.15,.02],23:[.42,.31,.18,.05],24:[.98,.80,.52]}
def monte():
    G={'porte':{},'lum':{},'vi':{},'mv':{}};FA=matimg('face',.62,alpha=False);KR=matimg('kraft',.8,alpha=False);DK=mat('#2b1a12',.9);SO=mat('#0b0706',.95)
    # face percee
    xs=sorted({-CL/2,CL/2}|{round(c['x']+s*c['w']/2,5) for c in CASES for s in(-1,1)});zs=sorted({-CH/2,CH/2}|{round(c['z']+s*c['h']/2,5) for c in CASES for s in(-1,1)});Q=[]
    for a,b in zip(xs,xs[1:]):
        for c,d in zip(zs,zs[1:]):
            x,z=(a+b)/2,(c+d)/2
            if any(abs(x-q['x'])<q['w']/2 and abs(z-q['z'])<q['h']/2 for q in CASES):continue
            Q.append(([(a,0,c),(b,0,c),(b,0,d),(a,0,d)],[uvf(a,c),uvf(b,c),uvf(b,d),uvf(a,d)],FA))
    for c in CASES:
        a,b,e,d=c['x']-c['w']/2,c['x']+c['w']/2,c['z']-c['h']/2,c['z']+c['h']/2;n=c['n'];P=LAY[n][0]+.02 if n in LAY else .2;W1={20:mat('#1a2748',.85),21:mat('#1a2748',.85),22:mat('#6b4227',.85),23:mat('#22335c',.85),24:mat('#4a2e20',.85)}.get(n,SO)
        for m,y0,y1 in((KR,0,EP),(W1,EP,P)):
            Q+=[([(a,y0,e),(a,y1,e),(a,y1,d),(a,y0,d)],None,m),([(b,y1,e),(b,y0,e),(b,y0,d),(b,y1,d)],None,m),([(a,y0,e),(b,y0,e),(b,y1,e),(a,y1,e)],None,m),([(a,y1,d),(b,y1,d),(b,y0,d),(a,y0,d)],None,m)]
        Q.append(([(a,P,e),(b,P,e),(b,P,d),(a,P,d)],None,W1));g=.004;w,h=c['w']-2*g,c['h']-2*g;E=.012
        u=[uvf(a+g,e+g),uvf(b-g,e+g),uvf(b-g,d-g),uvf(a+g,d-g)];p=lambda x,y,z:(x,y,z-h/2);pr=vide(f'p{n}',None,(a+g,0,c['z']))
        maille(f'q{n}',[([p(0,-E,0),p(w,-E,0),p(w,-E,h),p(0,-E,h)],u,FA),([p(w,0,0),p(0,0,0),p(0,0,h),p(w,0,h)],None,KR),([p(w,-E,0),p(w,0,0),p(w,0,h),p(w,-E,h)],None,KR),([p(0,-E,h),p(w,-E,h),p(w,0,h),p(0,0,h)],None,KR),([p(0,0,0),p(w,0,0),p(w,-E,0),p(0,-E,0)],None,KR)],pr);G['porte'][n]=pr
        if n==24:
            q=plan('doigts',-.30,.46,matimg('doigts',.7),pr,(w-.145,-E-.012,.05));q.visible_shadow=True;G['doigts']=q
    s=CL/2+.03;t=CH/2+.03;R=1.1;Q+=[([(-s,.03,-t),(-s,R,-t),(-s,R,t),(-s,.03,t)],None,KR),([(s,R,-t),(s,.03,-t),(s,.03,t),(s,R,t)],None,KR)];maille('boite',Q)
    b=Bati();b.box(CL+.10,.05,.05,mat('#8c6a2f',.35,'grain',3,.3,.2,met=.7),(0,.0,CH/2+.03),b=.012);b.box(CL+.10,.05,.05,mat('#8c6a2f',.35,'grain',3,.3,.2,met=.7),(0,.0,-CH/2-.03),b=.012)
    for q in(-1,1):b.box(.05,.05,CH+.10,mat('#8c6a2f',.35,'grain',3,.3,.2,met=.7),(q*(CL/2+.03),0,0),b=.012)
    b.fin('cadre');maille('mur',[([(-6,1.2,-7),(6,1.2,-7),(6,1.2,7),(-6,1.2,7)],None,mat('#1a100d',.9))])
    # decors
    for n,L in LAY.items():
        c=C[n]
        for i,y in enumerate(L):
            q=plan(f'c{n}_{i}',c['w'],c['h'],matimg(f'c{n}_{i}',.8,alpha=i>0),None,(c['x'],y,c['z']));q.visible_shadow=True
        for v in range(3):
            k={20:'attend',21:'marche',22:'monte',23:'penche',24:'epaule'}[n];q=plan(f'v{n}_{v}',1,1,matimg(f'v_{k}{v}',.8),None);q.visible_shadow=True;G['vi'][n,v]=q
        z=c['z'];w=c['w'];l=lampe({20:'#a9c4ff',21:'#a9c4ff',22:'#ffb060',23:'#8fb0ff',24:'#ff9a48'}[n],0,(c['x']-w*.18,-.10 if n<24 else -.12,z+c['h']*.26),.05);l2=lampe({20:'#ffcf80',21:'#ffcf80',22:'#ff9a48',23:'#ffb868',24:'#ffb050'}[n],0,(c['x']+w*{20:.14,21:.1,22:.2,23:-.3,24:.264}[n],{20:.26,21:.27,22:.22,23:.25,24:.72}[n],z+c['h']*{20:.12,21:.05,22:.16,23:.10,24:-.10}[n]),.02);G['lum'][n]=(l,l2)
    fr=os.environ.get('BOUCLE');a,b,h=mini();G['mini']=plan('mini',h*9/16,h,matimg('boucle' if fr else 'face',.6,.42 if fr else .15,alpha=False),None,(a,.955,b))
    q=plan('oeil',.44,.44,matimg('oeil',.35,.10,alpha=False),None,(.42,.10,C[24]['z']+.12));G['oeil']=q;G['nuit']=maille('nuit',[([(-.56,.16,C[24]['z']-.63),(.56,.16,C[24]['z']-.63),(.56,.16,C[24]['z']+.63),(-.56,.16,C[24]['z']+.63)],None,mat('#050303',1.,spec=0))])
    r=np.random.default_rng(1);m=mat('#ffffff',.9,emit=.25);G['neige']={}
    for n in(20,21):
        b=Bati()
        for q in r.random((46,4)):
            for o in(0,.6):b.met(sph(.0016+.0022*q[3],6),m,((q[0]-.5)*.48,.02+q[1]*.36,(q[2]-.5)*.6+o))
        G['neige'][n]=b.fin(f'neige{n}')
    G['cle']=lampe('#ffc488',0,(-2.6,-4.2,3.0),.5);G['froid']=lampe('#5a78d8',0,(3.4,-3.4,-1.5),.9);return G
def mini():c=C[24];return c['x']+(470-500)/1000*c['w'],c['z']+.62-330/1200*1.24,.44
# ---------------- camera : (t, x, distance, z, cible dx, cible dz, champ, roulis)
D0=5.05
def pl(n,t,x,d,z,a=0,b=0,r=0):c=C[n];return (t,c['x']+x,-d,c['z']+z,c['x']+a,c['z']+b,r)
_a,_b,_h=mini();DM=lambda k=1.:_h/2/math.tan(math.radians(58)/2)*k
DF=CH*1.035/2/math.tan(math.radians(58)/2)
K=[(0,0,-DF,0,0,0,0),(1.6,.10,-DF*.72,-.15,.06,-.2,.01),(2.75,.30,-2.2,C[24]['z']+.05,.22,C[24]['z']+.05,.03),(3.3,.0,-3.3,.3,.1,.2,0),
 pl(20,4.7,.06,1.15,.05),pl(20,5.5,.05,.62,.02,0,-.02),pl(20,8.3,-.03,.44,-.04,.01,-.07,-.02),(8.95,C[20]['x']-.5,-1.75,C[20]['z']-.35,C[20]['x']-.5,C[21]['z']+.3,0),
 pl(21,9.6,.05,1.05,.02),pl(21,10.5,.04,.62,.03,0,-.03),pl(21,12.7,-.02,.42,-.04,.01,-.09,.02),(13.4,.0,-2.3,C[21]['z']-1.1,.2,C[22]['z']+1.0,.03),
 pl(22,14.1,.0,1.05,.04),pl(22,15.0,-.07,.60,-.05,-.04,-.07),pl(22,17.2,.07,.45,.06,.05,.03,-.02),(17.85,C[23]['x']+1.0,-2.1,C[22]['z']-.35,C[23]['x']+.6,C[23]['z']+.3,0),
 pl(23,18.5,-.02,1.05,.03),pl(23,19.4,.0,.62,.02,0,-.03),pl(23,22.0,.05,.40,.0,.045,-.03,.02),(22.8,.0,-2.6,-.6,0,-.5,0),
 pl(24,23.8,.02,1.75,.0),pl(24,25.5,.0,1.55,.0),pl(24,27.0,.05,.95,.0,.02,-.02),pl(24,29.4,.0,.62,.04,.02,.0,-.015),(30.9,_a,.955-DM(2.2),_b+.0,_a,_b,0),(32.96,_a,.955-DM(),_b,_a,_b,0),(33.2,_a,.955-DM(),_b,_a,_b,0)]
def camera(t):
    """Hermite a tangentes finies (sans depassement)"""
    k=np.array(K);T_=k[:,0];V=k[:,1:];i=int(np.clip(np.searchsorted(T_,t,'right')-1,0,len(K)-2));h=np.diff(T_);d=np.diff(V,axis=0)/h[:,None]
    def m(j):
        if j<=0 or j>=len(K)-1:return d[0]*0 if j else d[0]*.4
        a,b=d[j-1],d[j];return np.where(a*b>0,2*a*b/(a+b+1e-12),0)
    u=(t-T_[i])/h[i];a,b,m0,m1=V[i],V[i+1],m(i)*h[i],m(i+1)*h[i];u2,u3=u*u,u**3;return (2*u3-3*u2+1)*a+(u3-2*u2+u)*m0+(-2*u3+3*u2)*b+(u3-u2)*m1
OUV={20:(4.5,8.75),21:(9.35,13.1),22:(13.85,17.6),23:(18.2,22.4)}
def angle(n,t):
    if n in OUV:a,b=OUV[n];return math.radians(128)*(back(seg(t,a,a+.65))-ss(b,b+.5,t)*.86)
    if n==24:
        if t<3.4:return math.radians(38+7*ss(.2,1.6,t)+1.5*math.sin(t*5))*(1-ss(2.72,2.84,t))
        co=sum(math.exp(-(t-q)*14)*(t>=q) for q in(24.0,24.32,24.64));return math.radians(4.5)*co*abs(math.sin((t-24)*30))+math.radians(132)*back(seg(t,25.35,26.2))
    r=hache(n);return math.radians(4+26*r*r)+.012*math.sin(t*1.7+n)
def hache(n,k=0):return (math.sin(n*127.1+k*311.7)*43758.5453)%1
def visiteur(G,t):
    for q in G['vi'].values():q.hide_render=True
    s=math.floor(t*8)/8;v=int(s*8)%3
    def pose(n,x,z,y,h):
        c=C[n];o=G['vi'][n,v];o.hide_render=False;o.scale=(h,h,1);o.location=(c['x']+x,y,c['z']+z+h*(.5-.025))
    if 4.3<t<9.4:pose(20,*((.02,-.165,.255,.155) if t<6.7 else (-.03,-.215,.16,.27) if t<7.65 else (.0,-.285,.075,.45)))
    if 9.2<t<13.7:u=min(1,max(0,(s-10.3)/1.6));pose(21,mix(-.17,.004,u),-.205+.006*(v%2)*(u<1),.165,.29)
    if 13.7<t<18.2:i=min(6.,1+max(0,math.floor((s-14.7)/.42)));pose(22,(60+i*105+52)/2000-.25,.3-(1130-i*84-14)/2000,.22,.235)
    if 18<t<23:u=ss(19.6,21.6,s);t>19.55 and pose(23,mix(-.13,-.045,u),-.20,.245,mix(.44,.50,u))
    if t>27.6:pose(24,.30,-.64,.44,.98)
def scene(G,t):
    for n,p in G['porte'].items():p.rotation_euler=(0,0,-angle(n,t))
    x,y,z,a,b,r=camera(t);cadre((x,y,z),(a,.955 if t>29.4 else .1,b),58,r,f=5.6,net=max(.2,abs(y)+(.2 if 4.9<t<8.3 or 9.9<t<12.7 or 14.5<t<17.2 or 18.9<t<22 else .5 if 26<t<29.5 else .955*ss(29.4,30.5,t))),t=t,tremble=.25*(1-ss(31,32.5,t))*ss(0,.6,t));visiteur(G,t)
    fl=1+.10*float(bruit([[t*1.9,0,0]],1,2)[0]);G['cle'].data.energy=mix(860,600,ss(1.5,4,t))*fl;G['froid'].data.energy=170
    for n,(l,l2) in G['lum'].items():
        o=min(1,abs(angle(n,t))/1.2);no=1
        if n==20:no=.03 if any(q<=t<q+.13 for q in(6.62,7.57)) else 1
        if n==23:no=.02 if 19.45<=t<19.7 else 1
        if n==24:no=0 if t<20 else .03 if 27.45<=t<27.8 else 1
        k=4.2 if n==24 else 1;l.data.energy=.95*k*o*no;l2.data.energy=.62*k*o*no*fl*(1.7 if n in(22,24) else 1)
    G['oeil'].hide_render=G['nuit'].hide_render=G['doigts'].hide_render=t>3.4
    if t<3.4:G['oeil'].location.x=.44+.015*math.sin(math.floor(t*4)*2.3)
    for n,o in G['neige'].items():c=C[n];o.location=(c['x']+.004*math.sin(t),0,c['z']-(t*.055)%.6);o.hide_render=not(OUV[n][0]-.1<t<OUV[n][1]+.6)
NUIT=dict(ciel=['#0a0a16']*4,sol=((.2,-.5,1),'#ffffff',0,5),halo=('#000000',0,0),brume=('#000000',50,.01,.1),amb=.45,expo=1.15)
def main():
    mode,*a=sys.argv[1:];w,h,sp=(270,480,16) if mode=='essai' else (int(os.environ.get('LARG','900')),int(os.environ.get('HAUT','1600')),int(os.environ.get('ECH','4')));G=monte();lumiere(NUIT);moteur(w,h,sp,mode!='essai');SOL.hide_render=CTR.hide_render=True;c=S.cycles;c.diffuse_bounces=2;c.max_bounces=3;c.glossy_bounces=1;c.transparent_max_bounces=14;c.denoising_prefilter='FAST';dos=f'{TMP}/{"essai" if mode=="essai" else "im"}';os.makedirs(dos,exist_ok=True)
    if mode=='trace':
        from bpy_extras.object_utils import world_to_camera_view as wv
        S.render.resolution_x,S.render.resolution_y=1080,1920;J={}
        for f in range(int(30*FPS),int(T*FPS)+1):scene(G,f/FPS);bpy.context.view_layer.update();o=G['mini'];J[f]=[round(q,1) for v in o.data.vertices for p in [wv(S,CAM,o.matrix_world@v.co)] for q in(p.x*1080,(1-p.y)*1920)]
        json.dump(J,open(ICI+'/../motion/scenes/case-trace.json','w'));print(len(J),J[int(T*FPS)-1]);return
    fr=[round(float(q)*FPS) for q in a[0].split(',')] if mode=='essai' else range(*([round(float(q)*FPS) for q in a[:2]] if a else [0,int(T*FPS)]));mob=[*G['porte'].values(),CAM,*G['neige'].values()]
    for f in fr:
        p=f'{dos}/{f:04d}.png'
        if mode=='rendu' and os.path.exists(p):continue
        for o in mob:o.animation_data_clear()
        cd.animation_data_clear()
        for e in(-.25,.25):scene(G,max(0,(f+e)/FPS));cle(mob,f+e);cd.keyframe_insert('lens',frame=f+e);cd.dof.keyframe_insert('focus_distance',frame=f+e)
        lineaire();scene(G,f/FPS);S.frame_set(f);t0=time.time();S.render.filepath=p+'.tmp.png';bpy.ops.render.render(write_still=True);os.replace(p+'.tmp.png',p);print(f,round(time.time()-t0,1),flush=True)
if __name__=='__main__':main()
