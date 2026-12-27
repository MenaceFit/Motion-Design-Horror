"""« Sans aiguilles ». python aiguille.py essai plan[:u,u] ... | rendu [plans]   (STUDIO_TMP, LARG, HAUT, ECH, FILS, LEVRES=levres.npy, SENS=-1 pour partir de la fin)"""
from horloge_ville import *
from planches import VL,VH
from aiguille_texte import *
from chut import chemin,eclaire
import json,time
from colosse import _cd
PLANS_={};FX={}
def plan_(nom,L,gr,hs='G',plus=()):
    def deco(f):PLANS_[nom]=dict(nom=nom,L=L,gr=gr,hs=hs,plus=plus,f=f);return f
    return deco
VIE=dict(ciel=['#ffe2ae','#f3c08a','#8fb6cc','#4a82b8'],sol=((-.52,-.62,.62),'#ffd190',5.6,.7),halo=('#ffe0a8',.25,.3),brume=('#f0cfa0',45,.30,.70),amb=.72,expo=.12)
FIG=dict(ciel=['#c4ece4','#74bcc4','#3a83a4','#235a86'],sol=((-.50,-.62,.62),'#ffe3b4',3.9,1),halo=('#ffe9c0',.12,.2),brume=('#86c0c4',45,.38,.78),amb=.80,expo=.16)
HAU=dict(ciel=['#f6d8a8','#9fc4c4','#4f8fb0','#285a90'],sol=((-.55,-.60,.50),'#ffd79c',4.4,1),halo=('#ffe0a8',.3,.4),brume=('#a8c8c4',60,.20,.70),amb=.62,expo=.10)
COMB=dict(ciel=['#ff9a5a','#8a5a78','#34508a','#12204c'],sol=((-.80,-.36,.34),'#ffb060',3.0,1),halo=('#ffcf80',.4,.5),brume=('#6a6488',60,.20,.70),amb=.50,expo=.08)
FINA=dict(ciel=['#ffc06a','#e07a4c','#7a4a7c','#2a2a5c'],sol=((-.62,-.55,.42),'#ffb468',4.8,1),halo=('#ffcf80',.4,.5),brume=('#b87a68',60,.20,.70),amb=.58,expo=.16)
ROU=dict(ciel=['#ff9a4a','#c03a44','#5a1c50','#170c2c'],sol=((-.70,-.45,.26),'#ff8a48',3.6,1),halo=('#ff9a50',.5,.6),brume=('#8a3040',60,.22,.72),amb=.55,expo=.20)
PL=('place','tour','cadran','verre','nues_haut');HT=('tour','cadran','verre','corniche','nues','nues_haut');HE=('tour','cadran','oeil','corniche','nues','nues_haut');DE=('corniche','garde','nues','nues_haut','ville')
LEV=np.load(os.environ['LEVRES']) if 'LEVRES' in os.environ else np.zeros(4000)
bo=lambda t:float(LEV[min(len(LEV)-1,max(0,round(t*FPS)))])
def dit(t,ferme='plat',ouv='ouvert',**k):
    """bouche calee sur la voix"""
    b=bo(t);return dict(bouche=ouv if b>.10 else ferme,bo=min(1,.12+b*.85),**k)
cl=lambda t,g=0:1 if (t+g)%2.9>.10 else .04
FOULE_=[(0,'marche'),(1,'mange'),(3,'porte'),(5,'cause'),(6,'marche'),(7,'marche'),(4,'salue'),(6,'cause'),(3,'marche'),(5,'marche'),(1,'marche'),(7,'cause'),(2,'salue'),(0,'cause'),(4,'marche'),(3,'cause'),(5,'porte'),(2,'marche'),(2,'mange'),(4,'cause'),(1,'cause')]+[(g,'flotte') for g in(4,1,7,5,2,6)]
W0=np.array([260.,-260.,0.])                                                                      # le mur aux batons
def monde():
    global G,J,A,T,W_,VIL,PIG,EPEE,CRO,MV,COL_,ARC,ETI,ROUE,POU,KEY,RIM,DIAL,DIAL2,ANIM,ACT,JAM
    CHEV['J']='#7a3a1c';mm=('repos','ouvert','index','prise');G=Heros2('G','livreur','#e9b48e',vis=VL,mains=mm);J=Heros2('J','horlogere','#e2a884',vis={**VH,'sourc':'#5a2c18'},mains=mm,taille=.94);A=Heros2('A','horlogere','#d9a07c',vis={**VH,'ride':.55},mains=mm,taille=.94);T=Trotteuse()
    MV=vide('mv');b=Bati();montre_geo(b,.36,None);b.met(tube(courbe((0,.0,.52),(.25,.1,.75),(.5,.3,.7),(.8,.5,.9),n=8),.012,6),LA(),v=0);b.fin('mv_m',MV)
    CRO=vide('cro');b=Bati();b.met(croissant(.42),mat('#c9803a',.5,'grain',4,.5,.35,coat=.25),v=0);b.fin('cro_m',CRO)
    EPEE=vide('EPEE');b=Bati();aiguille_geo(b,2.35,.115);b.fin('ep_m',EPEE)
    COL_=vide('col');b=Bati();R=random.Random(3);z=0
    for i,(w,h) in enumerate(((.95,.42),(.80,.34),(.86,.46),(.60,.30),(.70,.38),(.42,.30),(.34,.26))):c=(R.uniform(-.07,.07),R.uniform(-.05,.05));a=R.uniform(-.25,.25);b.box(w,w*.8,h,mat(['#c99a62','#b8864e','#d8b27a'][i%3],.8,'enduit',1.4,.2,.12),(*c,z+h/2),(0,0,a),.015,v=.08);[b.box(q[0],q[1],q[2],mat(['#c23b30','#2f7f78','#e8d2a0'][i%3],.6),(*c,z+h/2),(0,0,a),.004) for q in((.05,w*.8+.012,h+.012),(w+.012,.05,h+.012))];z+=h
    b.fin('col_m',COL_)
    M={(g,q):passant(g,q) for g,q in FOULE_};PI_=[range_(pigeon(g,w),'pig%d'%i) for i,(g,w) in enumerate(((0,.9),(1,-.5),(2,.3),(0,-.9),(1,.6),(2,-.1)))];W_=monde_decor()
    # ---- foule : (corps, visage, p, rz, genre, vitesse)
    VIL=[];R=random.Random(9)
    def hab(g,pose,x,y,rz,k=.34,z=0,gr='foule'):
        with groupe(gr):o=[inst(me,(x,y,z),rz,k) for me in M[g,pose]]
        VIL.append((o,np.array([x,y,z],float),rz,pose,g))
    for g,pose,x,y,rz in((0,'marche',3.0,-1.5,1.2),(1,'mange',5.6,.8,.5),(3,'porte',-3.0,1.0,-1.1),(5,'cause',-6.4,-2.0,.8),(6,'marche',-5.2,-3.6,-1.9),(7,'marche',7.4,-3.2,-1.4),(0,'marche',-1.2,4.4,.2),(4,'salue',2.0,5.0,-.3),(6,'cause',9.4,1.6,-1.0),(3,'marche',-8.0,3.0,2.0),(5,'marche',5.2,8.0,1.8),(1,'marche',-3.6,10.5,3.0),(7,'cause',1.2,11.5,2.4),(2,'salue',-9.5,-7.0,.6),(0,'cause',9.8,-8.5,-.8),(4,'marche',-6.5,-9.5,1.4),(6,'marche',6.8,-11,-2.2),(3,'cause',0.0,16,.4),(5,'porte',11.4,6.4,-1.4),(1,'marche',2.6,21,.1),(7,'marche',-2.2,26,2.9),(2,'marche',1.0,33,.0),(4,'marche',-11.5,1.6,-.7)):hab(g,pose,x,y,rz)
    hab(2,'mange',.62,-5.0,-.22,gr='gourmand');hab(4,'salue',1.05,-5.4,.15,gr='salueur')
    for i,(g,pose) in enumerate(((0,'marche'),(4,'cause'),(6,'marche'),(3,'cause'),(5,'marche'),(1,'cause'))):hab(g,pose,-3.4+i*1.42,-6.9+.15*(i%2),.10*(-1)**i,gr='rang')
    for i,(x,y,z) in enumerate(((-2.7,-1.6,1.2),(2.9,-.6,1.9),(-1.1,2.2,3.7),(4.6,3.2,4.8),(-5.0,3.0,5.6),(1.4,6.2,7.4))):hab((4,1,7,5,2,6)[i],'flotte',x,y,(.4,-.3,.1,-.5,.6,0)[i],z=z,gr='mages')
    with groupe('dame'):me=M[4,'flotte'];DAM=[inst(q,(0,0,0),0,.34) for q in me]
    W_['dame']=DAM;PIG=[]
    for i in range(34):
        x,y,z=R.uniform(-8,8),R.uniform(-10,14),R.uniform(1.6,8.5)
        if math.hypot(x,y+6)<2.2 and z<3.4:z+=3
        rz=R.uniform(-3,3)
        with groupe('foule'):o=inst(PI_[i%6],(x,y,z),rz,1.);o.rotation_euler=(R.uniform(-.4,.3),R.uniform(-.4,.4),rz)
        PIG.append((o,np.array([x,y,z]),rz))
    with groupe('marches'):
        for i,p in enumerate(MAR):o=inst(PI_[i%6],tuple(p),1.2+.5*math.sin(i*2),1.55);o.rotation_euler=(.1*math.sin(i),.12*math.cos(i*2),o.rotation_euler[2])
        for i in range(26):o=inst(PI_[i%6],(R.uniform(-16,16),YF-R.uniform(12,34),R.uniform(74,116)),R.uniform(-3,3),1.5)
    with groupe('mur'):
        b=Bati();b.box(16,.6,9,mat('#8f7a66',.85,'brique',.55,.8,.22),tuple(W0+[0,1.0,4.5]),v=0);paves(b,W0[0]-8,W0[0]+8,W0[1]-9,W0[1]+.8,.42,mat('#9c948a',.62,'grain',1.3,.35,.3,coat=.15),.07,4);b.box(18,14,.1,mat('#5f5850',.9),tuple(W0+[0,-4,-.06]),v=0);Cr=mat('#f4f0e2',.9,'grain',6,.4,.3,emit=.10)
        for i in range(17):
            for j in range(15):
                x=-7.4+i*.90+R.uniform(-.05,.05);z=.42+j*.50+R.uniform(-.04,.04)
                for k in range(4):b.met(boite(.034,.02,.30+R.uniform(-.04,.04),.008,1),Cr,tuple(W0+[x+k*.12,.695,z]),(0,R.uniform(-.09,.09),0),v=.1)
                b.met(boite(.60,.02,.032,.008,1),Cr,tuple(W0+[x+.18,.69,z]),(0,-.45+R.uniform(-.08,.08),0),v=.1)
        lanterne(b,tuple(W0+[-2.4,.3,3.0]),1,1.4);[b.box(w,w*.85,h,mat(c,.8,'enduit',1.4,.2,.12),tuple(W0+[x,y,z+h/2]),(0,0,a),.02) or b.box(w*1.02,.07,h*1.02,mat('#c23b30',.6),tuple(W0+[x,y,z+h/2]),(0,0,a),.004) for x,y,z,w,h,a,c in((.0,.0,0,1.15,.72,.1,'#c99a62'),(1.15,.2,0,.8,.6,-.2,'#b8864e'),(1.1,.15,.6,.6,.42,.3,'#d8b27a'),(-1.2,.25,0,.7,.5,.2,'#d8b27a'))];b.fin('mur_b')
    # ---- effets
    ARC=[];go=lum('#ff7a00',2.2)
    for i in range(3):
        o=vide('arc%d'%i);b=Bati();b.met(arc_geo(2.5,2.5,.30),go,v=0);V,N,F=arc_geo(2.5,2.3,.10);b.met((V+[0,-.03,0],N,F),lum('#ffe6a0',5),v=0);b.fin('arc_m',o);ARC.append(o)
    from base import mat as _m;N2=[me.copy() for me in W_['N']];mp=mat('#c9b08e',1.,None,sheen=.6);[(me.materials.clear(),me.materials.append(mp)) for me in N2];b=Bati();b.met(sph(.03,6,(.5,.5,4)),lum('#ff9a1c',4),v=0);e=range_(b,'eti');ETI=[inst(e,(0,0,-300),0,1.) for _ in range(44)];gs=[]
    for i,(r,n) in enumerate(((.42,16),(.26,12),(.6,20),(.18,10))):b=Bati();[b.met(g,LA() if i%2==0 else mat('#6d6a72',.35,'grain',1.5,.4,.3,met=1),v=0) for g in engrenage(r,.1,n,.6,4)];gs.append(range_(b,'rou%d'%i))
    b=Bati();aiguille_geo(b,2.0,.10);gs.append(range_(b,'rou_l'));b=Bati();montre_geo(b,.24,(3,20),1.);gs.append(range_(b,'rou_m'));ROUE=[inst(gs[i%6 if i%6<4 or i<36 else i%4],(0,0,-300),0,1.) for i in range(72)];POU=[inst(N2[i%4],(0,0,-300),i,.05) for i in range(12)]
    KEY,RIM,DIAL,DIAL2=[(lambda l,o:(setattr(o,'visible_camera',False),COL.objects.link(o),o)[2])(l:=D.lights.new(n,'AREA'),D.objects.new(n,l)) for n in('KEY','RIM','DIAL','DIAL2')]
    ACT=[*T.obj,MV,CRO,EPEE,COL_,*ARC,*ETI,*ROUE,*POU,W_['globe'],*W_['pau'],*W_['AIG'],W_['porte'],*W_['dame'],CAM,KEY,RIM,DIAL,DIAL2]
    # nettoie : tout objet doit appartenir a un groupe ou etre un acteur
