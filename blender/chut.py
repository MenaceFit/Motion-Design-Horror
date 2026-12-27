"""« Chut ». python chut.py temps | essai plan[:u,u] ... | rendu [plans]   (STUDIO_TMP, LARG, HAUT, ECH, FILS)"""
from colosse import *
import json,time
from colosse import _cd
FPS=30;FX={};PLANS=[]
def plan_(nom,dur,L,sub=(),son=(),hs=1):
    def deco(f):PLANS.append(dict(nom=nom,dur=dur,L=L,sub=[list(x) for x in sub],son=[list(x) for x in son],hs=hs,f=f));return f
    return deco
MAT=dict(ciel=['#e6eef0','#a6d4f0','#3f97e4','#1452b4'],sol=((-.66,-.60,.50),'#ffd89c',6.2,.6),halo=('#ffe9b8',.10,0),brume=('#cde6f6',90,.20,.75),amb=.62,expo=.02)
CONTRE=dict(MAT,sol=((-.80,.25,.34),'#ffd08a',6.5,.6),halo=('#ffe2a0',.55,1.2),amb=.75)
FIGE=dict(ciel=['#cfdce6','#93b4d0','#4c7fb4','#284f86'],sol=((-.66,-.60,.50),'#ffe6c8',3.2,2),halo=('#fff',0,0),brume=('#b8cfe0',80,.28,.8),amb=.55,expo=-.05)
ROUGE=dict(ciel=['#ffb066','#f06a52','#a34a86','#4a3a8c'],sol=((-.80,-.56,.24),'#ff8a48',5.0,1),halo=('#ff8a3a',.35,.5),brume=('#d0584a',80,.25,.8),amb=1.25,expo=.32)
NUITR=dict(ROUGE,ciel=['#ff8a4a','#c23c55','#4c1f58','#150d30'],sol=((-.86,.30,.10),'#ff6a30',4.2,1),halo=('#ff7a3a',.4,.6),brume=('#a83a4c',90,.20,.72),amb=.5,expo=.3)
D0,RZ=pose_sur(12.,74.);D0=np.array([12.,float(D0[1])+.35,74.]);RZ*=.55;_R=rot(0,0,RZ)
def P_(x,y,z):return D0+_R@np.array([x,y,z],float)
def reveil():
    r=vide('rev');b=Bati();O=mat('#ffc23d',.18,met=1);Rg=mat('#e02f2b',.28,coat=.8);N=mat('#1d1822',.4);b.met(lathe([(0,-.13),(.30,-.13),(.36,-.08),(.375,.0),(.36,.10),(.33,.135),(.29,.14),(.285,.11),(0,.11)],48),Rg,(0,0,0),(PI/2,0,0),v=0);b.met(tube([(.325*math.cos(a),-.135,.325*math.sin(a)) for a in np.linspace(0,2*PI,49)],.028,8,False),O,v=0);b.met(cyl(.29,.29,.02,44,.004),mat('#fffaf0',.4,emit=.15),(0,-.10,0),(PI/2,0,0),v=0)
    for i in range(12):a=PI/2-i*PI/6;b.met(boite(.022 if i%3 else .034,.012,.05 if i%3 else .075,.004,1),N,(.245*math.cos(a),-.125,.245*math.sin(a)),(0,PI/2-a,0),v=0)
    for q in(-1,1):b.met(tube([(q*.18,.0,-.30),(q*.27,-.02,-.44)],.035,8),O,v=0);b.met(tube([(q*.17,0,.32),(q*.21,0,.42)],.022,6),O,v=0)
    b.met(tube(courbe((-.22,0,.50),(-.12,0,.70),(.12,0,.70),(.22,0,.50),n=6),.02,8),O,v=0);b.fin('rev_c',r);cl=[]
    for q in(-1,1):o=vide('cloche%d'%q,r,(q*.215,0,.42));b=Bati();b.met(lathe([(.165,0),(.17,.02),(.15,.09),(.09,.145),(0,.16)],32),O,(0,0,0),(0,q*.42,0),v=0);b.met(sph(.03,10),O,(q*.07,0,.155),v=0);b.fin('cl',o);cl.append(o)
    m=vide('marteau',r,(0,0,.36));b=Bati();b.met(tube([(0,0,0),(0,0,.16)],.014,6),N,v=0);b.met(sph(.045,12),N,(0,0,.19),v=0);b.fin('mar',m);ai=[]
    for L,w,n in((.15,.03,'h'),(.23,.02,'m')):o=vide('aig'+n,r,(0,-.135-.01*(n=='m'),0));b=Bati();b.met(boite(w,.012,L,.005,1),N,(0,0,L/2-.02),v=0);b.met(sph(.026,10,(1,.5,1)),Rg,v=0);b.fin('a'+n,o);ai.append(o)
    return r,cl,m,ai
def coq():
    r=vide('coq');Bl=mat('#fffaf0',.8,'enduit',1.2,.3,.1,sheen=.4);Rg=mat('#e3262c',.5,coat=.2,sss=.1);J=mat('#f4a51f',.5);b=Bati();b.met(sculpte([D3(boite(.62,.85,.62,.22,4),(0,.05,.55)),D3(boite(.42,.42,.62,.16,4),(0,-.24,.95))]+[meche_((x*.4,.35,.75),(x*.9,.78,1.05+.12*k),(x*1.1,.92,.62+.3*k),.12) for k in range(3) for x in(-.25,0,.25)],.035,3,.012,5),Bl,v=0)
    for i,(y,h) in enumerate(((-.38,.16),(-.26,.22),(-.12,.20),(.0,.13))):b.met(sph(.11,12,(.5,.8,1.5)),Rg,(0,y,1.27+h*.3),v=0)
    for q in(-1,1):b.met(sculpte([D3(sph(.24,14,(.35,1.1,.8)),(q*.33,.08,.58))],.035,2),Bl,v=0,c=.9);b.met(tube([(q*.14,.02,.28),(q*.14,.0,.05)],.03,6),J,v=0);[b.met(tube([(q*.14,0,.04),(q*.14+k*.08,-.16,.02)],.025,6),J,v=0) for k in(-1,0,1)]
    b.fin('coq_c',r);t=vide('coq_t',r,(0,-.24,1.05));b=Bati();b.met(tube([(0,-.20,-.02),(0,-.50,-.06)],[.10,.03],10),J,v=0);b.met(sph(.075,10,(.7,.6,1.4)),Rg,(0,-.24,-.22),v=0)
    E_=mat('#2f6fd0',.8,'maille',.6,.4,.1,sheen=.4);[b.met(tube([(.10*math.cos(a),-.30-.055*k,-.03+.10*math.sin(a)) for a in np.linspace(0,2*PI,21)],.034,8,False),E_,v=0) for k in range(3)];b.met(sph(.055,10),E_,(0,-.38,.13),v=0)
    for q in(-1,1):b.met(sph(.075,10,(1.6,.5,.8)),E_,(q*.13,-.37,.13),(0,-q*.4,0),v=0);b.met(tube([(0,-.38,.13),(q*.10,-.44,-.02),(q*.15,-.44,-.20)],.028,6),E_,v=0)
    for q in(-1,1):b.met(sph(.10,16,(.45,1,1.1)),mat('#ffffff',.2,coat=1),(q*.19,-.13,.10),v=0);b.met(sph(.048,12,(.5,1,1)),mat('#120c12',.1,coat=1),(q*.232,-.155,.10),v=0)
    b.fin('coq_te',t);return r,t
