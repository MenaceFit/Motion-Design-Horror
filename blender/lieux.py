from commun import *
RASANT=((.0,-1,.17),'#ffd9a2',5.2,1.)
def visibles(tous,v):
    def f():
        for q in tous:voir(q.root if hasattr(q,'root') else q,0)
        for q in v:voir(q.root if hasattr(q,'root') else q,1)
    return f
def ecole():
    b=Bati();paves(b,-7,7,-18.6,0,.42,mat('#b9a48c',.75,'grain',1.3,.35,.3),.06,3);b.box(60,60,.1,mat('#7d6f60',.95,'enduit',.6),(0,-14,-.055),v=0);B=mat('#c4553b',.85,'brique',.3,.9,.45);C=mat(BLC,.65,'grain',1.2,.2,.12)
    for s in(-1,1):
        b.box(8.6,6,7,B,(s*7.2,3.4,3.5),v=0);b.box(8.8,.5,.5,C,(s*7.2,.35,7.05));b.box(8.7,.35,.6,mat('#a39585',.85,'enduit',1,.5),(s*7.2,.3,.3));tuiles(b,8.9,4.2,'#46607f',(s*7.2,.15,7.25),(.62,0,0),t=.3,g=5+s)
        for i in range(3):
            for z in(2.15,5.1):fenetre(b,s*(4.5+i*2.3),z,1.35,1.85,None,(i+int(z))%4==0,('#e8453c','#ffd84a','#fff') if z<3 else None,g=i+int(z))
        for i in range(int(8.6/.3)):b.box(.13,.2,.16,C,(s*(2.95+i*.3),.12,6.72),b=.01)
    with b.pousse((0,.35,0)):
        b.box(5.2,6,10.6,B,(0,2.6,5.3),v=0)
        for s in(-1,1):
            for i in range(30):b.box(.46 if i%2 else .32,.12,.34,C,(s*(2.6-(.23 if i%2 else .16)),-.42,.2+i*.35),v=.12)
        for z in(4.15,7.0,10.55):b.box(5.6,.5,.22,C,(0,-.5,z));b.box(5.4,.4,.12,C,(0,-.45,z-.17))
        b.met(cyl(1.18,1.18,.2,48,.05),C,(0,-.4,8.75),(PI/2,0,0));b.met(cyl(1.0,1.0,.24,48,.02),mat('#fffbee',.5,emit=.15),(0,-.4,8.75),(PI/2,0,0));N=mat('#1c1a20',.4)
        for i in range(12):a=i*PI/6;b.box(.05,.03,.2 if i%3==0 else .11,N,(.82*math.sin(a),-.66,8.75+.82*math.cos(a)),(0,a,0),.005)
        b.box(.07,.03,.62,N,(.0,-.68,9.02),(0,.0,0));b.box(.09,.03,.44,N,(.19,-.68,8.68),(0,1.85,0));b.met(cyl(.07,.07,.05,14),N,(0,-.66,8.75),(PI/2,0,0))
        b.met(boite(3.7,.16,.86,.06,2),mat('#1f3f6a',.45,'bois',1.2,.2),(0,-.5,5.55));b.met(boite(3.9,.1,1.04,.06,2),C,(0,-.45,5.55));b.met(texte('ÉCOLE',.5,.1),mat('#fff1cf',.35,coat=.3),(0,-.6,5.55),v=0)
        for s in(-1,1):fenetre(b,s*1.75,2.3,.7,2.2,None,1,None)
        b.box(2.3,.3,3.4,C,(0,-.42,1.95));b.met(cyl(1.15,1.15,.3,40,.03),C,(0,-.22,3.3),(PI/2,0,0))
        for s in(-1,1):
            D_=mat('#2f6f9c',.45,'bois',1.4,.35,.2);b.box(.92,.12,2.75,D_,(s*.48,-.56,1.75));b.box(.6,.05,.95,vitre(),(s*.48,-.62,2.45))
            for z in(.95,1.55):b.box(.62,.05,.42,D_,(s*.48,-.63,z),v=.2)
            b.met(tube([(s*.1,-.68,1.5),(s*.1,-.68,2.0)],.025,8),mat('#e8c25a',.25,met=1));lanterne(b,(s*1.35,-.72,2.9),0,.8)
        for i in range(4):b.box(3.6+i*.55,.42,.16,mat('#cfc2b0',.8,'enduit',1.2,.4),(0,-1.45+.36-i*.38+.4,.54-i*.155),b=.03)
        tuiles(b,5.9,3.4,'#46607f',(0,-.75,10.7),(.86,0,0),t=.3,g=9);b.met(tube([(0,1.5,13.2),(0,1.5,14.6)],.04,6),N);b.met(sph(.13,12),mat('#e8c25a',.25,met=1),(0,1.5,14.65))
    for s in(-1,1):arbre(b,(s*6.4,-3.6,0),5.2,['#d98a2e','#5c9c38'][s>0],['#f0b340','#93c44a'][s>0],s+7);banc(b,(s*4.6,-1.6,.05),0);[buisson(b,(s*(3.3+i*.8),-.35,0),.38,'#4f8f35',['#fff','#ff8fa8'],i+s*9,500) for i in range(5)];lampadaire(b,(s*3.4,-5.2,.05))
    b.met(tube([(-4.4,-4.4,0),(-4.4,-4.4,8)],.05,8),mat('#d9d4ca',.3,met=.6));V,N_,F=boite(1.9,.03,1.15,.01,1,14);V[:,1]+=.12*np.sin(V[:,0]*4)*(V[:,0]+.95);[b.met((V*[1/3,1,1]+[k*.63,0,0],N_,F),mat(c,.8,'toile',1,.2,sheen=.2),(-4.4+.36,-4.4+.12*k,7.2),v=0) for k,c in enumerate(('#2c4fa8','#f7f2e6','#d8333a'))]
    b.fin('ecole');[nuage(p,k,i+3) for i,(p,k) in enumerate((((-26,90,40),6),((24,110,52),8)))]
    d=Perso('dir',peau='#e2a079',ch='#3a3540',coif='couronne',sc='noir',style='costume',haut='#2c3272',bas='#22275c',ch2='#17141c',accent='#d8322f',moust='#2a2530',lun=True,g=5,expr=('neutre','coin','fier'));O=Double(d)
    b=Bati();A=mat('#2c4f86',.4,'bois',1.2,.2);G=mat('#cfe6f2',.04,trans=.92,spec=.5);b.met(boite(1.0,.72,.1,.03,2),A,(0,0,.62));b.met(boite(1.06,.78,.12,.04,3),A,(0,0,1.36));b.box(.46,.09,.03,mat('#0c0d12',.8),(0,0,1.415))
    for x in(-.47,.47):
        for y in(-.33,.33):b.box(.06,.06,.7,A,(x,y,1.0))
    b.box(.9,.02,.66,mat('#bcd8ea',.12,spec=.8,coat=.6),(0,.3,1.0));b.met(boite(.98,.7,.6,.04,2),mat('#6b4a33',.7,'bois',1.4,.4),(0,0,.3));b.met(boite(.74,.03,.3,.03,2),mat('#f7f2e6',.6),(0,-.36,.32));b.met(texte('VOTE',.2,.03),mat('#d8333a',.5),(0,-.39,.32),v=0);R=random.Random(2)
    for i in range(46):b.met(boite(.24,.17,.008,.002,1),mat('#fffaf0',.8),(R.uniform(-.33,.33),R.uniform(-.2,.2),.7+.0085*i),(R.uniform(-.35,.35),R.uniform(-.35,.35),R.random()*6),v=.05)
    urne=b.fin('urne');urne.location=(0,-8.4,.06);bu=[]
    for i in range(30):
        b=Bati();V,N_,F=boite(.3,.21,.008,.002,1,4);V[:,2]+=.05*np.cos(V[:,0]*9+i)-.03;b.met((V,lisse(V,F),F),mat('#fffaf0',.8),v=0);b.box(.05,.05,.004,mat('#d8333a',.6),(-.07,.02,.016+.05*math.cos(-.63+i)-.03));o=b.fin('bul%d'%i);o['r']=[R.random() for _ in range(4)];bu.append(o)
    tous=[d,O,urne,*bu]
    def e1(u,s,t,f):
        v=math.sin(t*10);d.pose((0,-7.55,.36),0,t,br=((1.5+.3*v,-.12),(1.5-.3*v,-.12)),tete=(-.12,.5*math.sin(t*2.6),0),pen=.06);d.mine('neutre' if u<.42 else 'coin',f);O.suit(1,JOUR['sol'][0])
        for i,o in enumerate(bu):r=o['r'];y=(r[1]+t*.42*(1+r[0]))%1;w=6.28*r[3];o.location=((.5+1.1*r[0])*(1 if i%2 else -1)+.12*math.sin(t*4+w),-8.5+(r[2]-.4)*1.5,2.75-y*2.6);o.rotation_euler=(.9*math.sin(t*3+w),.8*math.cos(t*2.6+w),w+t*1.4)
        cadre((mix(.95,.5,u),mix(-11.6,-11.1,u),mix(1.75,1.68,u)),(0,-7.8,1.22),39,.02,net=3.55,f=2.4,t=t)
    def e2(u,s,t,f):k=back(ss(.0,.7,u));d.pose((0,-8.6,.06),0,t,br=((0,.5*k),(0,.5*k)),tete=(.1,0,0));d.mine('fier',f);O.suit(mix(1,5.7,k),RASANT[0],.5);cadre((mix(-1.8,-1.0,u),mix(-17.2,-18.6,u),mix(.8,1.1,u)),(0,-2,mix(3.4,4.6,ss(0,.7,u))),60,f=7,t=t);secoue(s,.65,.09)
    return [q for a in(d,O) for q in a.objs]+[urne,*bu],[('s1',m(23)+.07,m(29)+.07,dict(JOUR,sol=((-.5,-.8,.7),'#ffe9c4',4.6,1.5)),visibles(tous,[d,O,urne,*bu]),e1),('s2',m(29)+.07,m(34)+.07,dict(JOUR,sol=RASANT,ciel=['#ffe2bd','#bcd6f2','#6fa6e6','#3a72cc'],brume=('#e8d8c8',14,.6,.6),amb=.42,expo=.25),visibles(tous,[d,O]),e2)]