MAR=[np.array([-7.5+11.5*u+1.0*math.sin(i*1.9),YF-27+18.5*u,86+ (ZL-86-.8)*u]) for i,u in enumerate(np.linspace(0,1,24))]
LOIN=(0,0,-300)
def neutre(p):
    for o in(MV,CRO,EPEE,COL_,*ARC,*ETI,*ROUE,*POU):o.location=LOIN;o.scale=(1,)*3
    for o in W_['dame']:o.location=LOIN
    for h in(G,J,A):h.root.rotation_mode='XYZ';h.pose(LOIN,0,0);h.mine();[h.tenir(i,'repos') for i in(0,1)]
    G.cas.rotation_euler=(0,0,0);T.pose((0,0,-300),0,0,0,0,0,[(x,y,-303) for x,y in((-3,-1),(-3,0),(-2,2),(3,-1),(3,0),(2,2))]);[eclaire(o,(0,0,-250),(0,0,-260),'#fff',0) for o in(KEY,RIM,DIAL,DIAL2)]
    W_['globe'].rotation_euler=(0,0,0);W_['pau'][0].rotation_euler=(0,0,0);W_['pau'][1].rotation_euler=(0,0,0);aig(0);W_['porte'].rotation_euler=(0,0,0);FX.clear();FX.update(pup=.2,lueur=.8);foule(0,0)
    EPEE.rotation_mode='QUATERNION'
def aig(k):W_['AIG'][0].rotation_euler=(0,-math.radians(.5)*(1-k),0);W_['AIG'][1].rotation_euler=(0,-math.radians(6)*(1-k),0)
def foule(s,stop):
    """la foule vit jusqu'a l'instant stop, puis plus rien"""
    q=min(s,stop)-stop
    for o,p,rz,pose,g in VIL:
        d=np.array([math.sin(rz),-math.cos(rz),0]);v=1.5 if pose=='marche' else 0
        for x in o:x.location=tuple(p+d*v*q+[0,0,.05*abs(math.sin(q*11+g))*(v>0)]);x.rotation_euler=(0,.05*math.sin(q*11+g),rz+(.12*math.sin(q*6+g) if v==0 else 0))
    for i,(o,p,rz) in enumerate(PIG):d=np.array([math.sin(rz),-math.cos(rz),.12]);o.location=tuple(p+d*3.4*q)
def monte(s,d):
    """les mages quittent le sol"""
    for i,(o,p,rz,pose,g) in enumerate([v for v in VIL if v[3]=='flotte']):
        u=outC((s-.95-i*.13)/1.5)
        for x in o:x.location=(p[0],p[1],p[2]*u+.12*math.sin(s*2.4+i));x.rotation_euler=(-.10*u,.10*math.sin(s*1.7+i),rz+.5*(1-u))
def braises(s,t):
    """la magie : une poussiere d'or qui monte"""
    if s<0:return
    for i,o in enumerate(ETI):
        R=random.Random(i+50);a=R.uniform(0,6.28);r=R.uniform(1.2,4.6);u=(R.random()+s*R.uniform(.25,.5))%1;o.location=(r*math.cos(a+s*.7),-3.4+r*.8*math.sin(a+s*.7),.2+6*u);o.rotation_euler=(.3*math.sin(i),.3*math.cos(i),0);o.scale=(max(.001,1.5*math.sin(PI*u))*min(1,s*2),)*3
def mainm(h,i,loc=(0,-.16,-.50)):bpy.context.view_layer.update();return np.array(h.po[i].matrix_world@Vector(loc))
def epee(h,i,d,g=.20,roul=0):
    """l'aiguille dans la main i, pointe dans la direction d (monde)"""
    d=np.array(d,float);d/=np.linalg.norm(d);q=Vector(d).to_track_quat('Z','Y')@Quaternion((0,0,1),roul);Heros._sg(EPEE,q);EPEE.location=tuple(mainm(h,i)-d*g);EPEE.scale=(1,)*3;return np.array(EPEE.location)+d*2.35
def epee_cadran(a,p=(0,0,0)):EPEE.location=tuple(L_(p[0],-.62+p[1],3.75+p[2]));Heros._sg(EPEE,Euler((0,a,0)).to_quaternion())
def arc(i,p,r,k=1.,u=.5):ARC[i].location=tuple(p);ARC[i].rotation_euler=r;q=max(.001,math.sin(PI*min(1,max(0,u))));ARC[i].scale=(k,k,k) if q>.01 else (.001,)*3
def etinc(s,p,v=6.,n=44,g=9.8,dirn=(0,-1,.6),gr=3):
    if s<0:return
    R=random.Random(gr)
    for o in ETI[:n]:
        a=np.array([R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)]);a=a/np.linalg.norm(a)+np.array(dirn)*.7;w=a*v*R.uniform(.35,1.2);o.location=tuple(np.array(p)+w*s-[0,0,g*.5*s*s]);x=w-[0,0,g*s];o.rotation_euler=Vector(x).to_track_quat('Z','Y').to_euler();o.scale=(max(.001,1.4-s*2.4),)*3
def eclate(s,p,v=7.,n=72,ral=1.,k=1.):
    if s<0:return
    for i,o in enumerate(ROUE[:n]):
        R=random.Random(i*7+1);a=np.array([R.gauss(0,1),R.gauss(0,.8)-.35,R.gauss(.45,.8)]);w=a/np.linalg.norm(a)*v*R.uniform(.4,1.25);q=s*ral;z=p[2]+w[2]*q-4.9*q*q;o.location=(p[0]+w[0]*q,p[1]+w[1]*q,z if z>ZL+.1 or abs(p[1]+w[1]*q-YF)>9 else ZL+.1);o.rotation_euler=(q*R.uniform(-9,9),q*R.uniform(-9,9),q*R.uniform(-9,9));o.scale=(k*R.uniform(.7,1.5),)*3
def pouss(s,p,k=1.):
    if s<0:return
    for i,o in enumerate(POU):a=i*2.4;r=.3+2.2*outC(s*1.4)*(.6+.4*math.sin(i*5));o.location=(p[0]+r*math.cos(a)*k,p[1]+r*math.sin(a)*.6*k,p[2]+.12+.5*s);o.rotation_euler=(a,s,a);o.scale=(k*(.025+.05*outC(s*2))*max(.01,1-s/.9),)*3
def jour(k=1.):eclaire(DIAL,tuple(L_(0,-2.8,20)),tuple(L_(0,-16,0)),'#ffa648',2600*k,30)
def cle_(p,d=(-2.2,-3.2,1.6),e=70,c='#ffd9a8',t=1.6):eclaire(KEY,tuple(np.array(p)+d),tuple(np.array(p)+[0,0,1.2]),c,e,t)
def contre(p,d=(2.4,2.6,2.6),e=130,c='#7fd8e8',t=1.2):eclaire(RIM,tuple(np.array(p)+d),tuple(np.array(p)+[0,0,1.3]),c,e,t)
def bon(x=0,y=0,z=0):G.cas.rotation_euler=(x,y,z)
def cam(H,d,c=(0,0,1.45),fov=38,roll=0,f=4,t=0,net=None,tr=.15):cadre(tuple(np.array(H)+d),tuple(np.array(H)+c),fov,roll,net,f,t,tr)
PT=lambda x,y,z,s,am=.18,sp=7.:[(x+w*(2.6+.5*(k==1)),y+(-1.7,.1,2.0)[k]+am*math.sin(s*sp+k*2.1+w),z+max(0,am*math.sin(s*sp+k*2.1+w+1.2))) for w in(-1,1) for k in range(3)]
# ---------- LES PLANS
FO=PL+('foule',)
@plan_('vie',VIE,FO,plus=('foule',))
def _(u,s,t):
    foule(s,.72);x=mix(1.2,-1.4,u);G.pose((x,-7.4,0),-PI/2+.15,t,tete=(.05,.1+1.5*ss(.80,.98,s),0));G.marche(s*9.5,.62,.4);[G.main(i,(w*.85,-1.35,.55)) or G.tenir(i,'ouvert') for i,w in enumerate((-1,1))];COL_.location=tuple(np.array(G.root.location)+[-.62,-.02,.80]);COL_.scale=(.62,)*3;COL_.rotation_euler=(0,.06*math.sin(s*9),0);G.mine(bouche='sourire' if s<.78 else 'plat',ouv=1.25 if s>.78 else .95,rx=.6*(s>.8));bon(.15*math.sin(s*9),.3,0);cle_((x,-7.4,0),(-.9,-3.4,1.9),95,t=2.2);eclaire(RIM,(0,-15,2.5),(0,-3,6.5),'#ffe6c4',1500,7);cadre((mix(1.0,.4,u),mix(-13.4,-12.4,u),1.05),(mix(.2,-.2,u),4,mix(8.6,8.2,u)),66,.03,f=11,t=t,net=6)