def villageois(g,choc):
    """habitant d'une seule piece, en pyjama et bonnet"""
    R=random.Random(g);c=['#e86a5a','#5a8fd8','#f0b63a','#6fb58a','#b07ac8','#f3efe2'][g%6];c2=['#fdf3df','#d8322f','#2f5fae'][g%3];P=mat(['#f3c19a','#c98a5e','#8a5638','#f6d3b4'][g%4],.45,sss=.1);T=mat(c,.85,'toile',.6,.3);U=mat(c2,.85,'maille',.6,.4);b=Bati();b.met(tissu(2.0,1.05,2.1,.2,10,.03,1.1,g),T,(0,0,3.0))
    for q in(-1,1):b.met(tissu(.92,.95,1.75,.16,8,.03,1.2,g+q),T,(q*.5,0,1.05),c=.9);b.met(boite(.9,1.25,.42,.16,3),U,(q*.5,-.14,.22));a=1.2 if choc else .25;b.met(tube(courbe((q*1.15,0,3.8),(q*1.65,-.25,3.1),(q*(1.35 if choc else 1.55),-.6,3.9 if choc else 2.3),n=6),.36,10),T);b.met(sph(.28,12),P,(q*(1.33 if choc else 1.55),-.68,4.15 if choc else 2.05))
    b.met(boite(1.36,1.22,1.36,.21,4),P,(0,0,4.75),v=0);b.met(lathe([(0,0),(.88,0),(.96,.1),(.94,.3),(.8,.4),(.72,.8),(.4,1.3),(.15,1.7),(0,1.75)],24),U,(0,.03,5.22),v=0);b.met(sph(.22,10),mat('#fdf3df',.9,sheen=.5),(0,.03,7.0),v=0)
    if g%2:b.met(sculpte([D3(boite(1.46,1.0,.9,.2,3),(0,.18,4.95))],.1,2),mat(['#4a2c1c','#d9b060','#8d8d98'][g%3],.6),v=0)
    if g%4==2:b.met(sculpte([meche_((q*.1,-.66,4.45),(q*.4,-.74,4.42),(q*.7,-.66,4.25),.13) for q in(-1,1)],.05,2),mat('#efe9dc',.7),v=0)
    o=b.fin('vil%d%d'%(g,choc));e=dict(ouv=1.35,pup=.45,so=.8,sa=-.6,bouche='o',bo=.8) if choc else [dict(ouv=.45,bouche='sourire',so=.1),dict(ouv=.5,bouche='plat'),dict(ouv=0,bouche='sourire',so=.2)][g%3]
    p=f'{TMP}/vil{g}{int(choc)}.png';a=(np.clip(visage.dessine(**e)[::-1],0,1)*255+.5).astype('u1');visage.skia.Image.fromarray(a.copy(),visage.skia.ColorType.kRGBA_8888_ColorType,visage.skia.AlphaType.kUnpremul_AlphaType).save(p,visage.skia.kPNG);f=plan('vf%d%d'%(g,choc),1.66,1.66,decal(p),None,(0,-.63,4.80));f.location=(0,0,0);f.rotation_euler=(0,0,0)
    me=f.data;V=np.array([v.co for v in me.vertices]);V=V@rot(PI/2).T+[0,-.63,4.80];me.vertices.foreach_set('co',V.astype('f4').ravel());me.update();o.hide_render=f.hide_render=True;return o.data,me