def mairie():
    b=Bati();paves(b,-9,9,-16,-1.2,.4,mat('#c2ad92',.7,'grain',1.3,.35,.3),.06,8);b.box(80,80,.1,mat('#8a7a68',.95,'enduit',.6),(0,-14,-.055),v=0);M=mat('#efd3a0',.85,'enduit',.36,.6,.2);C=mat('#fbf3e2',.65,'enduit',.8,.3,.12);P=mat('#d2c5b0',.8,'enduit',1.1,.45,.2)
    b.box(15,5,8,M,(0,5.4,5),v=0);[b.box(6.25,2.4,8,M,(q*4.375,1.9,5),v=0) for q in(-1,1)];b.box(2.6,2.4,4,M,(0,1.9,7),v=0);b.box(15.4,7.4,1.1,P,(0,4.2,.55));b.box(15.6,.7,.4,C,(0,.55,9.1));b.box(15.9,.95,.2,C,(0,.45,9.4))
    for i in range(52):b.box(.15,.24,.2,C,(-7.6+i*.3,.3,8.82),b=.01)
    for s in(-1,1):
        for x in(4.6,6.6):
            for z in(3.0,6.6):fenetre(b,s*x,z,1.05,1.9,None,1 if (x+z)%2>1 else 0,('#e8453c','#fff') if z<4 else None,g=int(x*3+z));
        for i in range(21):b.box(.5 if i%2 else .36,.12,.36,C,(s*(7.5-(.25 if i%2 else .18)),.66,1.3+i*.37),v=.1)
    b.box(8.8,3.2,1.1,P,(0,-.4,.55));b.box(9.4,2.4,.55,C,(0,-.7,6.55));b.box(9.8,2.8,.22,C,(0,-.7,6.92))
    for x in(-4.0,-2.1,2.1,4.0):
        V,N_,F=lathe([(0,0),(.44,0),(.44,.1),(.36,.16),(.4,.24),(.32,.32),(.32,.5),(.3,2.2),(.27,4.75),(.33,4.8),(.28,4.86),(.4,5.0),(.4,5.06),(0,5.06)],48);a=np.arctan2(V[:,1],V[:,0]);k=1-.07*(np.cos(a*16)>.2)*((V[:,2]>.34)&(V[:,2]<4.7));b.met((V*np.c_[k,k,np.ones(len(V))],N_,F),C,(x,-1.45,1.1));b.box(.95,.95,.16,C,(x,-1.45,1.12));b.box(.95,.95,.16,C,(x,-1.45,6.2))
    b.met(prisme([(-4.9,0),(4.9,0),(0,2.1)],2.4,.05),C,(0,.45,7.0),(PI/2,0,0));b.met(prisme([(-4.1,0),(4.1,0),(0,1.72)],.1,.03),M,(0,-1.96,7.14),(PI/2,0,0),v=0)
    for s in(-1,1):b.met(boite(5.45,2.7,.2,.05,2),C,(s*2.48,-.78,8.12),(0,s*.405,0))
    b.met(texte('MAIRIE',.62,.1),mat('#8a5a24',.35,met=.7),(0,-1.98,6.56),v=0);b.met(cyl(.42,.42,.1,32),mat('#e8c25a',.3,met=.9),(0,-2.08,7.75),(PI/2,0,0))
    for i in range(6):b.box(7.6+i*.62,.44,.2,P,(0,-2.1-i*.42,1.0-i*.185),b=.035)
    [b.box(.47,.5,3.87,C,(q*1.47,.6,3.04)) for q in(-1,1)];b.box(3.4,.5,.72,C,(0,.6,5.34));b.box(2.5,.06,3.95,mat('#8a3a28',.8,'enduit',1),(0,2.88,3.05));b.box(1.3,.05,1.7,mat('#d9a83c',.35,met=.6),(0,2.84,3.7));b.box(1.1,.05,1.5,mat('#2f5f4f',.7,'enduit',2),(0,2.82,3.7));b.box(2.48,2.6,.05,mat('#c9a878',.5,'enduit',1),(0,1.6,1.095));b.met(cyl(.3,.3,.04,28),mat('#e8c25a',.3,met=.8),(0,2.8,3.75),(PI/2,0,0));b.box(1.3,4.2,.03,mat('#b3262a',.9,'toile',.8,.3),(0,.85,1.125));[b.met(lathe([(0,0),(.2,0),(.12,.1),(.12,.9),(.2,1.0),(0,1.0)],20),C,(q*.95,2.5,1.1)) for q in(-1,1)];b.met(boite(3.9,.7,.3,.05,2),C,(0,.45,5.75))
    b.box(4.2,4.2,3.2,M,(0,4,11),v=0);b.box(4.6,4.6,.25,C,(0,4,12.7));[b.box(.9,.1,1.7,mat('#22303c',.2),(q*1.0,1.88,11)) for q in(-1,1)];b.met(lathe([(0,0),(2.1,0),(2.12,.2),(1.95,.9),(1.5,1.6),(.8,2.1),(.3,2.3),(.25,2.9),(0,3.0)],36),mat('#3f8f86',.5,'enduit',.8,.35,.3,met=.2),(0,4,12.8));b.met(tube([(0,4,15.7),(0,4,17.2)],.04,6),mat('#d9d4ca',.3,met=.6))
    for s in(-1,1):
        lampadaire(b,(s*5.3,-4.6,.05));lampadaire(b,(s*7.6,-10,.05));lanterne(b,(s*1.95,.12,3.7),0,1.2);arbre(b,(s*7.6,-3.2,0),5.6,'#5c9c38','#93c44a',s+3)
        for i in range(5):buisson(b,(s*(5.2+i*.75),-1.1,0),.42,'#3f7f30',['#e8453c','#ffd84a'],i+s*7,600)
        b.met(lathe([(0,0),(.45,0),(.4,.12),(.2,.2),(.24,.4),(.5,.7),(.56,.82),(.5,.82),(0,.7)],24),C,(s*4.9,-3.2,.06));buisson(b,(s*4.9,-3.2,.8),.5,'#4f8f35',['#e8453c','#fff','#ff8fa8'],s+31,700)
        facade(b,(s*13.2,-1.5,0),-s*.0,6.4,2,['#d98f6a','#a9c4b0'][s>0],g=50+s,d=5,bac=('#fff','#ff8fa8'));facade(b,(s*11.2,-8.2,0),-s*PI/2,5.6,2,['#9fb8d0','#e8b06a'][s>0],g=60+s,d=5)
    guirlande(b,(-10,-7,6.4),(10,-7,6.4),1.2,30);guirlande(b,(-9,-4.4,7.4),(9,-4.4,7.4),1.4,26,1)
    b.fin('mairie');[nuage(p,k,i+6) for i,(p,k) in enumerate((((-30,120,60),7),((30,140,74),9)))]
    po=[]
    for s in(-1,1):
        h=vide('gond%d'%s,None,(s*1.22,.28,1.12));b=Bati();D_=mat('#6b3420',.45,'bois',1.2,.5,.3,coat=.2);b.box(1.2,.14,3.8,D_,(-s*.6,0,1.9))
        for z in(.75,1.95,3.1):b.met(boite(.8,.08,.85,.05,2),D_,(-s*.6,-.07,z),v=.2);b.met(boite(.56,.06,.6,.05,2),D_,(-s*.6,-.11,z),v=.2)
        b.met(tube([(p*.12-s*1.05,-.16,1.75+q*.12) for p,q in [(math.cos(a),math.sin(a)) for a in np.linspace(0,6.28,17)]],.022,6,False),mat('#e8c25a',.25,met=1));b.fin('vantail%d'%s,h);po.append(h)
    Ma=Perso('maire',peau='#eeb08a',ch='#e6e0d4',coif='couronne',sc='gris',style='costume',haut='#2a2338',bas='#2a2338',ch2='#120f16',accent='#c79a26',moust='#ece6da',chapeau='haut',g=6,expr=('sourire','fier'))
    b=Bati()
    for k,c in enumerate(('#2c4fa8','#f7f2e6','#d8333a')):b.met(tissu(.17,1.12,2.5,.04,10,.012,1.4,k),mat(c,.6,'toile',1,.2,sheen=.4),((k-1)*.165,0,0),v=0)
    e=b.fin('echarpe',Ma.corps);e.location=(0,-.04,1.05);e.rotation_euler=(0,-.72,0);e.scale=(1,1.0,.92)
    T=[Perso('t0',peau='#8d5535',ch='#17100d',coif='epis',haut='#3f86c9',bas='#4a4f5a',g=21,expr=()),Perso('t1',ch='#8a3a1a',coif='carre',style='robe',haut='#d8643f',bas='#8f3a26',g=22,expr=()),Perso('t2',ch='#d9a03a',coif='chignon',style='robe',haut='#6aa58f',bas='#3f7f63',g=23,expr=())];tous=[Ma,*T];PT=[(-2.5,-8.4,.25),(2.3,-7.8,-.3),(3.6,-9.4,-.35)];lam=[lampe('#ffb45a',0,(0,-.4,3.6),.3),lampe('#ffb45a',0,(-5.3,-5.0,3.4),.3),lampe('#ffb45a',0,(5.3,-5.0,3.4),.3),lampe('#ffc98a',0,(.6,-4.6,1.9),.4)];lampe('#ffb870',45,(0,1.6,4.5),.3);N0=m(42)-.03
    def tem(t,peur=0):
        for i,(q,p) in enumerate(zip(T,PT)):q.pose((p[0],p[1],.06),PI+p[2],t+i,br=((2.3*peur,.35*peur),(2.1*peur,.35*peur)),tete=(.1+.25*peur,0,0))
    def nuit(n):
        for l,e in zip(lam,(420,260,260,150)):l.data.energy=e if n else 0
    def a1(u,s,t,f):nuit(0);tem(t);[setattr(h,'rotation_euler',(0,0,0)) for h in po];cadre((0,mix(-14.2,-11.6,u),mix(1.7,1.9,u)),(0,0,mix(3.9,3.7,u)),50,f=6,t=t)
    def a2(u,s,t,f):nuit(0);o=outC(ss(0,.45,u));po[0].rotation_euler=(0,0,-1.9*o);po[1].rotation_euler=(0,0,1.9*o);Ma.pose((0,mix(.95,-.7,ss(0,.9,u)),1.12),0,t,t*8,br=((0,.06),(0,.06)));Ma.mine('sourire',f);cadre((mix(.7,.3,u),mix(-6.3,-5.2,u),mix(1.6,1.9,u)),(0,0,mix(2.8,2.6,u)),42,f=3.5,t=t)
    def a3(u,s,t,f):
        n=t>=N0-1e-6;nuit(n);po[0].rotation_euler=(0,0,-1.9);po[1].rotation_euler=(0,0,1.9);k=back((t-N0)*3.2) if n else 0;tem(t,k);Ma.pose((0,-1.2,1.12),0,t,br=((0,.06),(2.6*k,.25*k)));Ma.mine('fier' if n else 'sourire',f);cadre((mix(1.1,.6,u),mix(-14.2,-15.2,u),mix(1.0,1.15,u)),(0,0,5.3),62,.02,f=7,t=t)
    return [q for a in tous for q in a.objs]+po,[('m1',m(34)+.07,m(37)+.07,JOUR,visibles(tous,T),a1),('m2',m(37)+.07,m(41)+.02,dict(JOUR,sol=((-.35,-.8,.6),'#ffedcf',4.6,1.2)),visibles(tous,[Ma]),a2),('m3',m(41)+.02,m(43)+.07,lambda t:NUIT if t>=N0-1e-6 else JOUR,visibles(tous,tous),a3)]