@plan_('fige',FIG,FO+('salueur',))
def _(u,s,t):
    p=(-.15,-5.75,0);G.pose(p,.62,t,pen=.12,tete=(.05,.0,.12*math.sin(s*2)));a=math.sin(s*15);G.main(1,(1.2+.3*a,-1.35,2.35),(1,.3,-.6),(-2.6,0,.35*a));G.tenir(1,'ouvert');G.main(0,(-1.25,-.2,.35),(-1,.8,0));G.mine(ouv=.75*cl(s),bouche='coin',rx=.3,so=.2,sod=.7);bon(.1,.1*a,0);cle_((.3,-5.6,0),(.6,-3.4,2.0),190,t=2.2);contre((.6,-5.4,0),(2.6,2.8,3));k=ss(0,1,u);cadre((mix(1.7,1.05,k),mix(-10.2,-9.6,k),mix(1.25,1.5,k)),(.33,-5.5,1.50),mix(42,38,k),.02,f=4,t=t)
@plan_('croissant',FIG,FO+('gourmand',))
def _(u,s,t):
    h=np.array([.62,-5.0,0])+rot(0,0,-.22)@np.array([.05,-1.55,4.30])*.34;p=(-.42,-5.75,0);a=ss(.15,.50,s);b=ss(.75,1.10,s);w_=ss(1.28,1.55,s);G.pose(p,.55*(1-b)+.12*b,t,tete=(0,.45*(1-a)-.05*b,.10*b),pen=.05);pr=mix(1,0,b)
    q=np.array([mix(mix(.95,.40,b),.70,w_),mix(mix(-1.55,-1.16,b),-1.35,w_),mix(mix(mix(.6,1.75,a),1.98,b),1.15,w_)]);G.main(1,tuple(q),(1,.3,-.5));G.tenir(1,'prise' if a>.9 else 'ouvert');CRO.location=tuple(h) if a<.95 else tuple(mainm(G,1));CRO.rotation_euler=(.2,.4*b,.3);m=s>1.12;CRO.scale=(1,)*3
    G.main(0,(-1.15,-.55,.35),(-1,.8,0));G.mine(ouv=mix(1,.62,b)*cl(s,1.9),bouche='mache' if m else 'coin',bo=(s*2.6)%1,rx=.7*(1-b),sod=.55*b,so=.1,sa=.1);bon(.05,.12*math.sin(s*3),0);cle_(p,(-1.2,-3.2,1.9),165);contre(p,(2.0,2.8,2.4));k=ss(0,1,u);cadre((mix(-.7,-.25,k),mix(-9.4,-8.4,k),1.55),(mix(.18,-.10,k),-5.5,mix(1.42,1.50,k)),34,-.02,f=3.4,t=t)
@plan_('montres',VIE,PL+('rang','foule'))
def _(u,s,t):k=min(3,int(s/.5875));x=-1.98+1.42*(k+ss(.60,1.,s/.5875-k)*(k<3))+.05*s;G.pose((3.55,-7.6,0),-.45,t,pen=.25,tete=(-.1,.2,.1));G.main(0,(-.9,-1.3,1.2));G.mine(ouv=1.2,bouche='o',bo=.2,so=.5,rx=-.7);cle_((x,-7,0),(-.8,-2.8,1.8),120,'#ffe0a8');cadre((x-.12,-9.55,1.22),(x+.06,-6.9,1.22),42,mix(.05,-.03,u),f=2.6,t=t)
@plan_('magie',VIE,PL+('mages',),plus=('foule',))
def _(u,s,t):
    monte(s,0);p=(0,-6.2,0);braises(s-.9,t);j=max(0,math.sin((s-1.75)*PI/.42))*.34 if 1.75<s<2.17 else 0;ef=ss(.5,1.6,s);G.pose((p[0],p[1],j),.05,t,tete=(.30*ef*(s<2.3),0,.02));[G.main(i,(w*(1.35+.03*math.sin(s*60)),-.45,mix(.2,2.7,ef) if s<2.35 else mix(2.7,-.1,ss(2.35,2.6,s))),(w,.4,-.4)) or G.tenir(i,'prise' if s<2.35 else 'ouvert') for i,w in enumerate((-1,1))]
    if s<1.0:G.mine(ouv=1.2,bouche='sourire',ry=-.8,so=.6)
    elif s<2.3:G.mine(ouv=0,bouche='dents',bo=.4,so=-.1,sa=.5,sueur=(s*.9)%1)
    else:G.mine(ouv=.1,ouvd=1.05,bouche='vague',so=.2,sod=.7)
    bon(-.1,.1*math.sin(s*20)*(s<2.3),0);cle_(p,(-1.6,-3,2),130);contre(p,(2,3,3),160,'#ffcf7a');k=ss(0,1,u);cadre((mix(1.2,.5,k),-10.9,mix(.65,.55,k)),(mix(.2,.0,k),-1.5,mix(3.0,4.1,k)),66,.02,f=8,t=t,net=4.8)
@plan_('vide',VIE,PL+('mages',))
def _(u,s,t):
    monte(3+s,0);p=(0,-6.2,0);a=ss(.15,.65,s);b=ss(1.0,1.35,s);G.pose(p,0,t,pen=.05,tete=(-.22*(1-b)*a,.0,.12*b));G.main(1,(mix(1.45,mix(.62,.42,b),a),mix(-.2,-1.45,a),mix(-.2,mix(.55,1.60,b),a)),(1.,.2,-.9));G.tenir(1,'prise');h=mainm(G,1);MV.location=(h[0]-.05,h[1]-.20,h[2]+.17);MV.rotation_euler=(-.12+.02*math.sin(s*4),0,mix(-.6,0,b)+.10*math.sin(s*3));MV.scale=(.80,)*3;G.main(0,(-1.3,-.2,.1));G.mine(ouv=(.85 if s>1.1 else 1.0)*cl(s,1.8),bouche='vague' if s<1.1 else 'plat',ry=.8*(s<1.1),so=.2,sod=.75 if s>1.1 else .2,sa=-.3);cle_(p,e=140);k=ss(.75,1.5,s);m=np.array(MV.location);cadre((mix(-.35,m[0]-.10,k),mix(-9.0,m[1]-1.25,k),mix(1.65,m[2]+.10,k)),(mix(.05,m[0]+.03,k),-6.4,mix(1.38,m[2],k)),38,mix(-.03,.02,k),net=mix(2.6,1.25,k),f=mix(4,3.2,k),t=t)
@plan_('colis',VIE,FO,plus=('foule',))
def _(u,s,t):
    foule(s+2,99);x=mix(-3.2,2.6,u);p=(x,-8.2,0);G.pose(p,PI/2-.25,t);G.marche(s*9.2,.60,.36,bras=False);G.corps.rotation_euler[0]=-.10;[G.main(i,(w*.62,-1.45,.35)) or G.tenir(i,'ouvert') for i,w in enumerate((-1,1))];w_=.10*math.sin(s*7);COL_.location=(x+.72,-8.38,.76+.03*abs(math.sin(s*9.2)));COL_.rotation_euler=(.03*math.sin(s*5),w_,0);COL_.scale=(.80,)*3;G.cou.rotation_euler=(0,.18*math.sin(s*4.6),-.75);G.mine(ouv=.62*cl(s,1.2),bouche='coin',rx=-.4,sod=.5,so=-.05,sueur=(s*.6)%1);bon(.1,-.3+.2*math.sin(s*9),0);cle_(p,(-1.0,-3,2.2),130);cadre((x+mix(1.2,.5,u),-13.3,1.05),(x+.42,-8.2,1.42),44,.03*math.sin(s*2.4),f=4,t=t,tremble=.4)
@plan_('oublie',FIG,FO)
def _(u,s,t):
    p=(0,-4.6,0);G.pose(p,.1,t,tete=(.35*ss(.9,1.6,s),0,.08));a=ss(.1,.45,s)*(1-ss(1.0,1.3,s));[G.main(i,(w*mix(1.42,1.62,a),mix(-.2,-.9,a),mix(-.2,.95,a)),(w*.4,.9,-.3),(-.9*a,0,w*.5*a)) or G.tenir(i,'ouvert' if a>.1 else 'repos') for i,w in enumerate((-1,1))];G.mine(ouv=.8*cl(s,.4),bouche='plat' if s<1.2 else 'triste',so=.35,sa=-.5,ry=-.5*ss(.9,1.6,s));[setattr(o,'location',LOIN) for o,p_,_ in PIG if math.hypot(p_[0]+.3,p_[1]+5.4)<3.4 and p_[2]>1.9];q=ss(.18,1.0,u)**1.4;cle_(p,(mix(-2.2,-1.5,q),mix(-3.2,-2.4,q),mix(1.6,6.5,q)),mix(110,900,q),t=2.2);contre(p,e=130*(1-ss(.1,.4,q)));cadre(tuple(chemin([0,.5,1],[(.2,-8.2,1.7),(-.3,-10.0,8),(-1.0,-8.2,19)],q)),tuple(chemin([0,.5,1],[(0,-4.6,1.35),(0,-4.4,.9),(0,-4.2,.4)],q)),mix(40,58,q),mix(0,.22,q),f=8,t=t)
@plan_('tour',HAU,FO+('ville','corniche','garde','nues'))
def _(u,s,t):
    p=(0,-9,0);G.pose(p,PI-.1,t,tete=(.55,0,0));q=ss(.02,.98,u);epee_cadran(PI-.25);cadre(tuple(chemin([0,.18,.45,.75,1],[(.8,-13.2,1.0),(1.0,-13,4),(8,34,46),(10,YF-52,104),(3,YF-31,ZL+9)],q)),tuple(chemin([0,.18,.45,.75,1],[(0,60,62),(0,90,84),(0,YF,116),(0,YF,ZC),(0,YF,ZC-10)],q)),mix(66,60,q),float(np.interp(q,[0,.35,.7,1],[0,-.22,.14,0])),f=16,t=t,net=30)
@plan_('alma',VIE,FO,hs='J',plus=('foule',))
def _(u,s,t):
    foule(s+5,99);y=mix(-6.6,-4.2,ss(1.15,2.0,s));p=(.05,y,0);d=ss(1.9,2.15,s);sa=math.sin(s*13);J.pose(p,.06+.12*math.sin(s*2.2)*(1-d),t,haut=0,tete=(.06*math.sin(s*3),.0,.10*math.sin(s*3.4)),pen=.10*d)
    if 1.15<s<2.0:J.marche(-s*9,.4,.25,bras=False)
    r=ss(1.2,1.4,s)*(1-ss(1.7,1.9,s));J.main(1,(mix(1.75+.28*sa,.55,d),mix(-.35,-1.62,d),mix(2.75,1.55,d)),(1,.4,-.3),(mix(-2.8,-1.35,d),0,.3*sa*(1-d)));J.tenir(1,'ouvert' if d<.5 else 'index');J.main(0,(-1.5,-.3,-.1) if d<.5 else (-1.55,.2,.25),(-1,.8,0));bouche=dict(bouche='sourire') if bo(t)<.1 and r<.3 else dict(bouche='ouvert' if r<.3 else 'large',bo=max(.35*r,min(1,.15+bo(t)*.85)));J.mine(ouv=mix(1.05,.12,r)*cl(s,1.4),ouvd=(.08 if d>.6 and s>2.9 else None),so=.35,sod=.5,**bouche);J.cou.rotation_euler[0]-=.28*r;cle_(p,(-1.4,-3.2,1.8),80,'#ffe0b0');contre(p,(2.2,2.6,2.6),200,'#ffb35a');k=ss(0,1,u);cadre((mix(.55,.15,k),mix(-10.6,-8.6,k),1.50),(mix(.12,.0,k),mix(-6,-4,k),mix(1.62,1.60,k)),mix(38,34,k),mix(.03,-.02,k),f=3.2,t=t,net=y*-1-8.6+8.6-(-y)+ (y-mix(-10.6,-8.6,k)))