def monde():
    global C,G,NU,VIL,REV,CLO,MARP,AIG,COQ,COQT,DEB,SOU,LOIN,ANIM,KEY,RIM,FEU,CARTON,RAB,GIR,PUFF
    C=Colosse();R=random.Random(11);mn,NU_c,NU_f=nuage_m();NU=(NU_c,NU_f);N=[]
    def range_(b,n):o=b.fin(n);o.hide_render=True;return o.data
    for g in range(5):b=Bati();b.met(nuage(g),mn,v=0);N.append(range_(b,'nu%d'%g))
    for i in range(270):a=R.uniform(0,2*PI);r=25+175*R.random()**.75;inst(R.choice(N),(r*math.cos(a),r*math.sin(a),-12+R.uniform(-2.5,2.5)),R.uniform(0,6),R.uniform(.9,2.0)*(1+r/150))
    for i in range(150):
        a=R.uniform(0,2*PI);r=R.uniform(210,900)
        if -.5<(a if a<PI else a-2*PI)<.4 and r<560:continue
        inst(R.choice(N),(r*math.cos(a),r*math.sin(a),-26+R.uniform(-6,4)),R.uniform(0,6),R.uniform(4,7)*(1+r/600))
    for i in range(90):a=R.uniform(-2.5,.5);r=R.uniform(215,620);inst(R.choice(N),(r*math.cos(a),r*math.sin(a),-26+R.uniform(-4,3)),R.uniform(0,6),(3.4*(1+r/500),3.4*(1+r/500),2.4))
    for i in range(16):a=.35+i*.4+R.uniform(-.1,.1);r=R.uniform(430,620);k=R.uniform(6,10);inst(R.choice(N),(r*math.cos(a),r*math.sin(a),R.uniform(-10,5)),R.uniform(0,6),(k,k,k*R.uniform(1.2,2.2)))
    M=[range_(maison(g),'mai%d'%g) for g in range(10)];VIL=[];VA=[villageois(g,False) for g in range(6)];VB=[villageois(g,True) for g in range(6)]
    def hab(p,rz,k,parent=None):
        g=R.randrange(6)
        for me in VA[g]:VIL.append((inst(me,p,rz,k),0))
        for me in VB[g]:VIL.append((inst(me,p,rz,k),1))
    rangs=[(86.5,0,15,5.6),(80,0,20,5.4),(73.5,0,22,5.2),(66.8,24,28,4.5),(59.5,24.5,29,4.8),(52,25,29.4,4.6),(45.5,23.5,29.5,4.8),(39,14.5,29,5.0),(32.6,12.5,27.6,5.0),(26,12.8,26,5.0),(19.5,12.4,24,4.9),(13,3.5,20,5.0),(6.3,0,16,5.2),(0,0,14,5.3),(-6,0,13,5.3)];b=Bati();pts=[]
    for i,(z,x0,x1,pas) in enumerate(rangs):
        L=np.arange(x0+(i%2)*1.6,x1,pas);X=sorted({round(float(q*x),2) for x in L for q in(-1,1)} if x0>0 or (i%2) else {round(float(q*x),2) for x in L for q in(-1,1)});prec=None
        for x in X:
            zz=z+R.uniform(-.9,.9);xx=x+R.uniform(-.5,.5)
            if abs(xx-12)<5.4 and 70<zz<77:prec=None;continue
            p,rz=pose_sur(xx,zz);k=R.uniform(1.0,1.22);c,s=math.cos(rz),math.sin(rz);p=p+np.array([-s*.1,c*.1,0])*-1;g=R.randrange(10);inst(M[g],p,rz,k)
            f=lambda u,v,w,p=p,c=c,s=s,k=k:p+k*np.array([c*u-s*v,s*u+c*v,w]);pts.append(f(0,-3.4,0))
            if R.random()<.75:hab(f(R.uniform(-1.3,1.3),-2.95,0),rz+R.uniform(-.5,.5),.30*k)
            if prec is not None and abs(prec[0][0]-f(-2.3,0,0)[0])<4.5:
                A,B=prec[1](2.1,-2.9,.0),f(-2.1,-2.9,.0)                                          # passerelle de planches
                for dy in(-.45,.45):corde_(b,A+[0,dy,.85],B+[0,dy,.85],.25,.03,BLA,8)
                n=max(3,int(np.linalg.norm(B-A)/.33))
                for j in range(n):u=(j+.5)/n;q=A+(B-A)*u-[0,0,.25*4*u*(1-u)];b.box(.28,1.1,.06,BOI(j%2),q,(0,-math.atan2(B[2]-A[2],B[0]-A[0]),math.atan2(B[1]-A[1],B[0]-A[0])),.01,v=.15)
            prec=(f(2.3,0,0),f)
    for z in(46.5,57.5):p,rz=pose_sur(.01,z);inst(M[int(z)%10],p+np.array([0,.6,0]),0,.95);hab(p+np.array([.8,-2.2,0]),.2,.28)
    for i in range(46):                                                                            # echelles, fanions entre niveaux
        a=R.choice(pts);q=[p for p in pts if 4.5<p[2]-a[2]<9 and abs(p[0]-a[0])<4.5]
        if q:c=R.choice(q);echelle(b,a+[.9,-.05,-.3],np.array([c[0]+.9,c[1]-.05,c[2]+.3]),.62)
    for i in range(34):
        a=R.choice(pts);q=[p for p in pts if abs(p[2]-a[2])<7 and 6<abs(p[0]-a[0])<20 and p[0]*a[0]>0]
        if q:fanions(b,a+[0,-.2,2.6],R.choice(q)+[0,-.2,2.6],R.uniform(1,2.4),i)
    for z,x in((39,15.3),(80,14),(6,9)):A,_=pose_sur(-x,z);B,_=pose_sur(x,z);fanions(b,A+[0,-3.5,2],B+[0,-3.5 if z!=39 else -3.5,2],2.,int(z)) if z!=39 else None
    b.fin('liens')
    ER=[range_(erable(g),'er%d'%g) for g in range(6)]                                              # foret : cheveux et sourcils
    for i in range(430):
        z=R.uniform(62,99.5)
        a=PI+R.uniform(-1,1)*1.72 if z<90 else R.uniform(-PI,PI)
        if z<90 and abs(math.sin(a))>.9 and R.random()<.3:continue
        p=surface(a,z);inst(R.choice(ER),p+[0,0,-.4],R.uniform(0,6),R.uniform(1.1,1.9))
    for q in(-1,1):
        for x in np.arange(3.8,23.5,1.15):p,rz=pose_sur(q*x,63.6-.018*(x-12)**2+R.uniform(-.4,.5));inst(R.choice(ER),p+[0,-.1,-.9],R.uniform(0,6),R.uniform(.52,.74)*(1-.012*abs(x-10)))
    # ---------- le balcon du livreur
    b=Bati()
    with b.pousse(tuple(D0),(0,0,RZ)):
        deck(b,8.2,4.6,2.5,3);garde_x=[(-4.1,-1.5),(1.5,4.1)];F_=mat('#fbf1dc',.6,'bois',.9,.2,.1)
        for x0,x1 in garde_x:
            for x in np.linspace(x0+.05,x1-.05,5):b.met(cyl(.05,.05,.95,10,.01),F_,(x,-4.5,0))
            for h in(.95,.5):b.met(tube([(x0,-4.5,h),((x0+x1)/2,-4.5,h-.01),(x1,-4.5,h)],.042,8),F_)
        for q in(-1,1):
            for h in(.95,.5):b.met(tube([(q*4.05,-4.5,h),(q*4.05,-2,h),(q*4.05,.4,h)],.042,8),F_)
            for y in(-3.2,-2,-.8):b.met(cyl(.05,.05,.95,10,.01),F_,(q*4.05,y,0))
        R2=random.Random(2)
        for i,(x,y,s) in enumerate(((3.1,-.6,.7),(3.5,-1.35,.5),(2.4,-.4,.55),(3.05,-.62,.45),(-3.6,-3.6,.5))):b.box(s,s*.85,s*.8,mat('#c99a62',.8,'enduit',1.4,.2,.15),(x,y,s*.4+(.56 if i==3 else 0)),(0,0,R2.uniform(-.4,.4)),.02);b.box(.07,s*.87,s*.82,mat('#e8d2a0',.5),(x,y,s*.4+(.56 if i==3 else 0)),(0,0,0),.01)
        for i in range(5):b.met(lathe([(0,0),(.14,0),(.19,.28),(.17,.3),(0,.26)],16),mat('#b8582f',.7),(-3.7,-2.9+i*.52,0));[b.met(sph(R2.uniform(.05,.10),8),mat(R2.choice(['#ff5a6e','#ffd23f','#5aa83f','#4f9a3a','#fff']),.6),(-3.7+R2.uniform(-.16,.16),-2.9+i*.52+R2.uniform(-.16,.16),.34+R2.uniform(0,.22))) for _ in range(14)]
    b.fin('balcon');inst(M[1],P_(-1.0,1.1,0),RZ,1.18);hab(P_(-3.2,-.9,0),RZ+.4,.32)
    # ---------- acteurs
    G=Heros('G','dormeur',vis=dict(taches=1,sourc='#2b1a1c'),mains=('repos','ouvert','index','prise'));REV,CLO,MARP,AIG=reveil();COQ,COQT=coq()
    CARTON=vide('carton');b=Bati();K_=mat('#d3a468',.85,'enduit',1.4,.25,.15)
    for x,y,w,l in((-.42,0,.03,.8),(.42,0,.03,.8),(0,-.4,.87,.03),(0,.4,.87,.03)):b.box(w,l,.6,K_,(x,y,.3),b=.008)
    b.box(.84,.8,.03,K_,(0,0,.02));b.fin('cart',CARTON);RAB=[]
    for q in(-1,1):o=vide('rab%d'%q,CARTON,(q*.42,0,.6));b=Bati();b.box(.42,.8,.025,K_,(-q*.21,0,0),b=.006);b.fin('rb',o);RAB.append(o)
    B=[]
    for g in range(5):
        b=Bati()
        if g<2:b.met(sculpte([D3(boite(1,.8,.7,.12,3),(0,0,0),(.3,.4,.2)),D3(boite(.7,.8,.6,.1,3),(.4,.2,.2),(.7,.1,.6))],.08,2,.06,2),C.mat[0],v=0)
        elif g==2:b.box(1.6,.26,.07,BOI(0),b=.015)
        elif g==3:[b.met(boite(.3,.4,.07,.03,1),mat('#d63f2e',.6),(i*.3-.3,0,0),(0,0,.1*i)) for i in range(3)]
        else:b.box(.6,.6,.6,mat('#c99a62',.8),b=.02)
        B.append(range_(b,'deb%d'%g))
    DEB=[(inst(B[0 if i%2==0 else i%5],(0,0,-200),0,1),random.Random(i)) for i in range(70)];PUFF=[inst(N[i%5],(0,0,-200),i,.2) for i in range(16)]
    LOIN=[]                                                                                        # les autres
    def copie(o,par):
        q=D.objects.new(o.name+'c',o.data);COL.objects.link(q);q.parent=par;q.location=o.location;q.rotation_euler=o.rotation_euler;q.scale=o.scale
        L=[q]
        for c in o.children:L+=copie(c,q)
        return L
    for an,ra,z,k in((-3.5,265,-30,1.1),(11.5,330,-42,1.25),(-15,390,-40,1.55),(4.5,600,-18,3.7)):
        a=math.radians(an);p=(3+ra*math.cos(a),-27+ra*math.sin(a),z);rz=PI+math.atan2(math.cos(a),-math.sin(a))+.10
        L=copie(C.r,None);r=L[0];r.location=p;r.rotation_euler=(0,0,rz);r.scale=(k,)*3;LOIN.append((r,[o for o in L if 'pa' in o.name and o.type=='EMPTY']))
        T=[i for i in D.objects if i.name.startswith('er') and i.data in ER and not i.hide_render and i.parent is None][:476]
        for o in T[::2]:q=D.objects.new('erl',o.data);COL.objects.link(q);q.parent=r;q.location=o.location;q.rotation_euler=o.rotation_euler;q.scale=o.scale*1.35
    KEY,RIM=[(lambda l,o:(setattr(o,'visible_camera',False),COL.objects.link(o),o)[2])(l:=D.lights.new(n,'AREA'),D.objects.new(n,l)) for n in('KEY','RIM')];FEU=lampe('#ffb050',0,(0,0,0),.1)
    ANIM=[REV,*CLO,MARP,*AIG,COQ,COQT,CARTON,*RAB,*C.pau,*C.yeux,*[o for o,_ in DEB],*PUFF,*[p for _,L in LOIN for p in L],CAM,KEY,RIM,FEU]