def maison():
    b=Bati();ch=[(-1.0,1.0,-17.0,-1.5)];paves(b,-1.0,1.0,-16.6,-1.9,.36,mat('#c9b093',.72,'grain',1.3,.35,.3),.055,21);b.box(90,70,.1,mat('#4a5a2c',.95,'enduit',.6),(0,-10,-.07),v=0);dalles(b,-22,22,-18.4,-16.8,.8,.8,'#c9bba8',.06,.12,3);b.box(60,6.4,.06,mat('#5b5d69',.86,'asphalte',.8,.7,.35),(0,-21.7,-.02),v=0);[b.box(1.5,.13,.012,mat('#f7cf5a',.7),(-20+i*3.2,-21.7,.02)) for i in range(13)]
    L=mat('#f3e3c4',.7,'bois',1.0,.4,.16);C=mat('#fffaf0',.6,'bois',1.4,.2,.1);d=6.2;w=8.6;h=5.3
    b.box(w-.1,d,h,mat('#cdb891',.9),(0,d/2+.1,h/2),v=0);b.box(w+.15,d+.1,.5,mat('#a8927c',.85,'brique',.4,.7),(0,d/2+.03,.25),v=0)
    def bardage(z0,z1,larg):
        z=z0
        while z<z1:
            l=larg(z)
            x=-l/2
            while x<l/2-.05:q=min(b.r.uniform(1.4,3.2),l/2-x);b.box(q-.006,.05,.245,L,(x+q/2,.03,z+.11),(-.09,0,0),.012,1,.1);x+=q
            z+=.215
    bardage(.5,h,lambda z:w);bardage(h,h+3.0,lambda z:max(.3,w*(1-(z-h+.12)/3.15)))
    b.met(prisme([(-w/2,0),(w/2,0),(0,3.15)],d-.1,.02),mat('#cdb891',.9),(0,d+.1,h),(PI/2,0,0),v=0);a=math.atan2(3.15,w/2)
    for s in(-1,1):
        with b.pousse((0,d/2-.2,h+3.32),(0,0,s*PI/2)):tuiles(b,d+1.0,5.95,'#b5432f',(0,-0.0,0),(0,0,0),t=.27,g=3+s) if 0 else None
        with b.pousse((s*(w/2+.42),d/2-.2,h-.3),(0,0,s*PI/2)):tuiles(b,d+1.0,5.85,'#b5432f',(0,0,0),(a,0,0),t=.27,g=3+s)
        b.box(5.9,.1,.26,C,(s*(w/4+.2),-.42,h+1.5+.02),(0,s*a,0));b.box(.2,.14,h,C,(s*w/2,.0,h/2+.1))
    b.box(.34,d+1.1,.12,mat('#8f3324',.7),(0,d/2-.2,h+3.36))
    for s in(-1,1):
        for z in(1.75,4.2):fenetre(b,s*2.85,z,1.15,1.35,'#2f7f86',0,('#e8453c','#fff','#ffb13d') if z<3 else ('#ff8fa8','#fff'),g=int(z*3)+s)
    fenetre(b,0,6.45,.8,.95,None,1);fenetre(b,0,4.2,.95,1.25,None,0)
    b.box(1.35,.16,2.5,C,(0,.0,1.62));b.box(1.02,.14,2.15,mat('#24647f',.45,'bois',1.4,.4,.2,coat=.2),(0,-.06,1.5));[b.box(.34,.05,.62,mat('#24647f',.45,'bois',1.4,.4,.2),(q*.24,-.14,z),v=.25) for q in(-1,1) for z in(1.0,2.0)];b.met(sph(.055,12),mat('#e8c25a',.25,met=1),(.38,-.2,1.45));b.met(tube([(.17*math.cos(q),-.17,1.98+.17*math.sin(q)) for q in np.linspace(0,6.28,21)],.05,8,False),mat('#4f8f35',.8),v=.1)
    Pl=mat('#b98a5a',.7,'bois',1.1,.5,.3)
    for i in range(12):b.box(4.4,.155,.07,Pl,(0,-.1-i*.16,.42),b=.015,v=.15)
    b.box(4.3,1.85,.34,mat('#8a6a4a',.9),(0,-.95,.2))
    for i in range(2):b.box(1.7,.32,.16,Pl,(0,-2.15-i*.3,.28-i*.16))
    for s in(-1,1):
        b.box(.15,.15,2.55,C,(s*2.0,-1.75,1.7));b.box(.26,.26,.14,C,(s*2.0,-1.75,.52));b.box(.26,.26,.14,C,(s*2.0,-1.75,2.95));b.box(1.3,.07,.08,C,(s*1.4,-1.75,1.2))
        for i in range(7):b.met(lathe([(.03,0),(.035,.1),(.02,.2),(.04,.4),(.02,.6),(.035,.68)],8),C,(s*(.9+i*.16),-1.75,.48))
        for i in range(6):buisson(b,(s*(2.7+i*.72),-.65-.15*(i%2),0),.4,'#4f8f35',[['#e8453c','#ff8fa8'],['#fff','#ffd84a'],['#b98ae8','#fff']][i%3],i+s*11,620)
        arbre(b,(s*7.6,-1.6,0),6.4,['#5c9c38','#d98a2e'][s>0],['#93c44a','#f0b340'][s>0],s+13,7000);arbre(b,(s*9.6,-9.5,0),5.0,['#c8622a','#5c9c38'][s>0],['#e88a3a','#93c44a'][s>0],s+17,5000);barriere(b,(s*1.35,-16.4),(s*13,-16.4));barriere(b,(s*8.4,-16.4),(s*8.4,-2))
        for i in range(9):y=-3-i*1.45;[fleur(b,(s*(1.18+.12*b.r.random()),y+b.r.uniform(-.5,.5),.12+.08*b.r.random()),.05,b.r.choice(['#e8453c','#fff','#ffd84a','#b98ae8'])) for _ in range(6)]
    tuiles(b,4.9,2.5,'#b5432f',(0,-2.2,3.02),(.3,0,0),t=.25,g=8);b.box(4.6,.12,.2,C,(0,-2.12,2.98));b.box(4.4,1.9,.06,C,(0,-1,2.99));lanterne(b,(.95,-.2,2.0),0,.85);banc(b,(-1.45,-.55,.45),0)
    b.box(.8,.8,2.6,mat('#a4563d',.85,'brique',.3,.8,.4),(2.4,3.6,h+2.6));b.box(.96,.96,.14,C,(2.4,3.6,h+3.92))
    b.fin('maison');b=Bati()
    for s in(-1,1):facade(b,(s*17,2,0),0,6.4,2,['#8fb3c9','#d9a07a'][s>0],g=70+s)
    for i,(x,c) in enumerate(((-15.4,'#e8b46a'),(-9.2,'#8fb0a0'),(-3.0,'#c98a7a'),(3.2,'#d9c08a'),(9.4,'#9aa8cc'),(15.6,'#c97a5a'))):facade(b,(x,-29,0),PI,5.9,2 if i%2 else 1,c,g=80+i,nuit=1,vol=['#3f6f7a','#7a3f3a','#4a6f45'][i%3])
    for x in(-12.3,-6.2,6.3,12.5):lampadaire(b,(x,-25.6,0));arbre(b,(x+1.6,-26,0),5,'#5c9c38','#d98a2e',int(x+40),3600)
    for i in range(9):arbre(b,(-28+i*7,15+3*(i%2),0),9,['#4f8a38','#c8702a'][i%3==1],['#7fb040','#e8a040'][i%3==1],i+90,2200)
    b.fin('en_face').visible_shadow=False;pelouse(-1,1,-16.6,-2,c='#6faa35',h=.05,g=5);pelouse(-13,13,-16.6,-.3,[(-1.4,1.4,-17,0),(-4.4,4.4,-1.2,0)]);[nuage(p,k,i+9) for i,(p,k) in enumerate((((-32,110,34),6),((34,130,46),8),((-40,-140,40),8),((46,-160,52),10)))]
    b=Bati();R_=mat('#d8342c',.35,'grain',1,.1,.1,coat=.5);b.box(.13,.13,1.05,mat('#8a6a4a',.8,'bois',1.4,.5),(0,0,.5));b.met(boite(.46,.72,.44,.12,4),R_,(0,0,1.22));b.box(.03,.14,.3,mat('#ffd23f',.4),(.26,.1,1.42));b.met(texte('NOÉ',.12,.02),mat('#fff',.4),(0,-.38,1.2),v=0);bl=b.fin('boite_l');bl.location=(1.75,-13.6,0);bl.rotation_euler=(0,0,-.3)
    b=Bati();I=mat('#7a1f1a',.6,'grain',1,.25,.3)
    for s in(-1,1):b.box(.03,.95,.62,I,(s*.29,0,0));b.box(.6,.95,.03,I,(0,0,s*.31))
    for s in(-1,1):b.box(.05,.04,.66,mat('#d8342c',.35,coat=.5),(s*.29,-.48,0));b.box(.62,.04,.05,mat('#d8342c',.35,coat=.5),(0,-.48,s*.31))
    for i,(x,y,r,c) in enumerate(((-.1,-.1,.3,'#fbf0d8'),(.09,-.2,-.25,'#cfe0ea'),(.0,.05,.1,'#f3d9d0'))):b.met(boite(.3,.2,.008,.002,1),mat(c,.8,'toile',2,.1),(x,y,-.285+.012*i),(0,0,r));b.box(.05,.05,.006,mat('#d8342c',.6),(x+.1*math.cos(r),y+.1*math.sin(r)+.05,-.278+.012*i),(0,0,r))
    inter=b.fin('interieur')
    H=Perso('noe',sac='#1f8f8a',taille=.84,expr=('sourire','inquiet','effroi','clos','neutre'));G=Monstre('gh',True);Mo=Monstre('mo');ombre_seule(G.root);tous=[H,G,Mo,inter,bl]
    b=Bati();pl=[];R=random.Random(4)
    for i in range(26):
        b=Bati();b.met(sph(.004+.006*R.random(),6),lum('#ffd9a0',3,True),v=0);o=b.fin('pou%d'%i);o['r']=[R.random() for _ in range(5)];pl.append(o)
    def pous(t,c,ray=(3,3,2)):
        for o in pl:r=o['r'];o.location=[c[k]+(((r[k]+t*(.03+.05*r[3])*(1 if k==2 else .5))%1)-.5)*2*ray[k]+.1*math.sin(t*1.3+r[4]*6) for k in range(3)]
    def fant(t,tete=0,x=.55):G.pose((x,-19.5,-.2),0,1.16,t,tete=(0,0,tete),br=((0,.34+.02*math.sin(t*2)),(0,.34)),coude=.1)
    Lm=dict(JOUR,sol=((-.5,-.75,.7),'#ffe9c4',4.7,1.2))
    def h1(u,s,t,f):k=back(ss(.08,.4,u));H.pose((0,-7.5,.055),.12,t,br=((0,.08),(0,(2.55+.24*math.sin(t*14))*k)),tete=(0,.05,.1*k));H.mine('sourire' if not .52<u<.6 else 'clos',f);pous(t,(0,-7,1.5));cadre((mix(.75,.35,u),mix(-11.2,-10.6,u),mix(1.25,1.2,u)),(0,-7.5,1.02),33,.015,f=2.,t=t)
    def h2(u,s,t,f):j=abs(math.sin(s*8.5))*.22;H.pose((0,-7.5,.055+j),-.3+u*.7,t,br=((0,.55),(0,.55)),tete=(-.62,0,0));H.mine('sourire',f);pous(t,(0,-7,1.5));cadre((mix(.9,.4,u),mix(-9.6,-9.1,u),mix(3.6,3.0,u)),(0,-7.45,.5),38,.03,f=3,t=t)
    def h3(u,s,t,f):H.pose((-.15,-9.6,.055),PI+.1,t,br=((0,.1),(0,.1)),tete=(.3,0,0));fant(t);pous(t,(0,-6,3),(5,5,3));cadre((mix(-.5,-1.6,u),mix(-12.2,-16.0,outC(u)),mix(.95,1.75,u)),(.1,0,mix(2.7,3.9,u)),54,f=5,t=t)
    def h4(u,s,t,f):k=back(ss(.32,.52,u));H.pose((0,-8,.055),.05,t,br=((.85*k,.85*k),(.85*k,.85*k)),tete=(0,.22*math.sin(t*3),.14*k));H.mine('inquiet' if not .66<u<.72 else 'clos',f);fant(t);pous(t,(0,-7,1.5));cadre((mix(-.55,-.2,u),mix(-11.5,-10.95,u),1.2),(0.02,-8,1.05),34,f=2.,t=t)
    def h5(u,s,t,f):k=back(ss(0,.28,u));H.pose((0,-7.2,mix(-.55,.02,k)),PI,t,br=((1.2,.25),(1.2,.25)),tete=(.02,.42*math.sin(s*9),.12*math.sin(s*7)));H.mine('neutre' if u<.25 else 'inquiet',f);inter.location=(0,-5.6,1.27);inter.rotation_euler=(0,0,0);pous(t,(0,-6.6,1.3),(1,1,.6));cadre((0,mix(-5.02,-5.12,u),1.29),(0,-7.2,1.27),64,f=5,net=1.8,t=t,tremble=.3)
    def h6(u,s,t,f):k=back(ss(.25,.6,u));H.pose((-.35,-8.6,.055),PI,t,br=((0,.1),(2.9*k,.12*k)),tete=(.25,0,0));fant(t);pous(t,(0,-6,3),(5,5,3));cadre((mix(.7,.35,u),mix(-13.4,-12.7,u),mix(1.2,1.35,u)),(-.35,0,mix(3.1,3.4,u)),54,f=5,t=t)
    def h7(u,s,t,f):v=t-m(77)-.42;H.pose((-.35,-8.6,.055),PI,t,br=((0,.1),(2.9,.12)),tete=(.25,0,0));fant(t if v<0 else t,.0 if v<0 else .5*back(v*2.6));pous(t,(0,-5,3),(5,4,3));cadre((mix(1.2,.3,u),mix(-10.6,-7.8,u),mix(2.0,2.6,u)),(.3,0,mix(3.5,4.3,u)),48,f=5,t=t,tremble=.08)
    def h8(u,s,t,f):H.pose((0,-7.0,.055),PI,t,br=((0,.06),(0,.06)),tete=(.06,mix(0,-.16,ss(.5,1,u)),0),resp=2);H.mine('effroi',f);Mo.pose((.72,-14.6,-1.75),PI,.8,t,br=((0,.1),(0,.1)));pous(t,(0,-10.5,1.6),(2,1.8,1.2));cadre((mix(-.4,-.24,u),mix(-3.7,-4.15,u),1.42),(.02,-7,1.4),30,f=1.6,t=t,tremble=.25)
    def h9(u,s,t,f):k=ss(.2,.95,u);H.pose((-.2,-6.4,.055),PI+.05,t,br=((.1,.16),(.1,.16)),tete=(.1,-.1,0),resp=2);H.mine('effroi',f);Mo.pose((.35,-11.6+1.4*k,-.1),PI,mix(.88,1.0,k),t,tete=(-.42*k,0,mix(0,.42,back(ss(.42,.56,u)))),br=((.34*k,.27),(.28*k,.27)),coude=.42*k);pous(t,(0,-7,2.4),(4,3,2.4));cadre((mix(-.55,-.3,u),mix(-2.6,-2.25,u),mix(.8,.62,u)),(.05,-9,mix(2.4,3.15,outC(u*1.4))),63,f=5.6,net=5.2,t=t,tremble=.3);secoue(s,.1,.07);secoue(s,1.05,.06)
    Lh=dict(CREP);return [q for a in(H,G,Mo) for q in a.objs]+[inter,*pl],[('h1',m(43)+.07,m(47)+.07,Lm,visibles(tous,[H,bl]),h1),('h2',m(47)+.07,m(53)+.07,dict(JOUR,sol=((-.12,-.1,1),'#fff2dc',5,1.2)),visibles(tous,[H,bl]),h2),('h3',m(53)+.07,m(60)+.07,AUBE,visibles(tous,[H,G,bl]),h3),('h4',m(60)+.07,m(65)+.07,AUBE,visibles(tous,[H,G,bl]),h4),('h5',m(65)+.07,m(68)+.07,dict(AUBE,sol=((.5,.7,.5),'#ffb56e',4,1)),visibles(tous,[H,inter]),h5),('h6',m(68)+.07,m(73)+.07,AUBE,visibles(tous,[H,G,bl]),h6),('h7',m(73)+.07,m(78)+.07,AUBE,visibles(tous,[H,G,bl]),h7),('h8',m(78)+.07,m(82)+.42,Lh,visibles(tous,[H,Mo]),h8),('h9',m(82)+.42,DU+.05,Lh,visibles(tous,[H,Mo]),h9)]