@plan_('attend',FIG,('mur',))
def _(u,s,t):
    p=tuple(W0+[0,-.42,-.0]);c=s<2.0;G.pose((p[0],p[1]-.12,.02),0,t,pen=.42 if c else .30,haut=-.72,tete=(.10+.05*math.sin(s*1.4),.04,.22),resp=2);[G.pied(i,(w*.62,-1.15+(.12*abs(math.sin(s*7)) if i else 0)*0,.0),tilt=(-.35*max(0,math.sin(s*9)) if i else 0)) for i,w in enumerate((-1,1))];G.main(1,(.62,-.92,2.02),(1.2,-.3,-1.6));G.tenir(1,'prise');G.main(0,(-1.0,-1.35,.05),(-1,.4,-.6));G.mine(ouv=.42 if c else (.45 if s<3.1 else .95)*cl(s,.6),bouche='plat' if c else 'triste' if s<2.9 else 'coin',sa=-.1,so=-.2,sod=.1 if c else .3,ry=.0,rx=0 if s<3.1 else 0,poch=.5);bon(.2,.25,0);cle_(p,(-1.8,-3.0,1.9),55);k=ss(0,1,s/2.0) if c else 0;q=outC((s-2.12)/1.3);cadre(tuple(W0+[mix(.25,.1,k),mix(-3.9,-3.6,k),1.42]) if c else tuple(W0+[mix(.1,.5,q),mix(-4.0,-11.6,q),mix(1.5,3.1,q)]),tuple(W0+[.02,-.5,1.18]) if c else tuple(W0+[0,0,mix(1.2,3.1,q)]),34 if c else mix(34,46,q),0 if c else mix(0,.05,q),f=4 if c else 9,t=t)
@plan_('monte',FIG,FO)
def _(u,s,t):
    v=max(0,s-.95);y=-6.6+5.2*v*min(1,v*2);p=(0,y,0);r=ss(.35,.62,s)*(1-ss(.85,1.02,s));G.pose(p,PI+.10*(1-min(1,v*3)),t,tete=(.35*(1-r),-1.25*r,0))
    if v>0:G.marche(v*15,.7,.4,course=.9);G.corps.rotation_euler[0]=.35
    else:G.main(1,(.75,-1.15,mix(.6,1.7,ss(0,.3,s))),(1,.4,-.5));G.tenir(1,'poing' if 0 else 'prise');G.main(0,(-1.5,.1,.35),(-1,.8,0))
    G.mine(ouv=.7,bouche='coin',sod=.6,rx=-.5);bon(-.4*min(1,v*3),.1,0);contre(p,(-2.4,-1.8,2.2),110,'#ffd9a8');cadre((mix(.95,.6,u),mix(-9.8,-8.6,u),mix(.55,.45,u)),(0,mix(-3,6,ss(.4,1,u)),mix(2.4,4.6,ss(.3,1,u))),mix(56,70,ss(.4,1,u)),.03,f=9,t=t,net=4,tremble=.4)
def bond(s,i0,dt=.42,rz=2.3,haut=1.):
    """de pigeon en pigeon"""
    q=max(0,s)/dt;i=min(len(MAR)-2,i0+int(q));u=q-int(q);a,b=MAR[i]+[0,0,.22],MAR[i+1]+[0,0,.22];p=a+(b-a)*ss(.10,.95,u)+[0,0,.95*haut*4*u*(1-u)];d=b-a;r=math.atan2(d[0],-d[1]);G.pose(tuple(p),r+.35*math.sin(q*PI),s,pen=.18+.2*u,tete=(.12,0,.05*math.sin(q*5)));z=4*u*(1-u)
    for k,w in enumerate((-1,1)):g=(int(q)+k)%2;G.pied(k,(w*.45,-.75*z if g else .85*z,.35*z+(.6*z if g else .2*z)));G.main(k,(w*(1.6+.3*z),-.5*z if g else .6*z,1.0+1.2*z),(w*.4,.9,-.3));G.tenir(k,'ouvert')
    bon(-.35*z+.15,.2*math.sin(q*3),0);return p,u,int(q)
CL=('tour','corniche','garde','cadran','verre','nues','ville','marches')
@plan_('pigeon1',HAU,CL)
def _(u,s,t):p,q,i=bond(s+.1,3);G.mine(ouv=1.1,**dit(t,'dents'),so=.4,sa=-.4);cle_(p,(-2.6,2.4,1.8),110);cadre((p[0]-mix(3.2,3.7,u),p[1]+mix(1.6,2.2,u),p[2]+mix(.5,.9,u)),(p[0]+.1,p[1]-.1,p[2]+.70),50,.05,f=5,t=t,tremble=.5)
@plan_('pigeon2',HAU,CL)
def _(u,s,t):p,q,i=bond(s+.1,9);G.mine(ouv=1.15,**dit(t,'sourire'),so=.4,ry=-.5);cle_(p,(-2,-2.4,3),60);cadre((p[0]+mix(1.0,.4,u),p[1]-mix(2.1,1.7,u),p[2]+mix(6.2,5.4,u)),(p[0]-.35,p[1]-.1,p[2]+.4),62,mix(-.35,.10,u),f=8,t=t,tremble=.5)
@plan_('pigeon3',HAU,CL+('dame',))
def _(u,s,t):
    D0=np.array([1.2,YF-15.5,ZL-5.4]);dw=-.22*math.exp(-max(0,s-.38)*4)*math.sin(max(0,s-.38)*16)*(s>.38)
    for o in W_['dame']:o.location=tuple(D0+[0,0,dw-.18*(s>.38)]);o.rotation_euler=(-.15,.5*dw,-.25)
    a=D0+[-2.7,-.5,.3];h=D0+[0,.02,2.12];e=L_(1.4,-9.35,.15);T1,T2=.38,.80
    if s<T1:q=s/T1;p=a+(h-a)*q+[0,0,1.4*4*q*(1-q)*.8];z=4*q*(1-q)
    elif s<T2:p=h+[0,0,dw-.18];z=0
    else:q=min(1,(s-T2)/.95);p=h+(e-h)*q+[0,0,2.2*4*q*(1-q)*.8];z=min(1,4*q*(1-q))
    G.pose(tuple(p),2.8,t,pen=.2,tete=(.1 if z else -.5,-.5*(z==0),0))
    for k,w in enumerate((-1,1)):G.pied(k,(w*.42,(-.8 if k else .9)*z,.5*z));G.main(k,(w*1.7,(.5 if k else -.6)*z-.2,1.1+1.3*z),(w*.4,.9,-.3));G.tenir(k,'ouvert')
    G.mine(ouv=1.1,**dit(t,'dents'),so=.6,sa=-.6,ry=.5*(z==0));bon(-.3*z,.2,0);cle_(p,(-3,-2.4,1.0),70);cadre(tuple(D0+[mix(-3.6,-2.8,u),mix(-7.2,-6.4,u),mix(1.5,1.0,u)]),tuple(D0+[mix(-.45,.2,u),.4,mix(2.1,3.3,ss(.35,1,u))]),50,-.05,f=5,t=t,tremble=.4)
@plan_('corniche',HAU,DE)
def _(u,s,t):
    a=back((s-.12)/.30);x=1.45;G.pose((x,YF-9.75,ZL-1.15+mix(-1.1,.0,a)),PI,t,tete=(.02,.55*math.sin(max(0,s-.55)*6)*(s>.55),0));k=np.array([0,0,0.])
    for i,w in enumerate((-1,1)):z=(ZL+.10-G.root.location[2])/.34-2.02;G.main(i,(w*1.05,-1.35,min(z,1.9)),(w,.4,-.4),(-.9,0,0));G.tenir(i,'ouvert')
    G.mine(ouv=1.0 if s<.5 else 1.3,pup=.8 if s<.6 else .5,bouche='dents' if s<.5 else 'plat',rx=.9*math.sin(max(0,s-.5)*6)*(s>.5),so=.3,sa=-.3);bon(-.2+.3*(1-a),.3*math.sin(s*5),0);p=np.array(G.root.location);jour(.6);eclaire(KEY,(x-1.6,YF-6.4,ZL+2.2),(x,YF-9.6,ZL+.5),'#ffd9a8',55,1.4);cadre((x+mix(.7,.35,u),YF-mix(5.6,6.4,u),ZL+.42),(x,YF-9.6,ZL+.58),42,.03,f=3.5,t=t,tremble=.2)
@plan_('seul',HAU,HT+('garde',))
def _(u,s,t):
    epee_cadran(PI-.25);p=tuple(L_(.8,-6.2,0));G.pose(p,PI,t,tete=(.45,.5*math.sin(s*1.5),0));jour();contre(p,(-2,-3,2.6),90,'#ffe0b0');a=ss(1.25,1.45,s);b=ss(1.75,1.95,s);c=ss(2.35,2.55,s);y=-13.6;T.pose(tuple(L_(.5,y-.4,5.6)),PI,-.1,0,0,t,[tuple(L_(.6+x_,y+y_,mix(8.5,mix(.9,.3,k_),q)))for x_,y_,q,k_ in((1.45,.6,a,0),(2.6,.2,c,0),(3,-3,1,1),(-1.35,.4,b,0),(-2.5,.1,c,0),(-3,-3,1,1))]);cadre(tuple(L_(mix(1.6,1.1,u),mix(-21,-19.6,u),mix(2.2,2.0,u))),tuple(L_(mix(.3,.1,u),0,mix(6.4,5.6,u))),mix(54,50,u),.02,f=5,t=t,net=13)
@plan_('trotteuse',HAU,HT)
def _(u,s,t):
    epee_cadran(PI-.25);p=L_(1.9,-7.0,0);G.pose(tuple(p),PI-.35,t,tete=(.35,0,0),pen=-.08);G.mine();d=outC(s/1.0);z=mix(11.5,3.35,d)-.12*math.sin(s*5);x=mix(-3.2,-1.0,d);y=mix(-1.5,-3.4,d);g=.12*abs(math.sin(s*3))+.95*ss(1.35,1.6,s)*(1-.55*ss(1.9,2.05,s))+.5*max(0,math.sin((s-2.1)*9))*(2.1<s<2.9);T.pose(tuple(L_(x,y,z)),.35,.18+.10*ss(1.2,1.6,s),.10*math.sin(s*2.2),g,t,[tuple(L_(*q)) for q in PT(x,y,0,s,.35 if s<1.1 else .12,14 if s<1.1 else 5)],(.25*math.sin(s*2.6),.18));jour(1.0);eclaire(RIM,tuple(L_(-4,-9,5)),tuple(L_(x,y,z)),'#ffd2a0',420,2);k=ss(.0,1,u);cadre(tuple(L_(mix(2.6,3.0,k),mix(-11.2,-12.2,k),mix(.75,.95,k))),tuple(L_(mix(-.8,-.1,k),-3.5,mix(4.4,3.0,k))),mix(58,52,k),mix(-.12,.04,k),f=8,t=t,tremble=.4)