def eclaire(o,p,cible,c,e,t=1.):o.location=p;o.rotation_euler=(Vector(cible)-Vector(p)).to_track_quat('-Z','Y').to_euler();o.data.color=lin(c);o.data.energy=e;o.data.size=t;o.hide_render=e<=0
def neutre(p):
    for o in(REV,COQ,CARTON):o.location=(0,0,-300)
    for o,_ in DEB:o.location=(0,0,-300)
    for o in PUFF:o.location=(0,0,-300)
    for o in(KEY,RIM):eclaire(o,(0,0,-250),(0,0,-260),'#fff',0)
    FEU.data.energy=0;C.ouvre(0);G.root.location=(0,0,-300);G.mine();[G.tenir(i,'repos') for i in(0,1)];FX.clear();FX.update(eveil=0,lueur=.6,pup=.2,choc=0,loin=0,nu=.18,trou=0);[setattr(r,'hide_render',True) for r,_ in LOIN]
    for y in C.yeux:y.rotation_euler=(0,0,0)
    for _,L in LOIN:[setattr(q,'rotation_euler',(0,0,0)) for q in L]
    REV.rotation_euler=(0,0,0);REV.scale=(1,)*3;MARP.rotation_euler=(0,0,0);[setattr(c,'rotation_euler',(0,0,0)) for c in CLO];heure(6,59);G.root.rotation_mode='XYZ'
