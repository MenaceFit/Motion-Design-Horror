"""« Les dessins de Lou » : couloir realiste, feuilles punaisees, monstre au crayon qui vit dans la 3D.
python dessins.py essai [plan:u,u] | rendu [plans]   (STUDIO_TMP, TEXT = dossier de lou-textures.mjs, LARG, HAUT, ECH)"""
from base import *
import json,time,sys,os,math
_cd=CAM.data;FPS=24;TX=os.environ['TEXT'];L_,H_=2.2,2.62
NOIR=dict(ciel=['#05070d']*4,sol=((0,0,1),'#000000',0,1),halo=('#000000',0,0),brume=('#0b1424',3.5,3.2,.55),amb=0,expo=1.5)
def image(n,cs='sRGB'):i=D.images.load(f'{TX}/{n}.png',check_existing=True);i.colorspace_settings.name=cs;return i
def matimg(n,r=.6,emit=0,alpha=True,bump=None,rep=None):
    m=D.materials.new(n);m.use_nodes=True;T=m.node_tree;N=T.nodes;l=T.links.new;p=next(q for q in N if q.type=='BSDF_PRINCIPLED');out=next(q for q in N if q.type=='OUTPUT_MATERIAL');t=N.new('ShaderNodeTexImage');t.name='im';t.image=image(n);t.extension='REPEAT' if rep else 'CLIP';uv=N.new('ShaderNodeUVMap');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(*(rep or (1,1)),1);l(uv.outputs[0],mp.inputs[0]);l(mp.outputs[0],t.inputs[0]);l(t.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=r;p.inputs['Specular IOR Level'].default_value=.35
    if emit:l(t.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=emit
    if bump:im=N.new('ShaderNodeTexImage');im.image=TEX[bump[0]][0]();c=N.new('ShaderNodeTexCoord');mq=N.new('ShaderNodeMapping');mq.inputs['Scale'].default_value=(bump[1],)*3;l(c.outputs['Object'],mq.inputs[0]);im.projection='BOX';l(mq.outputs[0],im.inputs[0]);u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump[2];u.inputs['Distance'].default_value=.004;l(im.outputs[0],u.inputs['Height']);l(u.outputs[0],p.inputs['Normal'])
    g=N.new('ShaderNodeGroup');g.node_tree=BR;l(p.outputs[0],g.inputs[0]);f=g.outputs[0]
    if alpha:tr=N.new('ShaderNodeBsdfTransparent');x=N.new('ShaderNodeMixShader');l(t.outputs[1],x.inputs[0]);l(tr.outputs[0],x.inputs[1]);l(f,x.inputs[2]);f=x.outputs[0]
    l(f,out.inputs[0]);return m
def feuille(nom,w,h,m,p,rz,ry=0,g=0,courbe=.02):
    """papier : grille souple, coins qui rebiquent. Colle au mur gauche, face +X"""
    n,k=10,14;V=[];F=[];UV=[];r=random.Random(g);c=[r.uniform(.3,1) for _ in range(4)]
    for j in range(k+1):
        for i in range(n+1):
            u,v=i/n,j/k;z=.004+courbe*(c[0]*((1-u)*(1-v))**3+c[1]*(u*(1-v))**2.5+c[2]*.35*(u*v)**4+c[3]*.12*math.sin(u*PI)*(1-v));V.append((z,(u-.5)*w,(v-.5)*h));UV.append((u,v))
    for j in range(k):
        for i in range(n):a=j*(n+1)+i;F.append((a,a+1,a+n+2,a+n+1))
    me=D.meshes.new(nom);me.from_pydata(V,[],F);q=me.uv_layers.new()
    for f in me.polygons:
        f.use_smooth=True
        for l in f.loop_indices:q.data[l].uv=UV[me.loops[l].vertex_index]
    me.materials.append(m);o=D.objects.new(nom,me);COL.objects.link(o);o.location=p;o.rotation_euler=(rz,0,0);return o
FE=[];YM=3.0
POS=[(-.33,2.13),(.02,2.16),(.36,2.12),(-.35,1.655),(-.0,1.68),(.34,1.66),(-.30,1.195),(.27,1.20)]
def decor():
    b=Bati();r=random.Random(3);bo=[mat(c,.34,'bois',.9,.5,.35,coat=.25) for c in('#6b4128','#5b3622','#744a2e')];lgr=.135
    for i in range(int(L_/lgr)+1):
        y=-1-r.random()*1.5
        while y<13:
            q=1.3+r.random()*1.1;b.box(lgr-.004,q-.004,.04,bo[r.randrange(3)],(-L_/2+(i+.5)*lgr,y+q/2,-.02+r.uniform(-.0015,.0015)),b=.004,v=.12);y+=q
    # tapis
    b.box(.98,9.4,.016,mat('#7c1f22',.95,'maille',1.2,.8,.4,sheen=.4),(.05,5.4,.008),b=.006);
    for s in(-1,1):b.box(.05,9.4,.018,mat('#c79a4a',.9,'maille',1.2,.6),(.05+s*.42,5.4,.009),b=.004)
    BL=mat('#d9d2c0',.5,'enduit',1.4,.22,.14,coat=.12);PL_=mat('#b9b3a6',.9,'enduit',.7,.4)
    b.box(L_+.4,15,.1,PL_,(0,6,H_+.05),v=0)
    for s in(-1,1):
        x=s*(L_/2);b.box(.05,14.5,.17,BL,(x-s*.02,6,.085),b=.012);b.box(.05,14.5,.05,BL,(x-s*.02,6,.93),b=.014);b.box(.03,14.5,.76,BL,(x-s*.005,6,.53),b=.003,v=0);b.box(.09,14.5,.09,BL,(x-s*.03,6,H_-.045),b=.03)
        for i in range(17):
            y=-.7+i*.82
            for q,w,h in((0,.62,.02),(.0,.62,.02)):pass
            for dz in(-.29,.29):b.box(.02,.62,.022,BL,(x-s*.026,y,.53+dz),b=.008)
            for dy in(-.3,.3):b.box(.02,.022,.58,BL,(x-s*.026,y+dy,.53),b=.008)
    def porte(x,y,s,ouv=0,c='#cfc7b4'):
        # porte dans un mur lateral (s) ; chambranle, panneaux, poignee
        m=mat(c,.42,'bois',1.1,.2,.12,coat=.2)
        with b.pousse((x,y,0),(0,0,-s*PI/2)):
            for q in(-1,1):b.box(.11,.10,2.12,BL,(q*.47,-.02,1.06),b=.016)
            b.box(1.1,.11,.12,BL,(0,-.025,2.14),b=.016);b.box(.86,.05,2.06,m,(0,.01,1.04),b=.01)
            for z,h in((1.52,.82),(.5,.68)):
                for q in(-1,1):
                    b.box(.30,.02,h,m,(q*.2,-.02,z),b=.012);b.box(.22,.02,h-.09,mat('#b9b09b',.45,'bois',1.1,.2),(q*.2,-.03,z),b=.01)
            b.met(sph(.032,16),mat('#c9a050',.22,met=1),(.36,-.075,1.0));b.met(cyl(.03,.03,.02,16),mat('#c9a050',.22,met=1),(.36,-.03,1.0),(PI/2,0,0))
    porte(L_/2,2.7,1);porte(L_/2,7.1,1);porte(-L_/2,8.0,-1)
    # mur du fond et porte entrouverte
    b.box(.62,.1,H_,PL_,(-.79,11.4,H_/2),v=0);b.box(.62,.1,H_,PL_,(.79,11.4,H_/2),v=0);b.box(1.,.1,.5,PL_,(0,11.4,H_-.2),v=0)
    for q in(-1,1):b.box(.1,.16,2.14,BL,(q*.5,11.34,1.07),b=.014)
    b.box(1.12,.17,.12,BL,(0,11.34,2.17),b=.014)
    with b.pousse((-.45,11.42,0),(0,0,.95)):
        m=mat('#c9c1ad',.42,'bois',1.1,.2,.12);b.box(.88,.045,2.05,m,(.44,0,1.03),b=.01)
        for z,h in((1.52,.82),(.5,.68)):
            for q in(.24,.64):b.box(.3,.02,h,m,(q,-.03,z),b=.012)
    b.box(3,3,.05,mat('#6b4128',.5),(0,13,-.03));b.box(3,.1,3,mat('#c8794a',.9),(0,14.2,1.5));b.box(.1,3,3,mat('#c8794a',.9),(-1.5,12.9,1.5));b.box(.1,3,3,mat('#c8794a',.9),(1.5,12.9,1.5))
    # cadres a droite, console et lampe eteinte
    for i,(y,z,w,h,c) in enumerate([(4.1,1.72,.34,.44,'#2b1a12'),(4.62,1.6,.26,.32,'#a5803c'),(5.2,1.75,.42,.32,'#2b1a12'),(5.9,1.66,.28,.38,'#a5803c'),(8.6,1.7,.4,.5,'#2b1a12')]):
        with b.pousse((L_/2-.02,y,z),(r.uniform(-.05,.05),0,0)):b.box(.035,w,h,mat(c,.35,'bois',1.5,.2,coat=.3),b=.008);b.box(.03,w-.07,h-.07,mat('#d7cfbd',.8),(-.008,0,0),b=.002);b.box(.03,w-.15,h-.15,mat(['#3a4650','#5a4636','#46503e'][i%3],.25),(-.011,0,0),b=.002)
    w=mat('#4a2a1a',.35,'bois',1.,.3,.2,coat=.35)
    with b.pousse((L_/2-.2,4.75,0)):
        b.box(.32,1.0,.035,w,(0,0,.78),b=.01);b.box(.28,.92,.1,w,(0,0,.71),b=.006)
        for q in(-1,1):
            for e in(-1,1):b.met(lathe([(.0,0),(.018,0),(.02,.1),(.03,.3),(.02,.36),(.028,.62),(.0,.66)],14),w,(e*.11,q*.42,0))
        b.met(lathe([(0,0),(.075,0),(.08,.02),(.03,.06),(.05,.16),(.02,.27),(0,.27)],22),mat('#d7e0dc',.2,coat=.6),(0,.22,.80));b.met(lathe([(.13,.25),(.075,.45),(.072,.45),(.127,.25)],26),mat('#d8c7a0',.9,'toile',2),(0,.22,.80))
        b.met(lathe([(0,0),(.05,0),(.06,.05),(.035,.13),(.04,.17),(.036,.17),(.03,.13),(0,.02)],20),mat('#6f8f9a',.25,coat=.5),(0,-.25,.80))
        for i in range(6):a=i*1.05;b.met(tube(courbe((0,-.25,.95),(.04*math.cos(a),-.25+.04*math.sin(a),1.08),(.11*math.cos(a),-.25+.11*math.sin(a),1.13+.03*(i%3)),n=5),.0028,5),mat('#5a5a3a',.8));b.met(sph(.022,8,(1,1,.7)),mat('#8a3a3a',.9),(.11*math.cos(a),-.25+.11*math.sin(a),1.13+.03*(i%3)))
    # jouets
    b.met(sph(.11,28),mat('#c8372e',.3,coat=.5),(-.62,5.3,.11));b.met(sph(.1115,28,(1,1,.16)),mat('#f1e4c4',.3,coat=.5),(-.62,5.3,.11),(.5,.3,0))
    for i,(x,y,z,c,a) in enumerate([(-.78,3.95,.035,'#d9a93a',.3),(-.70,3.98,.035,'#3a6ab0',.8),(-.745,3.965,.105,'#c8443a',.1),(-.55,4.12,.035,'#4a9a5a',1.2)]):b.box(.07,.07,.07,mat(c,.45,'bois',3,.15),(x,y,z),(0,0,a),.006)
    for i in range(11):a=r.random()*6;b.met(cyl(.0055,.0055,.085,10,.001),mat(['#d3231c','#f3b81f','#2f62c4','#17131a','#3d9a4a','#ef7d22'][i%6],.45),(-.86+r.uniform(-.1,.32),YM+r.uniform(-.55,.6),.007),(PI/2,0,a))
    ou=mat('#8a5a34',.95,'grain',5,.9,.3,sheen=.6)
    with b.pousse((-.86,6.4,0),(0,0,1.)):
        for p,q,e in(((0,0,.13),.12,(1,.85,1.1)),((0,-.02,.32),.095,(1,.95,.95)),((-.08,0,.4),.036,(1,.6,1)),((.08,0,.4),.036,(1,.6,1)),((-.12,-.05,.18),.05,(.8,.8,1.5)),((.12,-.05,.18),.05,(.8,.8,1.5)),((-.08,-.14,.05),.055,(.9,1.5,.9)),((.08,-.14,.05),.055,(.9,1.5,.9))):b.met(sph(q,18,e),ou,p)
        b.met(sph(.04,14,(1,.8,.75)),mat('#c49a6a',.9),(0,-.105,.3))
        for q in(-1,1):b.met(sph(.012,10),mat('#0c0a0a',.1,coat=.8),(q*.036,-.1,.35))
    # suspensions
    for y in LY:
        b.met(cyl(.05,.05,.025,20),mat('#9a7a3a',.3,met=1),(0,y,H_-.015));b.met(cyl(.005,.005,.3,8),mat('#1a1512',.5),(0,y,H_-.16));b.met(lathe([(.035,.0),(.07,-.02),(.15,-.13),(.146,-.13),(.066,-.026),(.035,-.01)],30),mat('#e9dcb8',.4,emit=0,coat=.3),(0,y,H_-.30))
    ob=[b.fin('couloir')]
    for s in(-1,1):
        me=D.meshes.new('pp');x=s*L_/2;me.from_pydata([(x,-1.5,.92),(x,12,.92),(x,12,H_),(x,-1.5,H_)],[],[(0,1,2,3)]);u=me.uv_layers.new()
        for i,q in enumerate([(0,0),(13.5/1.1,0),(13.5/1.1,1.7/1.1),(0,1.7/1.1)]):u.data[i].uv=q
        me.materials.append(PP);o=D.objects.new('pp',me);COL.objects.link(o)
    for i,(y,z) in enumerate(POS):
        FE.append(feuille(f'f{i}',.285,.4275,matimg(f'feuille{i}',.75,alpha=False),(-L_/2+.001,YM+y,z),r.uniform(-.045,.045) if i<7 else .13,g=i,courbe=.035 if i<7 else .07))
    q=Bati();sc=[mat(c,.6,alpha=None) for c in('#d8c98a','#8fb7c4','#d99aa8')]
    for i,(y,z) in enumerate(POS):
        if i<7:q.box(.002,.07,.022,sc[i%3],(-L_/2+.009,YM+y,z+.205),(r.uniform(-.2,.2),0,0),b=.0005)
        else:q.box(.002,.06,.022,sc[1],(-L_/2+.009,YM+y-.09,z+.2),(.7,0,0),b=.0005)
    q.fin('scotch')
LY=(3.4,6.3,9.2);PP=None
def spot(c,f,a,r=.03):l=D.lights.new('s','SPOT');l.color=lin(c);l.energy=f;l.spot_size=math.radians(a);l.spot_blend=.45;l.shadow_soft_size=r;o=D.objects.new('s',l);COL.objects.link(o);return o
def tel():
    b=Bati();b.met(boite(.078,.0085,.162,.0042,3),mat('#15161a',.25,met=.6,coat=.5));e=b.fin('tel');m=matimg('ecran0',.15,2.2,alpha=False);p=plan('ec',.0715,.1505,m,e,(0,-.00445,0));
    # main : paume derriere, pouce devant, quatre doigts
    k=Bati();pe=mat('#d9a182',.55,'grain',6,.18,.1,sss=.25);mn=mat('#c98a76',.4)
    g=[tube(courbe((.075,.02,-.135),(.052,.004,-.075),(.028,-.016,-.040),n=8),np.interp(np.linspace(0,1,17),[0,.3,.8,1],[.017,.014,.0115,.008]),14)]
    for i in range(4):z=.028-i*.0245;g.append(tube(courbe((.045,.025,z-.02),(-.02,.022,z-.004),(-.052,.004,z),(-.0415,-.0085,z+.002),n=6) if False else courbe((.05,.026,z-.022),(-.03,.030,z-.004),(-.045,-.006,z),n=9),np.interp(np.linspace(0,1,19),[0,.8,1],[.0125,.0098,.0068]),12))
    g.append(sph(.05,20,(.9,.42,1.35)));V,N_,F=sculpte([(np.array(q[0])+([0,0,0] if i<5 else [.038,.035,-.085]),*q[1:]) for i,q in enumerate(g)],.0032,3);k.met((V,N_,F),pe,v=0);k.met(tube([(.045,.034,-.11),(.10,.06,-.33)],[.032,.045],20),pe,v=0);k.met(tube([(.066,.045,-.2),(.12,.07,-.42)],[.052,.066],24),mat('#31425e',.9,'maille',3,.8,.3),v=0);h=k.fin('main',e);return e,m
def tisse():
    global PP;PP=matimg('papierpeint',.72,alpha=False,bump=('toile',2.,.35),rep=(1,1));decor()
    ML=matimg('debout0',.55,.42);H=2.3;mo=plan('long',H*1200/1500,H*1650/1500,ML);mo.visible_shadow=True;MM=matimg('main0',.6,0);mi=plan('mi',.62,.62*700/1100,MM);mi.visible_shadow=True;MV=matimg('visage0',.55,.12);vi=plan('vi',1.02,1.02,MV);vi.visible_shadow=True
    te,mt=tel();FL=spot('#ffeccb',34,44);LA=[lampe('#ffb768',26,(0,y,H_-.42),.05) for y in LY];AM=[];
    for y in LY:
        b=Bati();b.met(sph(.042,16),lum('#ffce8a',14,True));AM.append(b.fin('amp'));AM[-1].location=(0,y,H_-.41)
    PF=D.lights.new('fond','AREA');PF.size=1.6;PF.energy=60;PF.color=lin('#ff5a2a');o=D.objects.new('fond',PF);COL.objects.link(o);o.location=(0,13.6,1.6);o.rotation_euler=(-PI/2,0,0);BL_=lampe('#6a96e8',5,(.7,-.3,2.2),.6);BL2=lampe('#4a76c8',2.0,(-.6,7.8,2.3),.5);CJ=lampe('#8fb4ff',0,(0,0,2.4),.2);CJ2=lampe('#ff6a3a',0,(0,0,1),.2);TE=lampe('#9fc0ff',0,(0,0,0),.05);TE.data.specular_factor=0;CJ.data.specular_factor=CJ2.data.specular_factor=.15;IM={};[setattr(m.node_tree.nodes[next(q.name for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED')].inputs['Specular IOR Level'],'default_value',.08) for m in(ML,MM,MV)]
    def met(m,n,f,pas=3):m.node_tree.nodes['im'].image=image(f'{n}{(f//pas*7+f//pas//4)%4}')
    def long(n,f,x,y,z=0,h=1.,rz=0):met(ML,n,f);mo.location=(x,y,z+H*1650/1500*h/2-H*50/1500*h);mo.rotation_euler=(PI/2,0,rz);mo.scale=(h,h,h);voir(mo,1);CJ.location=(x-.75,y-.55,2.35);CJ.data.energy=7;CJ2.location=(x+.8,y-.35,.5);CJ2.data.energy=3
    def rien():
        for q in(mo,mi,vi,te):voir(q,0)
        for l,a in zip(LA,AM):l.data.energy=0;voir(a,0)
        CJ.data.energy=CJ2.data.energy=FL.data.energy=0;FL.data.spot_size=math.radians(44);TE.data.energy=0;BL_.data.energy=5;BL2.data.energy=6;PF.energy=110
    def allume(i,k=1):LA[i].data.energy=26*k;voir(AM[i],k>.25)
    def torche(cible,e=34,a=44,d=(.16,-.10)):
        p=CAM.matrix_basis@Vector((d[0],d[1],0));FL.location=p;FL.rotation_euler=(p-Vector(cible)).to_track_quat('Z','Y').to_euler();FL.data.energy=e;FL.data.spot_size=math.radians(a)
    return locals()
G={}
def feu(i):y,z=POS[i];return Vector((-L_/2,YM+y,z))
def maj():CAM.matrix_basis=Matrix.LocRotScale(CAM.location,CAM.rotation_euler,None)
from mathutils import Matrix
# ---------------- plans : (nom, debut, fin, animation(u,t local,t,f))
def p1(u,t,T,f):
    g=G;g['rien']();cadre((.12*math.sin(t*1.1),mix(-.6,.9,u),1.42+.012*math.sin(t*7)),(0,9,mix(1.18,1.26,u)),56,.01,f=4,net=7.,t=t,tremble=.35);g['allume'](0,.85 if f%31 not in(3,4,9) else .35);g['allume'](1,.5);g['long']('guette',f,mix(.62,.40,ss(.1,.8,u)),8.1,rz=0)
def p2(u,t,T,f):
    g=G;g['rien']();c=feu(1);e=ss(.62,1,u)**1.6;cadre((mix(.86,-.52,e),mix(YM+.10,c.y,e),mix(1.56,c.z,e)),(-L_/2,mix(YM-.02,c.y,ss(.45,.9,u)),mix(1.70,c.z,ss(.45,.9,u))),64,0,f=5,t=t,tremble=mix(.4,.05,e));maj();a=ss(0,.5,u);b=ss(.45,.85,u);q=Vector((-L_/2,mix(mix(YM+.5,YM-.12,a),c.y,b),mix(mix(2.1,1.72,a),c.z,b)));g['torche'](q,mix(30,13,e),mix(46,60,e));g['allume'](0,.12)
def p3(u,t,T,f):
    g=G;g['rien']();cadre((.05*math.sin(t*1.3),.35-.25*u,1.45),(0,9,1.22),56,.012,f=4,net=5,t=t,tremble=.4 if t<2.9 else 1.3)
    k=[t<.75 or .82<t<.87,t<1.75 or 1.83<t<1.88,t<2.75 or 2.81<t<2.86]
    for i in range(3):
        if k[2-i]:g['allume'](i,.9)
    y=9.6 if t<.8 else 7.1 if t<1.8 else 4.7 if t<2.8 else 1.95
    g['long']('debout' if t<1.8 else 'avance',f,.12 if t<2.8 else .05,y,h=1 if t<2.8 else 1.04);PF_=g['PF'];PF_.energy=60 if t<1.8 else 25
    if t>3.02:maj();g['torche']((.05,2.4,1.75),16*(1 if f%7 not in(2,3) else .25),52);secoue(t,3.02,.05)
def p4(u,t,T,f):
    g=G;g['rien']();s=t/.36-.4;i=int(min(6,max(0,math.floor(s))));j=min(6,i+1);e=ss(.55,1,s-math.floor(s)) if s>0 else 0;c=feu(i).lerp(feu(j),e);d=1-ss(2.75,3.3,t)*.0
    cadre((.42,mix(YM,c.y,.55),mix(1.62,c.z,.62)),(-L_/2,mix(YM,c.y,.72),mix(1.62,c.z,.80)),52,0,f=5,t=t,tremble=.5);maj();g['torche'](c,22,27);g['allume'](0,.05)
def p5(u,t,T,f):
    g=G;g['rien']();cadre((0,.1,1.45),(0,6,1.40),46,0,f=2.8,net=.30,t=t,tremble=.3);te=g['te'];voir(te,1);te.location=(.027+.004*math.sin(t*2),.405,1.428+.006*math.sin(t*2.6)-.12*(1-outC(t/.35)));te.rotation_euler=(-.10,.03,.04);e=0 if t<.35 else 1 if t<.8 else 2 if t<1.55 and f%10<5 else 3 if t<1.55 else 4;g['mt'].node_tree.nodes['im'].image=image(f'ecran{e}');g['TE'].data.energy=.05;g['TE'].location=(-.10,.40,1.30);g['allume'](1,.35);g['long']('debout',f,-.62 if t<2.2 else -.62,6.6 if t<2.2 else 3.6)
def p6(u,t,T,f):
    g=G;g['rien']();c=feu(7);a=ss(0,.42,u);e=ss(.55,1,u)**1.4;cadre((mix(.62,-.50,e),mix(YM,c.y,mix(a*.5,1,e)),mix(1.66,c.z,mix(a*.5,1,e))),(-L_/2,mix(YM,c.y,a),mix(1.66,c.z,a)),56,mix(0,-.10,e),f=5,t=t,tremble=mix(.6,.05,e));maj();g['torche'](feu(4).lerp(c,a),mix(26,12,e),mix(32,60,e))
def p7(u,t,T,f):
    g=G;g['rien']();cadre((mix(.40,.30,u),YM-.05,1.62),(-L_/2,YM-.06,1.56),54,-.015,f=5,t=t,tremble=.7);maj();g['torche']((-L_/2,YM-.05,1.60),24*(1 if f%17 not in(5,6) else .4),44);k=outC(ss(.12,.75,u));mi=g['mi'];voir(mi,1);g['met'](g['MM'],'main',f);mi.rotation_euler=(PI/2,0,PI/2);mi.location=(-.28,YM+mix(.62,.115,k),1.60+.01*math.sin(t*5));g['BL_'].data.energy=1.
def p8(u,t,T,f):
    g=G;g['rien']();w=outC(t/.24);a=mix(-PI/2,PI/2-.02,w);cadre((-.15,YM,1.42),(-.15+math.sin(a),YM+math.cos(a)*(1 if w<1 else 1),1.42+.02*w),mix(54,60,w),.12*(1-w)+.05,f=4,net=mix(1,.62,w),t=t,tremble=1.5);maj();vi=g['vi'];voir(vi,1);g['met'](g['MV'],'visage',f,2);vi.rotation_euler=(PI/2,0,-PI/2);vi.location=(mix(.62,.46,ss(.24,.9,t)),YM,1.45);vi.scale=(.80,)*3;d=CAM.matrix_basis.to_quaternion()@Vector((0,0,-1));g['torche'](CAM.location+d,7,75,(.12,-.14));secoue(t,.22,.03)
PLANS=[('p1',0,3.25,p1),('p2',3.25,6.25,p2),('p3',10.25,14.25,p3),('p4',20,23.25,p4),('p5',23.25,26.75,p5),('p6',26.75,29.75,p6),('p7',33.25,37.25,p7),('p8',37.25,38.5,p8)]
def main():
    global G;mode,*a=sys.argv[1:];w,h,sp=(270,480,16) if mode=='essai' else (int(os.environ.get('LARG','720')),int(os.environ.get('HAUT','1280')),int(os.environ.get('ECH','12')));G=tisse();lumiere(NOIR);moteur(w,h,sp,mode!='essai');SOL.hide_render=CTR.hide_render=True;S.cycles.diffuse_bounces=2;S.cycles.max_bounces=3;S.cycles.glossy_bounces=1;S.cycles.denoising_prefilter='FAST';objs=[G[k] for k in('mo','mi','vi','te','FL')]+[CAM];dos=f'{TMP}/{"essai" if mode=="essai" else "im"}';os.makedirs(dos,exist_ok=True);pr=mode=='trace';J={}
    for nom,ta,tb,an in PLANS:
        if a and mode!='essai' and nom not in a:continue
        f0,f1=round(ta*FPS),round(tb*FPS);U=lambda f:(f/FPS-ta)/(tb-ta);fr=list(range(f0,f1))
        if mode=='essai':
            us=[.55] if not a else [float(x) for q in a if q.startswith(nom+':') for x in q.split(':')[1].split(',')];fr=[round(f0+u*(f1-1-f0)) for u in us]
        elif mode=='rendu':
            if all(os.path.exists(f'{dos}/{f:04d}.png') for f in fr):continue
            for o in objs:o.animation_data_clear()
            _cd.animation_data_clear()
            for f in range(f0,f1):an(U(f),f/FPS-ta,f/FPS,f);cle(objs,f);_cd.keyframe_insert('lens',frame=f);_cd.dof.keyframe_insert('focus_distance',frame=f)
            lineaire()
        for f in fr:
            p=f'{dos}/{nom}_{f:04d}.png' if mode=='essai' else f'{dos}/{f:04d}.png'
            if mode=='rendu' and os.path.exists(p):continue
            S.frame_set(f);an(U(f),f/FPS-ta,f/FPS,f)
            if mode=='trace':
                from bpy_extras.object_utils import world_to_camera_view as wv
                S.render.resolution_x,S.render.resolution_y=1080,1920;bpy.context.view_layer.update();J[f]=[[round(c,1) for q in[wv(S,CAM,o.matrix_world@Vector(v)) ] for c in(q.x*1080,(1-q.y)*1920)] for o in FE for v in((0.01,0,0),(0.01,-.14,.21))];continue
            t=time.time();S.render.filepath=p+'.tmp.png';bpy.ops.render.render(write_still=True);os.replace(p+'.tmp.png',p);print(nom,f,round(time.time()-t,1),flush=True)
    if mode=='trace':json.dump(J,open(ICI+'/../motion/scenes/lou-trace.json','w'));print('trace',len(J))
if __name__=='__main__':main()