def face_T(s,t,x=-.6,y=-3.6,z=3.3,g=0.,pen=.28,rz=.12,oeil=(0,.1)):T.pose(tuple(L_(x,y,z)),rz,pen,.05*math.sin(s*2),g,t,[tuple(L_(*q)) for q in PT(x,y,0,s,.10,4)],oeil)
@plan_('retard',COMB,HT)
def _(u,s,t):
    b=bo(t);z=mix(3.5,2.55,ss(0,.7,u));face_T(s,t,-.45,mix(-3.8,-4.6,u),z,.10+.75*b,mix(.15,.42,u),.10,(.05*math.sin(s*9),.25));p=tuple(L_(1.25,-6.9,0));G.pose(p,PI-.45,t,tete=(.32,.2,.05),pen=-.10);G.mine();jour(.8);eclaire(KEY,tuple(L_(-2.6,-9.5,3.6)),tuple(L_(0,-4,3)),'#ffcf9a',260,1.8);cadre(tuple(L_(mix(.35,.45,u),mix(-10.9,-10.3,u),mix(1.75,1.6,u))),tuple(L_(mix(.15,.2,u),-4.6,mix(2.55,2.15,u))),mix(50,46,u),.04,f=5,t=t,net=5.2,tremble=.3)
@plan_('normal',COMB,DE)
def _(u,s,t):
    p=tuple(L_(.4,-6.2,0));a=ss(.70,.95,s);G.pose(p,PI+.10,t,tete=(.12*(1-a),0,.14*a),cote=.04*a);G.main(1,(mix(1.5,1.72,a),mix(0,-1.10,a),mix(-.2,1.75,a)),(1,.3,-.8));G.tenir(1,'prise');h=mainm(G,1);MV.location=(h[0]+.02,h[1]+.14,h[2]+.16);MV.rotation_euler=(.1,.12*math.sin(s*6),PI+.15);MV.scale=(.58*max(.01,a),)*3;G.main(0,(-1.5,.0,.45),(-1,.8,0));G.mine(ouv=.60*cl(s,1.6),sod=.75,so=.0,sa=.15,ry=-.35*(1-a),**dit(t,'coin'));bon(.05,.12*math.sin(s*2.5),0);eclaire(KEY,tuple(L_(1.6,-3.0,2.9)),tuple(L_(.4,-6.2,1.4)),'#ffc98a',70,1.5);eclaire(RIM,tuple(L_(-1.6,-8.4,2.8)),tuple(L_(.4,-6.2,1.5)),'#ff8a5a',90,1);cadre(tuple(L_(mix(-.30,.0,u),mix(-2.2,-2.3,u),mix(1.35,1.42,u))),tuple(L_(mix(.36,.16,ss(.3,.5,u)),-6.2,1.42)),38,mix(.05,-.02,u),f=3,t=t)
@plan_('attaque',COMB,HT)
def _(u,s,t):
    epee_cadran(PI-.25);c=.34;a=ss(.12,c,s);d=ss(c-.10,c+.30,s);x=mix(.4,2.7,d);j=max(0,math.sin(d*PI))*.9;p=L_(x,-5.6,j);G.pose(tuple(p),PI+.5,t,pen=.1,cote=-.5*math.sin(d*PI),tete=(.1,0,0));G.root.rotation_euler[1]=mix(0,2*PI,ss(c-.05,c+.36,s));z0=np.array([0,0,.9]);G.root.location=tuple(p+z0-rot(*G.root.rotation_euler)@z0)
    [G.pied(k,(w*.5,-.4*math.sin(d*PI),.7*math.sin(d*PI))) or G.main(k,(w*1.5,-.6,1.0+.8*math.sin(d*PI)),(w*.4,.9,-.3)) for k,w in enumerate((-1,1))];G.mine(ouv=1.2,bouche='dents',sa=-.4,so=.5);P=PT(-.4,-3.6,0,s,.1);P[3]=(mix(2.2,.45,a),-5.6,mix(4.8,-.15,a) if s<.12+99 else 0);T.pose(tuple(L_(-.4,-3.4,mix(3.6,3.0,a))),.2,.2+.25*a,-.15*a,.5*a,t,[tuple(L_(*q)) for q in P],(.3,.1));etinc(s-c,L_(.45,-5.6,.1),7,dirn=(0,-.4,1));pouss(s-c,L_(.45,-5.6,0),1.);jour();cle_(p,(-1.5,-3,2.4),60);cadre(tuple(L_(mix(2.0,2.4,u),mix(-12.0,-11.6,u),mix(.9,1.0,u))),tuple(L_(mix(.5,1.7,u),-4.5,1.7)),54,mix(-.10,.05,u),f=8,t=t,tremble=.6)
@plan_('vole',COMB,HT)
def _(u,s,t):
    c=.52;q=min(1,s/c);p=L_(mix(1.25,.2,q),mix(-6.0,-.95,q),mix(1.2,1.5,q)+.9*math.sin(q*PI)) if s<c else L_(.2,-.95-.35*ss(c,c+.35,s),max(.0,1.5-7*(s-c-.12)**2 if s>c+.12 else 1.5));G.pose(tuple(p),mix(-1.0,0,q),t,pen=-.35,tete=(.3 if s<c else -.4,0,.2));G.root.rotation_euler=(mix(.9,.0,q),mix(1.4,0,q),mix(-1.2,0,q));[G.main(k,(w*1.7,-1.0,1.3),(w*.4,.9,-.3)) or G.pied(k,(w*.7,-1.1 if s<c+.3 else -.6,.6 if s<c+.3 else .1)) or G.tenir(k,'ouvert') for k,w in enumerate((-1,1))];G.mine(ouv=1.2 if s<c else 0,bouche='cri' if s<c else 'dents',bo=.8,sa=-.6,so=.4);e=max(0,s-c);epee_cadran(PI-.25+.35*math.exp(-e*4)*math.sin(e*28)*(e>0));eclate(e,L_(.2,-.8,1.9),4,16,1.,.40) if e>0 else None;pouss(e if e>0 else -1,L_(.2,-1.0,1.2),1.1);jour();cle_(L_(.2,-2,1),(-2.4,-3.4,2),80);cadre(tuple(L_(mix(-1.5,-1.1,u),mix(-9.4,-6.6,ss(.3,1,u)),1.7)),tuple(L_(mix(.5,.2,min(1,u*2)),-1.0,mix(1.9,1.6,u))),52,mix(.12,-.05,u),f=8,t=t,tremble=.8)
@plan_('rien',COMB,DE)
def _(u,s,t):
    b=bo(t);y=mix(-8.2,-6.4,ss(0,.8,u));T.pose(tuple(L_(.0,y,mix(3.3,2.75,u))),PI+.05,mix(.12,.40,u),.06*math.sin(s*2),.12+.85*b,t,[tuple(L_(-x_,2*y-y_,z_)) for x_,y_,z_ in PT(0,y,0,s,.28,6)],(.04*math.sin(s*8),.22));eclaire(KEY,tuple(L_(1.6,-1.0,4.4)),tuple(L_(0,y,3)),'#ffb868',520,2.6);cadre(tuple(L_(mix(.55,.3,u),mix(-.9,-1.2,u),mix(.75,.95,u))),tuple(L_(0,y,mix(2.9,2.5,u))),mix(60,52,u),mix(.10,-.04,u),f=6,t=t,tremble=.35)
AS=lambda s,t:(G.pose(tuple(L_(.05,-1.35,.0)),0,t,pen=.10,haut=-1.62,tete=(.0,.0,.12)),[G.pied(k,(w*.62,-1.55,.02),tilt=-.25) for k,w in enumerate((-1,1))])
@plan_('ouais',COMB,HT)
def _(u,s,t):
    AS(s,t);epee_cadran(PI-.12+.03*math.sin(s*9));a=ss(.0,.25,s)*(1-ss(.42,.66,s));G.main(1,(mix(1.1,.18,a),mix(-1.2,-.95,a),mix(-.2,2.10,a)),(1,.1,-.7),(-.6*a,0,0));G.tenir(1,'prise');G.main(0,(-1.3,-.7,-.25));G.cou.rotation_euler=(-.28*ss(.6,.85,s),.12,.10);G.mine(ouv=mix(.5,.8,ss(.6,.8,s)),sa=.55,sod=.35,ry=-.9*ss(.6,.8,s),rx=.2,**dit(t,'coin'));bon(.1,.2,0);p=L_(.05,-1.35,0);eclaire(KEY,tuple(L_(-1.6,-4.2,2.4)),tuple(p+[0,0,.9]),'#ffc98a',75,1.4);jour(.5);cadre(tuple(L_(mix(.55,.35,u),mix(-4.9,-4.4,u),mix(.75,.70,u))),tuple(L_(.08,-1.3,mix(1.05,1.25,u))),42,.05,f=4,t=t)
@plan_('arrache',COMB,HT)
def _(u,s,t):
    a=ss(0,.22,s);b=back((s-.40)/.28);p=L_(.42,-1.65-.5*max(0,b),.0);G.pose(tuple(p),PI-.5+.9*max(0,b),t,tete=(.35,0,0),pen=-.12*a+.15*max(0,b));ge=L_(0,-.62,3.75-1.95);tre=.02*math.sin(s*95)*(.12<s<.45)
    for i,w in enumerate((-1,1)):q=np.array([(-.1 if i else -.55),-1.30,1.95+.35*(i==0)]);G.main(i,(q[0]+tre*3+w*.1,q[1],q[2]-1.0*max(0,b)),(w,.4,-.6));G.tenir(i,'prise')
    if b<=0:epee_cadran(PI-.10+tre)
    else:epee_cadran(PI-.10-.9*b,(.35*b,-.95*b,-.75*b+.6*b*b))
    G.mine(ouv=.6,bouche='dents',sa=.8);bon(-.2*b,.2,0);etinc(s-.40,L_(0,-.6,3.6),6,dirn=(0,-1,.2));jour();cle_(p,(-1.8,-3,2.2),80);cadre(tuple(L_(mix(-1.7,-1.2,u),mix(-5.8,-6.8,u),mix(1.1,1.4,u))),tuple(L_(mix(.25,.45,u),-1.0,mix(2.2,1.95,u))),54,mix(-.12,.04,u),f=6,t=t,tremble=.7)