def heure(h,m):AIG[0].rotation_euler=(0,(h+m/60)*PI/6,0);AIG[1].rotation_euler=(0,m*PI/30,0)
def rev(p,r=(0,0,0),k=1.):REV.location=p;REV.rotation_euler=r;REV.scale=(k,)*3
def sonne(s,a=1.):MARP.rotation_euler=(0,.75*a*math.sin(s*95),0);[setattr(c,'rotation_euler',(0,.10*a*math.sin(s*95+q),0)) for q,c in enumerate(CLO)]
def bonnet(x=0,y=0,z=0):G.cas.rotation_euler=(x,y,z)
cl=lambda t,g=0:1 if (t+g)%2.7>.10 else .04
def chemin(T,P,u):
    """trajectoire lisse passant par P aux instants T"""
    P=np.array(P,float);return np.array([float(PC(T,P[:,k])(min(max(u,T[0]),T[-1]))) for k in range(P.shape[1])])
def souffle(s,k=1.,x0=0.):
    """l'air qui sort des narines"""
    for i,o in enumerate(PUFF):
        q=-1 if i%2 else 1;a=(s*.55+i*.0625*1.0)%1;o.location=(q*(3.6+a*9)+math.sin(i*2.1)*1.2*a,-31-34*a**.8,32-9*a-1.5*math.sin(i)*a);o.scale=(k*(.10+.62*a)*(1-a)**.35,)*3;o.rotation_euler=(a*2+i,i,a)
def debris(s,force=1.,z0=(56,90),x=(-6,28),y=(-34,-20)):
    for o,r0 in DEB:
        r=random.Random(r0.random() if False else int(o.name.split('.')[-1]) if '.' in o.name else 1);td=r.uniform(-1.6,1.6);q=s+td;p=np.array([r.uniform(*x),r.uniform(*y),r.uniform(*z0)]);v=np.array([r.uniform(-2,2),r.uniform(-5,-1),r.uniform(-1,3)])
        if q<0:o.location=(0,0,-300);continue
        o.location=p+v*q-np.array([0,0,4.9*q*q]);o.rotation_euler=(q*r.uniform(-5,5),q*r.uniform(-5,5),q*r.uniform(-4,4));o.scale=(r.uniform(.35,1.3)*force,)*3
def pendu(t,g,amp=.10,ry0=0.,bras=0):
    """suspendu d'une main au cil ; l'autre bras serre le reveil"""
    c=cil(g)+np.array([0,0,.06]);ry=ry0+amp*math.sin(t*3.1);rx=.06*math.sin(t*2.3+1);G.pose((0,0,0),0,t,tete=(.05,0,0));off=np.array([.62,-.1,5.62])*G.k;R=rot(rx,ry,0);G.root.rotation_euler=(rx,ry,0);G.root.location=tuple(c-R@off)
    G.main(1,(.62,-.1,3.55),(1,.2,0),rot_=None);G.tenir(1,'prise');G.main(0,(-.20,-.98,-.15),(-1,.1,-.6));G.tenir(0,'prise')
    for i,w in enumerate((-1,1)):G.pied(i,(w*.45,.25*math.sin(t*4+i*2.2)-.1,.10+.12*math.sin(t*4+i*2)))
    m=R@(np.array([-.32,-1.42,2.62])*G.k);rev(tuple(np.array(G.root.location)+m),(rx-.05,ry-.12,.08),.80);bonnet(.05*math.sin(t*3),.25*math.sin(t*3.1-1),0)
# ---------- LES PLANS
def L_(e):return e
@plan_('hook',2.6,MAT,[(.0,'On vit…'),(1.35,'sur quelqu’un.')],[(0,'souffle',.8),(.0,'montee',1),(1.35,'grave',1)],0)
def _(u,s,t):
    e=s/2.6;souffle(s,1.1);p=chemin([0,.22,.45,.62,1.05],[(8.5,-31,10),(6,-37,31),(-4,-55,54),(-3,-112,50),(0,-150,47)],e);c=chemin([0,.22,.45,.62,1.05],[(3.5,-14,22),(4,-19,41),(3,-18,58),(0,-8,47),(0,0,44.5)],e);cadre(p,c,float(PC([0,.45,.7,1.05],[64,58,46,43])(min(e,1.05))),float(PC([0,.3,.6,1.05],[.16,-.10,.02,0])(min(e,1.05))),f=11,t=t,tremble=.25)
@plan_('dort',1.8,CONTRE,[(.1,'Il dort'),(.75,'depuis mille ans.')],[(0,'souffle',1)],0)
def _(u,s,t):souffle(s+.8,1.35);cadre((mix(-70,-60,u),mix(-104,-97,u),mix(28,33,u)),(mix(-9,-6,u),-24,40),41,-.03,f=11,t=t)
def base(t,x=0.,y=-3.0,rz=0.,**k):G.pose(tuple(P_(x,y,0)),RZ+rz,t,**k)
@plan_('chut',1.6,MAT,[(.05,'Règle numéro un :'),(.85,'chut.')],[(0,'pas',.5),(.85,'chut',1)])
def _(u,s,t):
    a=back(ss(.35,.62,u));base(t,0,-3.1,.12,tete=(.03,mix(-.35,0,ss(0,.3,u)),mix(0,.10,a)));G.main(1,(mix(1.4,-.20,a),mix(-.4,-1.02,a),mix(.2,1.62,a)),(1.2,-.1,-1.0) if a>.05 else None,rot_=(PI*min(1,max(0,a)),0,0) if a>.05 else None);G.tenir(1,'index');G.mine(rx=mix(-.9,0,ss(0,.3,u)),ouv=mix(1,1.2,a)*cl(t,1.1),bouche='plat' if u<.5 else 'o',bo=.0,so=.3*a);bonnet(.1*math.sin(t*2),.5*(1-ss(0,.4,u))+.08*math.sin(t*3),0)
    k=ss(0,1,u);cadre(P_(mix(1.5,.75,k),mix(-7.6,-6.0,k),mix(1.9,1.62,k)),P_(.05,-3.0,1.52),34,f=2.6,t=t)
@plan_('chaussettes',1.35,MAT,[(.1,'On marche en chaussettes.')],[(0,'feutre',1)])
def _(u,s,t):
    x=mix(-2.2,1.6,u);base(t,x,-3.3,PI/2);G.marche(s*8.6,.60,.62);G.mine(bouche='vague',sueur=(s*.8)%1);bonnet(-.3+.2*math.sin(s*17),.2,0);G.root.location[2]+=0;cadre(P_(x+mix(1.3,.8,u),-6.9,.95),P_(x+.05,-3.3,mix(.40,.66,u)),30,.05,f=2.2,t=t)
@plan_('coq',1.35,MAT,[(.1,'Même le coq'),(.65,'se tait.')],[(0,'pizz',.9),(.75,'coq',.9)],0)
def _(u,s,t):
    COQ.location=P_(2.75,-4.45,.97);g=max(0,math.sin((s-.55)*PI/.6)) if .55<s<1.15 else 0;COQ.scale=(1-.10*g,1-.10*g,1+.22*g);COQ.rotation_euler=(-.25*g,0,RZ+.42);COQT.rotation_euler=(-.55*g,0,.35*math.sin(s*3)*(1-g));cadre(P_(mix(2.25,2.4,u),mix(-7.9,-7.3,u),1.70),P_(2.98,-4.6,1.66),37,-.02,f=2.2,t=t)
@plan_('colis',1.9,MAT,[(.0,'Et ce matin,'),(.85,'j’ai livré un réveil.')],[(0,'carton',.8),(.75,'revelation',1)])
def _(u,s,t):
    a=ss(.22,.40,u);base(t,0,-2.6,0,pen=.16,tete=(-.22,0,.03));CARTON.location=P_(0,-3.62,.0);CARTON.rotation_euler=(0,0,RZ);RAB[0].rotation_euler=(0,-2.3*back(a),0);RAB[1].rotation_euler=(0,2.3*back(a),0);m=ss(.36,.72,u);rev(P_(0,-3.62,mix(.30,.80,back(m))),(-.12,0,RZ+.25*(1-m)),.92)
    for i,w in enumerate((-1,1)):G.main(i,(w*mix(mix(.5,1.6,a),.98,m),mix(-1.6,-2.05,m),mix(.1,.12,m)));G.tenir(i,'ouvert')
    G.mine(ouv=mix(.9,1.35,ss(.4,.5,u)),pup=mix(1,.55,ss(.4,.55,u)),ry=.7,bouche='plat' if u<.42 else 'o',bo=.4,so=mix(0,.8,ss(.4,.5,u)),sa=-.3);bonnet(.35,.1*math.sin(t*3),0);FEU.location=P_(0,-3.62,.55);FEU.data.energy=60*a;k=ss(.1,.8,u);cadre(P_(mix(-1.5,-.5,k),mix(-8.0,-6.9,k),mix(2.9,2.45,k)),P_(0,-3.1,mix(.95,1.14,k)),40,f=3,t=t)
@plan_('tic',.9,MAT,[(.0,'6 h 59.')],[(0,'tic',1),(.45,'tac',1)],1)
def _(u,s,t):
    base(t,0,-2.75,0,pen=.2);[G.main(i,(w*.98,-2.05,.62)) or G.tenir(i,'ouvert') for i,w in enumerate((-1,1))];rev(P_(0,-3.62,1.0),(.05,0,RZ));heure(6,59+back((s-.48)/.10)*(s>.48));k=ss(.5,.6,u);REV.location=tuple(np.array(REV.location)+[.006*math.sin(s*150)*k,0,.004*math.sin(s*170)*k]);cadre(P_(mix(.18,.06,u),mix(-6.0,-5.55,u),1.10),P_(.0,-3.62,1.03),40,mix(.10,.0,u),f=5,t=t)
@plan_('glisse',1.15,MAT,[(.1,'Non…'),(.6,'non, non !')],[(0,'jongle',1),(.7,'fuite',.8)])
def _(u,s,t):
    v=max(0,s-.62);x=.45*math.sin(s*9)*(v==0)+.35*(v>0);z=1.0+.5*abs(math.sin(s*8.6)) if v==0 else 1.55+2.2*v-6*v*v;y=-4.1-1.9*max(0,s-.35);base(t,.12*math.sin(s*9),mix(-3.0,-3.75,ss(.3,.9,u)),0,pen=.10+.35*ss(.5,.8,u),tete=(.05,.3*math.sin(s*9),0));rev(P_(x,y,z),(s*7,s*4,RZ+s*3))
    for i,w in enumerate((-1,1)):G.main(i,(np.clip(x/G.k,-1.2,1.2)*.8+w*(.55+.25*math.sin(s*17+i*3)),-1.55-.3*(v>0),1.0+.75*math.sin(s*17+i*PI)*(v==0)+.5*(v>0)));G.tenir(i,'ouvert')
    G.mine(ouv=1.35,pup=.5,bouche='dents' if v==0 else 'cri',bo=.6,so=.8,sa=-.8,sueur=(s*1.4)%1,ry=.3*(v>0),rx=.6*math.sin(s*9)*(v==0));bonnet(-.2,.5*math.sin(s*9-1),.2);cadre(P_(-1.0,-8.0,1.75),P_(.05,-3.8,1.45),40,.03*math.sin(s*6),f=4,t=t,tremble=.6)
F0=P_(.35,-6.0,1.2);LA=cil(0)+np.array([0,0,.35])
@plan_('chute',1.35,MAT,[],[(0,'chute',1)],0)
def _(u,s,t):
    """la camera plonge derriere lui, le long du front"""
    z=F0[2]+.6-3*s-5.2*s*s;p=np.array([F0[0]+.6*math.sin(s*3),F0[1]-1.6-1.0*s,z]);rev(p,(s*8,s*5,s*6),1.5);k=ss(0,.25,u);cadre((p[0]+mix(.7,.5,u),p[1]-mix(.6,.1,u),p[2]+mix(3.3,2.6,u)),(p[0]-1.2,p[1]+1.6,p[2]-5),68,mix(-.25,.45,u),f=9,t=t,net=3.2,tremble=.5)
@plan_('rebond',1.1,MAT,[],[(.12,'cloc',1),(.55,'cloc2',1)],0)
def _(u,s,t):
    """il rebondit sur les erables du sourcil ; toutes les tetes suivent"""
    FX['choc']=1;T=[0,.12,.55,.62,1.12];P=[(9.6,-27.6,69.5),(10.2,-26.6,65.6),(12.6,-29.4,67.0),(12.9,-29.4,66.2),(13.2,-26.5,58)];p=chemin(T,P,s);p[2]=65.6+(4.2*(1-(s/.12))**1.0 if s<.12 else 9*(s-.12)-13.5*(s-.12)**2);rev(p,(s*9,s*7,s*5),1.5);cadre((mix(15.5,17.5,u),-40.5,mix(66.0,65,u)),(mix(10.6,12.2,u),-26,mix(67.6,65.6,ss(.4,1,u))),36,-.05,f=5,t=t,tremble=.5)