@plan_('epee',COMB,HT)
def _(u,s,t):
    p=L_(0,-5.0,0);a=ss(0,.30,s);G.pose(tuple(p),.10,t,tete=(.05,-.06,.10),pen=.06,tors=.18);th=mix(-2.6,.62,back(a));G.main(1,(mix(.2,1.45,a),mix(-1.5,-1.05,a),mix(2.6,1.35,a)),(1,.5,-.3));G.tenir(1,'prise');G.main(0,(-1.45,.25,.5),(-1,.9,0));th=mix(-2.6,.10,back(a));tip=epee(G,1,(math.sin(th),-.10,math.cos(th)),roul=.0);[G.pied(k,(w*.72,-.35*w,0)) for k,w in enumerate((-1,1))];G.mine(ouv=.72,sa=.45,sod=.4,**dit(t,'coin'));bon(-.15*(1-a),.15+.1*math.sin(s*3),0);arc(0,np.array(G.root.location)+[.3,-.5,1.1],(.5,mix(-1.4,.9,a),0),.80,(s-.04)/.36);jour(1.2);eclaire(KEY,tuple(p+[-2.0,-3.0,1.8]),tuple(p+[0,0,1.2]),'#ffd9a8',95,1.4);k=ss(0,1,u);cadre(tuple(p+[mix(-.9,-.25,k),mix(-5.0,-4.1,k),mix(.50,.80,k)]),tuple(p+[.16,0,mix(1.6,1.62,k)]),mix(56,50,k),mix(.14,.0,k),f=5,t=t,tremble=.3)
def cours(p,rz,s,t,v=16):G.pose(tuple(p),rz,t,tete=(.12,0,0));G.marche(s*v,.72,.45,course=1.);G.corps.rotation_euler[0]=.52
@plan_('charge',COMB,HT)
def _(u,s,t):
    x=mix(-9.5,-2.4,u);p=L_(x,-5.0,0);cours(p,PI/2,s,t);G.main(1,(1.55,.75,.45),(1,.7,-.2));G.tenir(1,'prise');epee(G,1,(-.86,-.22,-.02+.10*math.sin(s*16)));G.mine(ouv=.7,bouche='cri',bo=.5,sa=.9);bon(-.6+.15*math.sin(s*16),0,0);face_T(s,t,4.6,-4.4,3.3,.6,.30,-1.1,(0,.1));etinc((s*3)%1*.33,mainm(G,1)+np.array([-2.2,-.4,-.55]),4,20,dirn=(-1,0,.6),gr=int(s*3));jour();cle_(p,(2.0,-2.8,1.6),110);cadre(tuple(p+[mix(2.8,3.6,u),mix(-3.1,-2.7,u),.42]),tuple(p+[.75,0,mix(1.05,1.2,u)]),58,mix(-.10,.08,u),f=6,t=t,tremble=1.)
@plan_('parade',COMB,HT)
def _(u,s,t):
    """deux pattes s'abattent, deux parades"""
    c1,c2=.22,.70;p=L_(.2+.25*ss(c1,c1+.2,s),-5.2,0);k=ss(.42,c2,s);G.pose(tuple(p),PI-.9+1.3*k,t,pen=.1,tete=(.3,0,0));[G.pied(i,(w*.8,-.4*w,0)) for i,w in enumerate((-1,1))];G.main(1,(mix(.9,-.1,k),-1.35,mix(1.9,2.3,k)),(1,.4,-.4));G.main(0,(mix(.3,-.6,k),-1.35,mix(1.75,2.1,k)),(-1,.4,-.4));G.tenir(1,'prise');G.tenir(0,'prise');d=(mix(-.85,.9,k),-.15,mix(.55,.45,k));tip=epee(G,1,d);m=(tip+np.array(EPEE.location))/2;hit=lambda c:ss(c-.16,c,s);P=PT(-.2,-2.6,0,s,.1);P[3]=tuple(m+[.1,.1,.05]-L_(0,0,0)+[2*(1-hit(c2)),0,3.2*(1-hit(c2))]);P[0]=tuple(m+[-.1,.1,.05]-L_(0,0,0)+[-2*(1-hit(c1))-2.5*k,0,3.2*(1-hit(c1))+1.5*k]);T.pose(tuple(L_(-.2,-2.5,3.5)),.05,.35,.15*math.sin(s*9),.4+.4*math.sin(s*12),t,[tuple(L_(*q)) for q in P],(0,.25));etinc(s-c1 if s<c2 else s-c2,m,8,dirn=(0,-.6,.3),gr=5 if s<c2 else 6);G.mine(ouv=.8,bouche='dents',sa=.9);bon(-.2,.2*math.sin(s*9),0);jour();cle_(p,(-1.6,-3.2,1.2),80);cadre(tuple(L_(mix(-1.8,2.0,ss(.2,.8,u)),mix(-9.6,-9.2,u),.8)),tuple(L_(.1,-4,mix(2.0,2.1,u))),52,mix(.12,-.12,u),f=7,t=t,tremble=1.)
@plan_('glisse',COMB,HT)
def _(u,s,t):
    """il glisse sous son ventre et fauche les pattes"""
    y=mix(-10.0,1.0,.15+.62*outC(u*1.1));x=mix(3.0,-2.9,u);p=L_(x,-5.0,-.12);G.pose(tuple(p),-PI/2,t,haut=-1.05,pen=-.75,tete=(-.35,0,0));G.pied(1,(.4,-1.75,.05),tilt=-.6);G.pied(0,(-.5,-.55,.05));a=ss(.28,.62,u);G.main(1,(1.5,mix(.6,-1.1,a),mix(.4,1.2,a)),(1,.4,-.4));G.tenir(1,'prise');G.main(0,(-1.5,.6,-.2),(-1,.8,0));epee(G,1,(mix(.8,-.75,a),-.55,mix(.15,.35,a)));P=PT(.2,-4.4,0,s,.05);co=ss(.45,.6,u)
    P[3]=(P[3][0]+1.6*co,P[3][1]-1.0*co,1.5*co);P[0]=(P[0][0]-1.8*co,P[0][1]-1.4*co,1.9*co);T.pose(tuple(L_(.2,-4.2,3.25-.35*co)),.0,.25,.22*co,.7,t,[tuple(L_(*q)) for q in P],(0,.4));G.mine(ouv=.75,bouche='coin' if u>.5 else 'dents',sa=.7);bon(-.5,0,0);arc(0,L_(.3,-5.4,.95),(PI/2-.25,0,mix(1.4,-1.2,a)),.95,(u-.24)/.40);etinc(s-.5,L_(.4,-5.4,.9),9,dirn=(-.5,-.5,.6),gr=8);pouss(s*.7,tuple(p+[.8,0,0]),.8);jour();cle_(L_(0,-5,0),(-1,-3.6,1.4),90);cadre(tuple(L_(mix(2.0,-2.6,u),-10.4,mix(.45,.6,u))),tuple(L_(mix(1.75,-1.75,u),-4.8,mix(1.35,1.45,u))),60,mix(-.08,.10,u),f=7,t=t,tremble=.9)
@plan_('saut',COMB,HT)
def _(u,s,t):
    """vrille au-dessus d'elle, camera qui plonge"""
    q=ss(0,.95,u);p=L_(mix(-3.6,1.6,q),mix(-6.8,-4.6,q),mix(2.0,6.2,1-(2*q-.9)**2 if q<.9 else .36));an=mix(0,2*PI,ss(.05,.85,u));G.pose(tuple(p),PI/2,t,pen=.35,tete=(-.2,0,0));G.root.rotation_euler=(an,0,PI/2);z0=np.array([0,0,.9]);G.root.location=tuple(p+z0-rot(*G.root.rotation_euler)@z0);[G.pied(k,(w*.5,-.9,.8)) for k,w in enumerate((-1,1))];G.main(1,(1.2,-1.1,2.2),(1,.4,-.4));G.main(0,(-.6,-1.2,1.6),(-1,.4,-.4));G.tenir(1,'prise');d=rot(*G.root.rotation_euler)@np.array([.15,-.9,.45]);tip=epee(G,1,d);G.mine(ouv=.9,bouche='cri',bo=.6,sa=.8);bon(-.4,0,0);face_T(s,t,1.2,-4.2,2.9,.7,-.15,-.3,(-.3,-.5));arc(0,p+[0,0,.9],(0,an*1.0+1.0,.0),1.0,(u-.12)/.75);jour();cle_(p,(-1,-3,2.6),110);eclaire(RIM,tuple(L_(-3,-9,6)),tuple(L_(1,-4,3)),'#ffcf9a',420,2);cadre(tuple(L_(mix(-5.2,-3.6,u),mix(-10.6,-11.4,u),mix(6.4,4.8,u))),tuple(L_(mix(-1.8,.8,u),-4.6,mix(4.8,3.9,u))),56,mix(.22,-.10,u),f=8,t=t,tremble=.7)
@plan_('eclairs',COMB,HT)
def _(u,s,t):
    """trois coups en une seconde"""
    n=min(2,int(s/.333));q=(s-n*.333)/.333;sg=(1,-1,1)[n];a=ss(0,.45,q);p=L_((.9,-.5,.5)[n]+.2*a*sg,-5.7,0);G.pose(tuple(p),PI-.3*sg,t,tors=mix(.7,-.7,a)*sg,pen=.18,tete=(.2,0,0));[G.pied(k,(w*.8,(-.7 if (k+n)%2 else .7),0)) for k,w in enumerate((-1,1))];G.main(1,(mix(1.4,-.3,a) if sg>0 else mix(-.3,1.5,a),-1.45,mix(2.3,.7,a)),(1,.4,-.4));G.main(0,(mix(.7,-.9,a) if sg>0 else mix(-.9,.8,a),-1.4,mix(2.1,.6,a)),(-1,.4,-.4));G.tenir(1,'prise');G.tenir(0,'prise');th=mix(1.5,-1.2,a)*sg;epee(G,1,(math.sin(th),.65,math.cos(th)*.8));arc(n,p+[0,.9,1.55],(.35*sg,-sg*.75+PI*(n==1)*0,.0),1.05,q*1.05);[arc(k,LOIN,(0,0,0),.01) for k in range(3) if k!=n];face_T(s,t,.0,-3.0+.35*math.sin(s*19),3.1,.5+.5*math.sin(s*20),.2+.18*math.sin(s*19),.12*math.sin(s*19),(.3*math.sin(s*15),.2));etinc(q*.333-.06,L_((-.6,.7,0)[n],-4.4,2.4),8,30,dirn=(0,-1,.4),gr=n+11);G.mine();bon(-.3,.4*sg,0);jour();contre(p,(-2,-3,2.2),130,'#ffd9a8');cadre(tuple(L_((1.6,-1.8,1.0)[n],(-10.4,-10.2,-9.6)[n]+.4*q,(1.1,1.5,.7)[n])),tuple(L_(0,-4,(2.2,2.1,2.3)[n])),(52,50,54)[n],(.12,-.14,.05)[n],f=7,t=t,tremble=1.)
@plan_('coup',COMB,HT)
def _(u,s,t):
    """le coup final : il la traverse"""
    a=ss(.30,.46,s);x=mix(1.95-.25*ss(0,.3,s),-1.75-.3*ss(.46,1.2,s),a);p=L_(x,-5.6,0);G.pose(tuple(p),-PI/2,t,haut=-.55,pen=mix(.25,.55,a),tete=(.35,0,0));[G.pied(k,(w*.55,mix(-1.1,-1.5,a) if k else mix(1.1,1.4,a),0)) for k,w in enumerate((-1,1))];G.main(1,(1.55,mix(.9,-1.0,a),mix(.3,.9,a)),(1,.5,-.3));G.tenir(1,'prise');G.main(0,(-1.5,.8,.2),(-1,.8,0));epee(G,1,(mix(.95,-.95,a),mix(-.25,-.2,a),mix(.1,.22,a)));face_T(s if s<.4 else .4,t if s<.4 else 0,.0,-4.3,3.0,.8,.15,0,(-.4 if s<.38 else .4,.1));arc(0,L_(-.3,-6.0,-3.0),(0,.16,.0),2.2,(s-.36)/.36);arc(1,L_(0,-5.7,2.2),(0,PI/2+.12,0),1.9,(s-.34)/.7) if 0 else None;etinc(s-.40,L_(0,-5.2,2.5),12,dirn=(-1,-.4,.3),gr=21);G.mine(ouv=.7,bouche='dents',sa=1.);bon(-.7,0,0);jour(1.2);cle_(p,(-1,-3.2,1.6),100);cadre(tuple(L_(mix(.3,-.2,u),mix(-14.0,-13.4,u),mix(1.0,1.2,u))),tuple(L_(mix(.15,-.25,ss(.2,.7,u)),-4.8,2.05)),54,mix(-.06,.05,u),f=9,t=t,tremble=.5)