@plan_('saut',1.3,MAT,[(.15,'Reviens !')],[(0,'saut',1),(.2,'vent',1)])
def _(u,s,t):
    """vu d'en dessous : il plonge vers nous, bras tendus"""
    z=mix(73.5,61.5,max(0,u)**1.35);y=mix(-28.5,-30.5,u);x=12.4;G.pose((0,0,0),0,t,tete=(.55,.1*math.sin(s*7),0));rx=mix(.6,1.95,ss(0,.4,u));G.root.rotation_euler=(rx,.18*math.sin(s*5),.25*math.sin(s*3));G.root.location=(x,y+1.1*math.sin(rx),z+.4)
    for i,w in enumerate((-1,1)):G.main(i,(w*(1.95+.2*math.sin(s*15+i)),-.75,2.5),(w,.6,-.4),(-1.2,0,0));G.tenir(i,'ouvert');G.pied(i,(w*.6,.5*math.sin(s*13+i*PI),.25+.2*math.sin(s*13+i*PI)))
    G.mine(ouv=1.3,pup=.5,bouche='cri',bo=.8,so=.6,sa=.4);bonnet(-.45+.2*math.sin(s*23),.3*math.sin(s*19),0);rev((x-.5+.5*math.sin(s*3),y-1.3,z-mix(3.6,2.7,u)),(s*7,s*5,s*4),1.15);c=np.array([x+1.4,y-2.6,z-mix(5.6,4.1,u)]);cadre(c,(x-.15,y-.3,z-.6),62,mix(-.3,.25,u),f=5,t=t,net=6,tremble=.7)
@plan_('attrape',1.6,MAT,[(.35,'Je l’ai…')],[(0,'attrape',1),(.5,'soupir',.8)])
def _(u,s,t):
    a=.55*math.exp(-s*2.2);C.ouvre(-1.6*math.exp(-s*4)*abs(math.sin(s*9)));pendu(s*1.8,0,a,0);G.mine(ouv=1.3 if s<.3 else (0 if s<1.05 else .9),pup=.6,bouche='dents' if s<.3 else 'sourire',so=.3,sa=-.4,sueur=(s*.6)%1);h=np.array(G.root.location);k=ss(.0,1,u);cadre((h[0]+mix(.6,2.2,k),h[1]-mix(4.6,8.6,k),h[2]+mix(1.6,.6,k)),(h[0]+mix(.1,-.2,k),h[1],h[2]+mix(1.25,1.9,k)),mix(38,42,k),.02,f=5,t=t)
@plan_('dring',.95,MAT,[],[(0,'sonnerie',1)])
def _(u,s,t):
    heure(7,0);pendu(.3+s*.4,0,.05);REV.location=tuple(np.array(REV.location)+[.03*math.sin(s*120),0,.03*math.sin(s*137)]);sonne(s);G.mine(ouv=1.4,pup=.32,bouche='o',bo=.3,so=.9,sa=-.8,ry=.8,rx=-.3);r=np.array(REV.location);cadre((r[0]+mix(.55,.3,u),r[1]-mix(2.7,2.1,u),r[2]+.10),(r[0]+.10,r[1],r[2]+.28),40,.05*math.sin(s*60),f=4,t=t,tremble=1.5)
@plan_('silence',1.3,FIGE,[(.35,'…')],[(0,'coupure',1),(.75,'coeur',1)],1)
def _(u,s,t):FX['choc']=1;heure(7,0);pendu(1.0,0,.0);G.mine(ouv=1.4,pup=.3,bouche='plat',so=.9,sa=-.8);cadre((mix(13.5,12.8,u),mix(-52,-49,u),51),(12.3,-14,51.4),41,f=8,t=t,tremble=.05)
def lum_oeil(s):return FIGE if s<.18 else ROUGE
@plan_('oeil',2.7,ROUGE,[],[(0,'craque',1),(.25,'eveil',1)])
def _(u,s,t):
    FX['choc']=1;heure(7,0);g=chemin([0,.25,.42,.62,1.2,1.5,2.7],[[0],[3],[2],[8],[36],[42],[40]],s)[0];C.ouvre(g);C.yeux[1].rotation_euler=C.yeux[0].rotation_euler=(mix(-.25,.0,ss(.9,1.5,s)),0,0);FX.update(eveil=1.25*ss(.1,1.2,s),lueur=mix(.3,.85,ss(.5,1.3,s)),pup=mix(.36,.12,ss(1.55,1.8,s))+.012*math.sin(s*5),nu=.05);debris(s-.25,1.,(56,82),(-4,28),(-34,-24));pendu(s*2.2,g,.16*ss(.3,.8,s)+.02);G.mine(ouv=1.4,pup=.3,bouche='o',bo=.6,so=.9,sa=-.9);q=ss(.1,1,u);cadre((mix(12.8,11.6,q),mix(-48,-40.5,q),mix(50.6,49.6,q)),(12.1,-14,mix(50.8,52.6,q)),41,mix(0,.03,q),f=9,t=t,tremble=.35)
@plan_('regard',1.5,ROUGE,[(.25,'« QUI… »')],[(0,'voix',1)])
def _(u,s,t):
    """par-dessus son epaule : la pupille le trouve et se serre"""
    FX['choc']=1;heure(7,0);C.ouvre(40+.5*math.sin(s*5));FX.update(eveil=1.25,lueur=.75,pup=mix(.30,.085,ss(.35,.55,u)),nu=.05);a=.10*(1-ss(.3,.5,u));C.yeux[1].rotation_euler=(-.02,0,a);C.yeux[0].rotation_euler=(-.02,0,a);debris(s+1,.55,(58,74),(-2,26),(-25,-21));pendu(3+s*2,40,.06);G.root.rotation_euler[2]=0;G.mine(ouv=1.4,pup=.3,bouche='vague',so=.9,sa=-.9);cadre((mix(14.2,13.6,u),mix(-35.2,-32.6,u),mix(53.0,52.4,u)),(12.9,-20,mix(52.4,52.2,u)),52,-.03,f=11,t=t,net=11,tremble=.4)
@plan_('cinq',1.75,ROUGE,[(.15,'Encore'),(.6,'cinq minutes ?')],[(.1,'pizz',.7)])
def _(u,s,t):
    FX['choc']=1;heure(7,0);C.ouvre(40);FX.update(eveil=1.2,lueur=.8,pup=.085,nu=.05);pendu(5+s*1.6,40,.07);G.cou.rotation_euler=(.02,.12*math.sin(s*2.5),.05);G.mine(ouv=1.15*cl(s,1.75),pup=.55,bouche='dents' if s<.25 or s>1.25 else 'coin',bo=.4,so=.6,sa=-.9,sueur=(s*.7)%1);h=np.array(G.root.location);eclaire(KEY,(h[0]-3,h[1]-4,h[2]+2.2),(h[0],h[1],h[2]+1.3),'#ffb27a',45,1.5);cadre((h[0]-mix(.7,.45,u),h[1]-mix(4.0,3.3,u),h[2]+1.55),(h[0]+.05,h[1],h[2]+1.42),40,.03,f=4,t=t)
@plan_('autres',3.0,NUITR,[(.1,'Le problème…'),(1.15,'c’est qu’il n’était pas seul.')],[(.0,'nuit',1),(1.0,'eveil2',1),(1.4,'eveil2',.9),(1.75,'eveil2',.9),(2.05,'eveil2',1)])
def _(u,s,t):
    """de profil : l'oeil geant a gauche, le livreur au milieu, les autres dormeurs au fond"""
    FX['choc']=1;FX.update(eveil=.7,lueur=6,pup=.13,loin=1,nu=.03,trou=0);C.ouvre(40);pendu(7+s*1.5,40,.07);h=np.array(G.root.location)
    for i,(r,L) in enumerate(LOIN):
        g=50*back(ss(0,1,(s-1.0-[0,.4,.75,1.05][i])/.35))
        for q in L:q.rotation_euler=(-math.radians(max(0,g)),0,0)
    G.mine(ouv=1.3,pup=.4,bouche='dents',bo=.3,so=.7,sa=.6,sueur=(s*.6)%1);eclaire(RIM,(h[0]-3.5,h[1]-3.5,h[2]+3.4),(h[0],h[1],h[2]+1.5),'#ffd2a0',120,1.6);c=(h[0]-mix(5.4,8.6,ss(0,1,u)),h[1]-mix(2.6,3.4,u),h[2]+mix(2.6,2.2,u));q=math.radians(mix(17,10.5,ss(0,.8,u)));cadre(c,(c[0]+30*math.cos(q),c[1]+30*math.sin(q),c[2]+mix(-.6,4.2,u)),mix(56,62,u),.03,f=10,t=t,net=mix(6,40,ss(.25,.5,u)))
def temps():
    t=0
    for p in PLANS:p['f0']=round(t*FPS);t+=p['dur'];p['f1']=round(t*FPS)
    return round(t*FPS)
def applique(e):
    fx,vis,li=e;G.vis=vis;G.peint();C.ev.default_value=fx['eveil'];C.lueur.default_value=fx['lueur'];C.pup.default_value=fx['pup'];NU[1].default_value=fx['nu']
    for o,k in VIL:o.hide_render=k!=fx['choc']
    for q in C.yeux[1].children:q.hide_render=bool(fx['trou'])
    for r,_ in LOIN:
        for q in[r,*r.children_recursive]:q.hide_render=not fx['loin']
    for o,(en,co,sz,hd) in zip((KEY,RIM),li[:2]):o.data.energy=en;o.data.color=co;o.data.size=sz;o.hide_render=hd
    FEU.data.energy=li[2]
def pose_(p,f):
    n=max(1,p['f1']-p['f0']-1);u=(f-p['f0'])/n;s=(f-p['f0'])/FPS;p['f'](min(1.03,max(-.03,u)),s,f/FPS);return dict(FX),dict(G.vis),[(o.data.energy,tuple(o.data.color),o.data.size,o.hide_render) for o in(KEY,RIM)]+[FEU.data.energy]
def main():
    N=temps();mode=sys.argv[1];json.dump(dict(fps=FPS,images=N,plans=[{k:v for k,v in p.items() if k not in('f','L')} for p in PLANS]),open(f'{TMP}/chut.json','w'),ensure_ascii=False);print(len(PLANS),'plans',N,'images',N/FPS,'s')
    if mode=='temps':return
    t0=time.time();monde();print('monde',round(time.time()-t0,1),flush=True);es=mode=='essai';w,h,sp=int(os.environ.get('LARG',360 if es else 720)),int(os.environ.get('HAUT',640 if es else 1280)),int(os.environ.get('ECH','4'));moteur(w,h,sp,not es);S.render.fps=FPS;S.render.motion_blur_shutter=.6;S.cycles.denoising_prefilter='FAST';S.cycles.max_bounces=3;S.render.threads_mode='FIXED' if 'FILS' in os.environ else 'AUTO';S.render.threads=int(os.environ.get('FILS','4'));X=f'{TMP}/ch'+('e' if es else '');os.makedirs(X,exist_ok=True);W_={a.split(':')[0]:a for a in sys.argv[2:]}
    for p in PLANS:
        if W_ and p['nom'] not in W_:continue
        f0,f1=p['f0'],p['f1'];fs=list(range(f0,f1))
        if es:a=W_.get(p['nom'],'');fs=[round(f0+float(x)*(f1-1-f0)) for x in (a.split(':')[1].split(',') if ':' in a else ['.6'])]
        elif all(os.path.exists(f'{X}/{f:04d}.jpg') for f in fs):continue
        ob=[*ANIM,*G.objs,*G.tq_extra]
        for o in ob:o.animation_data_clear()
        _cd.animation_data_clear();neutre(p);E={};lumiere(p['L'])
        if not es:
            for f in range(f0-1,f1+1):E[f]=pose_(p,f);cles([G],f,ANIM);_cd.keyframe_insert('lens',frame=f);_cd.dof.keyframe_insert('focus_distance',frame=f)
            lineaire()
        for f in fs:
            q=f'{X}/{f:04d}.jpg' if not es else f'{X}/{p["nom"]}_{f:04d}.jpg'
            if not es and os.path.exists(q):continue
            t0=time.time()
            if es:E[f]=pose_(p,f)
            else:S.frame_set(f)
            applique(E[f]);S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=97;S.render.filepath=q+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(q+'.tmp.jpg',q);print(p['nom'],f,round(time.time()-t0,1),flush=True)
if __name__=='__main__':main()