@plan_('pause',COMB,HT)
def _(u,s,t):
    """dos a dos, plus un bruit"""
    p=L_(-1.35,-8.4,0);G.pose(tuple(p),-PI/2+.95,t,haut=-.22,tete=(.02,.12,.05));[G.pied(k,(w*.62,-.8*w,0)) for k,w in enumerate((-1,1))];G.main(1,(1.6,-.35,.2),(1,.7,-.2));G.tenir(1,'prise');epee(G,1,(-.35,-.75,-.38));G.main(0,(-1.5,0,-.1));G.mine(ouv=.38 if s<.8 else .0,bouche='plat',sa=.4);bon(.05,.1,0);T.pose(tuple(L_(1.5,-3.6,3.0-.10*ss(.5,1,u))),.15,.1+.12*ss(.6,1,u),.10*ss(.5,1,u),.5,.0,[tuple(L_(*q)) for q in PT(1.5,-3.6,0,0,0)],(.0,-.3));jour(1.);cle_(p,(-1.6,-2.6,1.5),75);cadre(tuple(p+[mix(-.15,.0,u),-3.7,1.30]),tuple(p+[.50,0,1.45]),46,.0,f=3.4,t=t,tremble=.05)
@plan_('explose',COMB,HT)
def _(u,s,t):
    p=L_(-1.2,-9.2,0);G.pose(tuple(p),.15,t,tete=(.0,.0,.08));G.main(1,(1.25,-.5,1.95),(1,.5,-.2));G.tenir(1,'prise');epee(G,1,(.30,.55,.80));G.main(0,(-1.4,-.4,.3),(-1,.8,0));G.mine(ouv=.55*cl(s,2.0),bouche='coin',sod=.6,sa=.2,rx=-.1);bon(-.55*ss(.1,.25,s)*(1-ss(.5,1,s)),.2,0);c=.08;q=max(0,s-c);T.pose(tuple(L_(1.3,-3.6,3.0)) if s<c else LOIN,.15,.2,.1,.8,0,[tuple(L_(*z)) for z in PT(1.3,-3.6,0,0,0)]);eclate(q,L_(1.3,-3.6,3.0),13,72,.62) if s>=c else None;etinc(q*.7 if s>=c else -1,L_(1.3,-3.6,3.0),13,gr=31);pouss(q*.6 if s>=c else -1,L_(1.3,-3.6,2.0),2.6);jour(1.2);eclaire(RIM,tuple(L_(1.3,-3.8,3.0)),tuple(p+[0,0,1.2]),'#ffb04a',900*math.exp(-q*3)+80,1.);cle_(p,(-1.8,-2.8,1.6),80);cadre(tuple(p+[mix(.1,.25,u),mix(-3.6,-3.9,u),mix(1.05,1.10,u)]),tuple(p+[.42,0,1.38]),50,mix(.03,-.03,u),f=5,t=t,tremble=.5)
@plan_('desole',FINA,HT)
def _(u,s,t):
    p=L_(-.6,-6.4,0);a=ss(.0,.30,s);G.pose(tuple(p),.10,t,tete=(.04,.05,mix(0,.16,a)),cote=.05*a);G.main(1,(1.62,.30,mix(1.2,2.0,a)),(1,.6,-.8));G.tenir(1,'prise');epee(G,1,(-.62,.35,mix(.9,.52,a)));G.main(0,(-1.45,.1,.45),(-1,.8,0));G.mine(ouv=(.62 if s<1.2 else .9)*cl(s,1.7),sod=.65,sa=.1,rx=0 if s<1.25 else .8,**dit(t,'coin'));bon(.05,.15*math.sin(s*2.4),0);eclate(1.2+s*.55,L_(1.3,-3.6,3.0),8,40,.8);jour();cle_(p,(-1.9,-3.0,1.7),85);k=ss(0,1,u);cadre(tuple(p+[mix(.35,.05,k),mix(-3.5,-2.9,k),1.45]),tuple(p+[.05,0,1.46]),38,mix(-.03,.03,k),f=3.2,t=t)
POR=L_(13.6,-1.35,0)
@plan_('porte',FINA,HT,hs='GA')
def _(u,s,t):
    a=ss(.05,.75,s);W_['porte'].rotation_euler=(0,0,-1.75*a);A.pose(tuple(L_(13.6,mix(1.6,-1.05,ss(.45,1.25,s)),0)) if s>.25 else LOIN,-.35,t,tete=(0,0,0));A.main(1,(1.6,-.7,1.1));A.tenir(1,'ouvert');A.mine(ouv=.8,bouche='plat');p=L_(10.4,-5.4,0);G.pose(tuple(p),PI-.62,t,pen=.05,tete=(.02,0,.06));G.main(1,(1.55,-.1,.0));G.tenir(1,'prise');epee(G,1,(-.55,-.55,-.42));G.mine();G.main(0,(-1.45,-.3,.2));jour(.6);eclaire(RIM,tuple(L_(13.6,-.3,2.0)),tuple(L_(12.6,-6,.5)),'#ffc26a',260*a,1.6);cle_(p,(-2,-2.6,1.8),70);cadre(tuple(L_(mix(9.0,9.5,u),mix(-9.4,-8.6,u),1.55)),tuple(L_(12.0,-2.5,1.55)),44,.0,f=5,t=t,net=5)
def alma(p,rz,s,t,**k):A.pose(tuple(p),rz,t,**k);A.main(0,(-.62,-1.05,.55),(-1,.4,-.5));A.main(1,(.50,-1.12,.42),(1,.4,-.5));[A.tenir(i,'prise') for i in(0,1)]
@plan_('vieille',FINA,HT,hs='A')
def _(u,s,t):
    p=L_(13.3,-2.6,0);alma(p,-.12,s,t,pen=.10,tete=(-.10*(1-ss(.0,.35,s))+.04,.0,.05));W_['porte'].rotation_euler=(0,0,-1.75);A.mine(ouv=mix(.35,.88,ss(.0,.35,s))*cl(s,1.6),so=.15,sa=-.45,**dit(t,'sourire'));jour(.5);cle_(p,(-1.8,-2.8,1.7),85);contre(p,(1.0,2.0,2.4),150,'#ffc26a');k=ss(0,1,u);cadre(tuple(p+[mix(-.5,-.15,k),mix(-4.4,-3.0,k),1.48]),tuple(p+[0,0,mix(1.30,1.42,k)]),mix(40,36,k),.02,f=3,t=t)
@plan_('combien',FINA,HT)
def _(u,s,t):p=L_(11.2,-5.6,0);G.pose(tuple(p),.55,t,tete=(.0,.10,-.05),pen=-.03);G.main(1,(1.5,.0,-.15));G.main(0,(-1.45,-.1,-.15));epee(G,1,(.35,-.45,-.80)) if 0 else None;G.tenir(1,'prise');epee(G,1,(.45,.30,-.42));G.mine(ouv=1.28,pup=.62,so=.55,sa=-.75,rx=.25,**dit(t,'vague'));bon(.05,.05,0);jour(.6);cle_(p,(-1.2,-3.0,1.6),80);k=ss(0,1,u);cadre(tuple(p+[mix(.8,.6,k),mix(-3.2,-2.5,k),1.45]),tuple(p+[.0,0,1.45]),36,-.02,f=3,t=t)
@plan_('soixante',FINA,HT,hs='A')
def _(u,s,t):p=L_(13.3,-2.6,0);alma(p,-.12,s,t,pen=.10,tete=(.02-.10*ss(.9,1.3,s),0,.09));W_['porte'].rotation_euler=(0,0,-1.75);A.mine(ouv=(.70 if s<1.0 else .45)*cl(s,1.9),so=.05,sa=-.55,larme=.6,**dit(t,'triste'));jour(.5);cle_(p,(-1.8,-2.8,1.7),80);contre(p,(1.0,2.0,2.4),150,'#ffc26a');cadre(tuple(p+[-.12,mix(-2.5,-2.1,u),1.50]),tuple(p+[.0,0,1.47]),34,.0,f=2.6,t=t,tremble=.08)
@plan_('endormi',FINA,HT,hs='GA')
def _(u,s,t):
    q=L_(5.4,-6.2,0);p=L_(3.5,-6.0,0);a=ss(1.15,1.6,s);A.pose(tuple(q),PI-1.10*(1-a)+.35*a-.0,t,pen=.10,tete=(mix(.0,.35,a),0,.0));A.main(0,(-1.0,-.9,.5),(-1,.4,-.5));A.main(1,(mix(.5,.85,a),mix(-1.1,-1.45,a),mix(.4,2.15,a)),(1,.4,-.6));A.tenir(1,'index' if a>.3 else 'repos');A.mine(**dit(t,'plat'),ouv=.8);G.pose(tuple(p),PI+1.0*(1-a)-.2*a,t,tete=(.42*a,0,0));G.main(0,(-1.5,.0,-.1));G.tenir(0,'prise');epee(G,0,(-.25,-.35,.85),.2);G.mine();jour(1.);contre((q+p)/2,(-1,-3.4,2.8),150,'#ffd9a8',2);k=ss(0,1,u);cadre(tuple(L_(mix(4.45,4.3,k),mix(-13.4,-15.6,k),mix(1.5,1.2,k))),tuple(L_(mix(4.45,3.6,k),-3,mix(1.9,5.6,ss(.3,1,u)))),mix(44,58,k),mix(0,.04,k),f=7,t=t,net=mix(5,9,k))
@plan_('quica',FINA,HT)
def _(u,s,t):p=L_(3.5,-6.4,0);G.pose(tuple(p),.55,t,tete=(.0,.15,.16));G.main(1,(1.5,.0,-.1));G.main(0,(-1.5,.0,-.1));G.tenir(0,'prise');epee(G,0,(-.22,.15,.95));G.mine(ouv=1.0,ouvd=.8,sod=.85,so=.2,rx=.4,**dit(t,'plat'));bon(0,.1,0);jour(.7);cle_(p,(-1.2,-3,1.6),80);cadre(tuple(p+[mix(.5,.42,u),mix(-2.7,-2.4,u),1.42]),tuple(p+[0,0,1.44]),38,.03,f=3,t=t)
@plan_('ou',FINA,HT,hs='A')
def _(u,s,t):p=L_(5.6,-6.0,0);b=ss(1.7,2.2,s);A.pose(tuple(p),-.62,t,pen=.10+.08*b,tete=(.0,.05,.04));A.main(1,(.55,mix(-1.1,-1.7,b),mix(.45,1.35,b)),(1,.4,-.5));A.tenir(1,'index');A.main(0,(-1.2,-.7,.3),(-1,.4,-.5));A.mine(ouv=mix(.95,1.30,b)*cl(s,2.2),pup=mix(.8,.5,b),so=.25+.4*b,sa=mix(-.4,-.7,b),rx=-.45,ry=mix(-.5,.0,b),**dit(t,'plat'));jour(.7);cle_(p,(-2.0,-2.6,1.6),85);contre(p,(1.6,2,2.4),140,'#ff9a5a');k=ss(0,1,u);cadre(tuple(p+[mix(-1.5,-1.0,k),mix(-3.4,-1.95,k),1.48]),tuple(p+[mix(-.05,.0,k),0,mix(1.36,1.46,k)]),mix(40,34,k),mix(.0,-.06,k),f=3,t=t,tremble=mix(.1,.5,k))
@plan_('quelle',FINA,HT)
def _(u,s,t):
    p=L_(3.5,-6.4,0);a=ss(.0,.22,s);G.pose(tuple(p),.30,t,tete=(.0,-.1,.05));[G.main(i,(w*mix(1.5,1.05,a),mix(-.2,1.05,a),mix(.2,.05,a)),(w,.8,-.2)) or G.tenir(i,'prise') for i,w in enumerate((-1,1))];EPEE.location=tuple(p+[mix(-.5,-.28,a),mix(-.3,.42,a),mix(.9,.80,a)]);Heros._sg(EPEE,Vector((mix(-.3,.42,a),.10,1)).to_track_quat('Z','Y'));G.mine(ouv=1.05,rx=.95 if s>.25 else 0,ry=-.5,so=.55,sod=.7,sueur=(s*.9)%1,**dit(t,'coin'));bon(0,.2*math.sin(s*7),0);jour(.7);cle_(p,(-1.6,-3,1.7),85);cadre(tuple(p+[mix(.2,.1,u),mix(-4.6,-4.3,u),1.35]),tuple(p+[.08,0,1.62]),48,-.02,f=4,t=t)
def duo(s,t,y=-7.4,rec=0.):
    p,q=L_(1.0,y,0),L_(2.7,y+.1,0);G.pose(tuple(p),PI+.1,t,tete=(.55,0,0),pen=-.10-.05*rec);A.pose(tuple(q),PI-.1,t,tete=(.50,0,0),pen=-.06);G.main(0,(-1.5,.1,.3),(-1,.8,0));G.main(1,(1.5,.2,.2));G.tenir(1,'prise');epee(G,1,(-.55,-.25,-.42));A.main(0,(-1.45,-.4,.5));A.main(1,(1.4,-.3,.6));return p,q
@plan_('oeil',ROU,HE+('garde',),hs='GA')
def _(u,s,t):
    """le cadran s'ouvre"""
    duo(s,t);g=float(np.interp(s,[0,.75,.95,1.15,1.3,2.2,3.3],[0,0,.16,.06,.12,.72,.80]));W_['pau'][0].rotation_euler=(-g,0,0);W_['pau'][1].rotation_euler=(.55*g,0,0);r=.10*math.sin(max(0,s-1.4)*3)*(1-ss(2.4,2.9,s));W_['globe'].rotation_euler=(mix(-.35,.32,ss(2.2,2.8,s)),0,r);FX.update(pup=mix(.36,.15,ss(2.7,2.95,s)),lueur=mix(.25,.62,ss(.9,2.2,s)));eclaire(DIAL,tuple(L_(0,-3,22)),tuple(L_(1.5,-9,0)),'#ff9a4a',mix(500,3600,ss(.9,2.2,s)),26);contre(L_(1.8,-7.4,0),(-2,-3.4,2.6),110,'#ffb070',2);eclate(.35+s*.5,L_(0,-1.5,ZC-ZL+16),6,40,1.) if s>.8 else None;k=ss(0,1,u);cadre(tuple(L_(mix(2.2,2.6,k),mix(-12.4,-21.5,k),mix(.9,.35,k))),tuple(L_(mix(1.2,.9,k),0,mix(6.5,19.5,ss(.05,.6,u)))),mix(62,72,k),mix(.0,.05,k),f=11,t=t,net=mix(5,20,ss(.1,.4,u)),tremble=.8)
@plan_('midi',ROU,HE+('garde',),hs='GA')
def _(u,s,t):
    aig(1.12*ss(.30,.36,s)-.12*ss(.36,.46,s));duo(3.3+s,t,rec=1);b=bo(t);W_['pau'][0].rotation_euler=(-.80+.10*ss(.0,.2,b),0,0);W_['pau'][1].rotation_euler=(.60-.10*b,0,0);W_['globe'].rotation_euler=(.30+.012*math.sin(s*9),0,.02*math.sin(s*7));FX.update(pup=mix(.17,.075,ss(.30,.45,s)),lueur=.62+.3*b);eclaire(DIAL,tuple(L_(0,-3,22)),tuple(L_(1.5,-9,0)),'#ff9258',3600,26);contre(L_(1.8,-7.4,0),(-2,-3.4,2.6),110,'#ffb070',2);k=ss(0,1,u);cadre(tuple(L_(mix(2.0,1.8,k),mix(-31,-23.5,k),mix(6.0,8.2,k))),tuple(L_(mix(.4,.2,k),0,mix(18.5,22,k))),mix(74,66,k),mix(-.03,.03,k),f=16,t=t,net=26,tremble=.7)
@plan_('oups',ROU,HE,hs='GA')
def _(u,s,t):
    aig(1);p,q=L_(.35,-9.6,0),L_(1.75,-9.4,0);a=ss(.0,.22,s);G.pose(tuple(p),mix(1.2,.12,a),t,tete=(.05,.05,.08));A.pose(tuple(q),-.45,t,tete=(.0,-.35,.0),pen=.08);G.main(1,(1.35,-.4,.9),(1,.5,-.2));G.tenir(1,'prise');epee(G,1,(-.30,.40,.85));G.main(0,(-.35,-1.02,2.25),(-1,.1,-.6),(-.8,0,0));G.tenir(0,'prise' if s<9 else 'ouvert');G.main(0,(-1.5,.1,-.1));G.mine(ouv=1.2*cl(s,2.2),pup=.6,so=.5,sa=-.7,rx=.0,sueur=(s*.8)%1,**dit(t,'dents'));A.mine(ouv=.62,rx=-.8,bouche='plat',sa=.8,so=-.1);bon(0,.1,0);W_['pau'][0].rotation_euler=(-.80,0,0);W_['pau'][1].rotation_euler=(.60,0,0);W_['globe'].rotation_euler=(.40,0,0);FX.update(pup=.085,lueur=.7);eclaire(DIAL,tuple(L_(0,-3,22)),tuple(L_(1.5,-9,0)),'#ff9258',3600,26);cle_(p,(-1.2,-2.8,1.2),75,'#ffc090');k=ss(0,1,u);cadre(tuple(L_(mix(1.1,1.05,k),mix(-14.0,-13.7,k),mix(.45,.40,k))),tuple(L_(mix(1.0,1.0,k),-9.4,mix(3.1,2.95,k))),mix(76,74,k),.02,f=9,t=t,net=3.6,tremble=.5)
PLANS_['noir']=None
# ---------- moteur
CH=lambda hs:[dict(G=G,J=J,A=A)[c] for c in hs]
def prepare(p):
    [setattr(o,'hide_render',True) for g in GR.values() for o in g];[setattr(o,'hide_render',False) for g in p['gr'] for o in GR[g]];neutre(p);lumiere(p['L'])
def pose_(p,f):
    n=max(1,p['f1']-p['f0']-1);s=(f-p['f0'])/FPS;p['f'](min(1.03,max(-.03,(f-p['f0'])/n)),s,f/FPS);return dict(FX),[dict(h.vis) for h in(G,J,A)],[(o.data.energy,tuple(o.data.color),o.data.size,o.hide_render) for o in(KEY,RIM,DIAL,DIAL2)],[getattr(h,'tenue',[None,None])[:] for h in(G,J,A)]
def applique(e):
    fx,vis,li,te=e;W_['pup'].default_value=fx['pup'];W_['lueur'].default_value=fx['lueur']
    for h,v,q in zip((G,J,A),vis,te):h.vis=v;h.peint();[h.tenir(i,x) for i,x in enumerate(q) if x]
    for o,(en,co,sz,hd) in zip((KEY,RIM,DIAL,DIAL2),li):o.data.energy=en;o.data.color=co;o.data.size=sz;o.hide_render=hd
def main():
    P=plans();mode=sys.argv[1];t0=time.time();monde();print('monde',round(time.time()-t0,1),flush=True);es=mode=='essai';w,h,sp=int(os.environ.get('LARG',360 if es else 576)),int(os.environ.get('HAUT',640 if es else 1024)),int(os.environ.get('ECH','3'));moteur(w,h,sp,not es);S.render.fps=FPS;S.render.motion_blur_shutter=.55;S.cycles.denoising_prefilter='FAST';S.cycles.max_bounces=3;S.render.threads_mode='FIXED' if 'FILS' in os.environ else 'AUTO';S.render.threads=int(os.environ.get('FILS','4'));X=f'{TMP}/ai'+('e' if es else '');os.makedirs(X,exist_ok=True);V={a.split(':')[0]:a for a in sys.argv[2:]};k0=set(id(o) for g in GR.values() for o in g)
    if os.environ.get('SENS')=='-1':P=P[::-1]
    for q in P:
        n=q['nom']
        if (V and n not in V) or not PLANS_.get(n):continue
        p={**PLANS_[n],**q};f0,f1=p['f0'],p['f1'];fs=list(range(f0,f1))
        if es:a=V.get(n,'');fs=[round(f0+float(x)*(f1-1-f0)) for x in (a.split(':')[1].split(',') if ':' in a else ['.6'])]
        elif all(os.path.exists(f'{X}/{f:04d}.jpg') for f in fs):continue
        ob=[*ACT,*T.q,*[o for h in(G,J,A) for o in[*h.objs,*h.tq_extra]],*[x for v in VIL for x in v[0]],*[v[0] for v in PIG]]
        for o in ob:o.animation_data_clear()
        _cd.animation_data_clear();prepare(p);E={};HS=CH(p['hs'])
        if not es:
            pl=[o for v in VIL for o in v[0]]+[v[0] for v in PIG] if 'foule' in p['plus'] else []
            for f in range(f0-1,f1+1):
                E[f]=pose_(p,f);cles(HS,f,[*ACT,*pl]);[o.keyframe_insert('rotation_quaternion',frame=f) for o in[*T.q,EPEE]];_cd.keyframe_insert('lens',frame=f);_cd.dof.keyframe_insert('focus_distance',frame=f)
            lineaire()
        for f in fs:
            q_=f'{X}/{f:04d}.jpg' if not es else f'{X}/{n}_{f:04d}.jpg'
            if not es and os.path.exists(q_):continue
            t0=time.time()
            if es:E[f]=pose_(p,f)
            else:S.frame_set(f)
            applique(E[f]);S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=97;S.render.filepath=q_+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(q_+'.tmp.jpg',q_);print(n,f,round(time.time()-t0,1),flush=True)
if __name__=='__main__':main()
