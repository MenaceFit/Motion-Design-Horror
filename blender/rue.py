from commun import *
OUV=dict(SOIR,ciel=['#ff9440','#f4683f','#8a4fb0','#2f3a9c'],sol=((-.10,.92,.40),'#ffb45e',6.4,.8),halo=('#ff8f3a',.35,.7),brume=('#e88a55',24,.9,.5),brume_s='#ff9a4a',amb=.8,expo=.26,contre=((.3,-.8,.6),'#ffd2ae',1.4),lampes=1.4)
def zebre(b,y,x0=-2.8,x1=2.8):
    for i in range(6):b.box(.5,2.2,.012,mat('#f3efe4',.75,'asphalte',.8,.2,.3),(x0+.25+i*(x1-x0-.5)/5,y,.006),b=.003)
def rue():
    b=Bati();b.box(6.4,130,.1,mat('#474a59',.30,'asphalte',.8,.45,.35,coat=.55),(0,40,-.05),v=0)
    for i in range(34):b.box(.13,1.5,.012,mat('#f7cf5a',.7,'asphalte',.8,.2,.3),(0,-9+i*3.2,.006),b=.003) if abs(-9+i*3.2-9)>1.8 else 0
    zebre(b,9);zebre(b,40)
    for s in(-1,1):
        for i in range(75):b.box(.22,1.0,.26,mat('#d9cfc0',.75,'enduit',1.4,.4,.2),(s*3.3,-12+i*1.02,.02),b=.03,v=.12)
        x=sorted((s*3.42,s*6.1));dalles(b,x[0],x[1],-12,34,.66,.66,'#cbb9a4',.13,.14,3+s);b.box(2.7,70,.14,mat('#cbb9a4',.8,'enduit',1.),(s*4.76,69,.06))
        for i,y in enumerate((-5.4,3.2,12.2,20.6,29)):lampadaire(b,(s*3.75,y,.13))
        for i,y in enumerate((-7.4,7.4,16.4,24.8)):
            arbre(b,(s*3.95,y+(1.4 if s>0 else 0),.1),3.9,['#5c9c38','#d98a2e','#6faa35','#c8622a'][(i+(s>0))%4],['#93c44a','#f0b340','#a5cc4a','#e88a3a'][(i+(s>0))%4],i*3+s+5,3600);b.box(.9,.9,.03,mat('#3a3f44',.5,met=.4),(s*3.95,y+(1.4 if s>0 else 0),.14))
    b.met(cyl(.36,.36,.02,28,.005),mat('#3c3f45',.45,'maille',.4,.8,met=.5),(1.4,1.2,.0));borne(b,(-3.75,1.7,.13));borne(b,(3.75,10.5,.13));banc(b,(4.9,2.2,.13),-PI/2);banc(b,(-5.0,9.2,.13),PI/2)
    voiture(b,(2.05,15,0),PI,'#e5533d');voiture(b,(-2.05,21,0),0,'#3f86c9');voiture(b,(2.05,29,0),PI,'#f0b93a')
    for x,y in((-5.55,3.4),(5.55,-2.1),(-5.55,-4.6),(5.55,6.3)):b.met(lathe([(0,0),(.2,0),(.29,.42),(.31,.46),(.27,.46),(0,.4)],18),mat('#b8603c',.8,'enduit',1.5,.4),(x,y,.13));buisson(b,(x,y,.42),.34,'#4f8f35',['#e8453c','#ffd84a','#fff'],int(x*3+y),420)
    for y in(6,14.5,23):guirlande(b,(-6,y,5.6),(6,y+.6,5.4),1.1,19)
    b.fin('rue_sol')
    F=[dict(t='BOULANGERIE',c='#f3cf96',cb='#b5463c',cs='#8c2f2a',av='#d8433f',vol='#c65a4a',etal='pain',bac=('#fff','#ffb0bf')),dict(t='FLEURS',c='#e8a08c',cb='#3f7f63',cs='#2c5c47',av='#3f8f6a',vol='#3f7f63',lierre=True),dict(t='JOUETS',c='#a9cdbf',cb='#6b4fa8',cs='#4a3480',av='#7a5bd0',vol='#6b4fa8',balcon=True),dict(t='CAFÉ',c='#b9583f',tx='brique',cb='#2f4a4f',cs='#1f3438',av='#2f7f7a',vol='#2f4a4f'),dict(t='LIVRES',c='#f0dcb4',cb='#2f5f8f',cs='#1f4468',av='#3f78b5',vol='#3f78b5'),
       dict(t='CINÉMA',c='#d6a0b0',cb='#7a2f4a',cs='#5a1f36',av='#b83f5f',vol='#7a2f4a'),dict(t='PIANOS',c='#c4724c',tx='brique',cb='#24303f',cs='#1a2430',av='#e0a53a',vol='#24303f',lierre=True),dict(t='THÉ',c='#cfe0b0',cb='#4f7f3a',cs='#36602a',av='#6a9f45',vol='#4f7f3a'),dict(t='MIEL',c='#f2b95e',cb='#7a4a24',cs='#5a3418',av='#e8a02c',vol='#8a5a30',balcon=True),dict(t='VÉLOS',c='#9fc0dc',cb='#c9573a',cs='#8f3a26',av='#d8643f',vol='#c9573a')]
    o=[]
    for i,q in enumerate(F):b=Bati();s=-1 if i<5 else 1;facade(b,(s*6.05,-2.2+(i%5)*5.75-(1.2 if s>0 else 0),.12),-s*PI/2,5.6,2+(i*7%3==1),g=i+2,**q);o.append(b.fin('fac%d'%i))
    for i,q in enumerate(o):
        for k in(1,2):instance(o[(i+3*k)%5+(5 if i>4 else 0)],(0,28.8*k+((i%5)-((i+3*k)%5))*5.75,0))
    statiques=[q for q in COL.objects if q.name.startswith('fac')]
    b=Bati();facade(b,(0,86,0),0,13,4,'#e8c79a',g=40,d=6);b.box(4.4,20,4.4,mat('#d9b98c',.85,'brique',.25,.7),(0,97,14),(PI/2,0,0));tuiles(b,5,5.4,'#3f6f8f',(0,94.4,24),(1.15,0,0));b.met(cyl(1.5,1.5,.2,32),mat('#fff6df',.6,emit=.3),(0,94.7,20.6),(PI/2,0,0))
    for i in range(12):arbre(b,(-40+i*7.3,104+5*(i%2),-1),13,'#5c9c38','#93c44a',i+60,1500)
    b.fin('fond');[nuage(p,k,i) for i,(p,k) in enumerate((((-34,150,46),7),((30,170,58),9),((2,210,82),10),((-70,190,74),10)))]
    G=dict(gars=dict(peau='#f0b88e',ch='#3a2016',coif='epis',sc='brun',haut='#e5533d',bas='#34507f',ch2='#f3ead8',g=2,expr=('sourire','inquiet')),bleu=dict(peau='#8d5535',ch='#17100d',coif='epis',sc='noir',haut='#3f86c9',bas='#4a4f5a',ch2='#e8b53a',g=9),dame=dict(peau='#f6cba6',ch='#d9a03a',coif='carre',sc='brun',style='robe',haut='#8a5cc9',bas='#5f3f95',ch2='#4a2f70',accent='#ffe9a8',g=12),vieux=dict(peau='#e8ae86',ch='#d9d4ca',coif='couronne',sc='gris',style='costume',haut='#7a5a3f',bas='#4a3a2f',ch2='#2a201a',accent='#3f7f63',moust='#d9d4ca',g=14),brune=dict(peau='#c98a5f',ch='#4a2314',coif='chignon',sc='brun',style='robe',haut='#e0a030',bas='#b0701f',ch2='#7a3020',accent='#fff3d8',g=17))
    P={k:Perso(k,**v) for k,v in G.items()};O={k:Double(q) for k,q in P.items()}
    B=Perso('boul',peau='#f6c7a3',ch='#7a3a18',coif='chignon',sc='brun',style='tablier',haut='#e4615c',bas='#5a4238',ch2='#f3ede0',chapeau='toque',g=3,expr=('sourire','coin','clos'));BO=Double(B)
    b=Bati();b.met(sculpte([(lambda V,N,F:(V+[i*.19-.5,0,0],N,F))(*sph(.17,14,(1,1,.85))) for i in range(6)],.03,3,.008,6),mat('#c9803a',.6,'grain',3,.5,.4),v=0)
    for i in range(4):b.met(boite(.05,.24,.03,.012,2),mat('#f0cf96',.8),(-.36+i*.24,0,.142),(0,0,.5),v=0)
    b.fin('pain',B.br[1]).location=(0,-.72,-1.85);b=Bati();b.met(boite(.62,.03,.84,.012,2),mat('#fbf0d2',.85,'enduit',2,.2),v=0);b.met(boite(.66,.02,.88,.012,2),mat('#a8432f',.6),(0,.015,0),v=0);g=texte('RECETTE',.1,.02);b.met(g,mat('#a8432f',.6),(0,-.02,.27),v=0)
    for i in range(4):b.box(.42-.08*(i%2),.008,.022,mat('#8a7a66',.8),(0,-.02,.1-i*.1))
    rc=b.fin('recette',B.br[0]);rc.location=(0,-.62,-1.86);rc.rotation_euler=(1.2,0,0)
    ob=[x for q in[*P.values(),*O.values(),B,BO] for x in q.objs];tous=[q.root for q in[*P.values(),*O.values(),B,BO]]
    def on(v):
        def f():
            for q in statiques:q.visible_shadow=True
            for r in tous:voir(r,0)
            for q in v:voir(q.root,1)
        return f
    def nues(v):
        def f():
            on(v)()
            for q in statiques:q.visible_shadow=False
        return f
    TR=dict(gars=(-.7,-1.2,1),bleu=(1.5,2.6,2.6),dame=(-2.4,4.6,1.4),vieux=(4.7,6.5,1.7),brune=(-4.6,7.6,.8));Z=lambda x:.13 if abs(x)>3.3 else 0
    def gens(t,f,L,g=1.):
        for k,q in P.items():x,y,h=TR[k];q.pose((x,y-t*.75,Z(x)),0,t,t*6.2+x,br=((0,.04),(0,.04)),tete=(0,.15*math.sin(t+x),0));q.mine(next(iter(q.f)),f);O[k].suit(h*g,L['sol'][0])
    def p1(u,s,t,f):gens(t,f,OUV);cadre((mix(1.5,.35,u),mix(-9.4,-7.6,u),mix(4.6,1.75,outC(u))),(mix(.1,0,u),mix(6,8,u),mix(1.0,2.5,u)),58,.02,f=8,t=t)
    def p2(u,s,t,f):q=P['gars'];q.pose((-.1,1.6-s*.55,0),.12,t,t*6.6,tete=(-.28*ss(.35,.6,u),.3*ss(.35,.6,u),0),br=((0,.05),(0,.05)));q.mine('inquiet' if u>.38 else 'sourire',f);O['gars'].suit(mix(.8,3.0,back(ss(.05,.62,u))),OUV['sol'][0],.4);cadre((mix(.9,.35,u),mix(-4.6,-5.4,u),mix(2.3,3.5,u)),(0,1.0,mix(.75,.3,u)),46,f=5,t=t);secoue(s,.62,.05)
    def p3(u,s,t,f):k=back(ss(.4,.6,u));B.pose((-4.5,-2.3,.13),.42,t,br=((mix(1.55,-.5,k),mix(.12,.25,k)),(1.15,.05)),tete=(.03,mix(0,-.35,k),.05));B.mine('sourire' if u<.42 else 'coin',f);BO.suit(1,JOUR['sol'][0]);cadre((mix(-2.6,-2.85,u),mix(-6.3,-5.85,u),mix(1.6,1.54,u)),(-4.45,-2.3,1.2),32,.015,f=2.2,t=t)
    SP=((-.93,-.1,.42),)
    def p4(u,s,t,f):B.pose((-4.75,-1.6,.13),PI/2-.5,t,br=((.2,.1),(1.15,.05)),tete=(0,-.2,0));B.mine('coin',f);BO.suit(mix(.8,3.6,back(ss(0,.5,u))),SP[0],.42);cadre((mix(1.7,2.1,u),mix(-6.6,-7.3,u),mix(3.6,4.3,u)),(mix(-4.0,-3.2,u),-1.4,.7),50,-.02,f=6,t=t);secoue(s,.7,.05)
    J2=dict(JOUR,sol=(SP[0],'#ffe2b4',5,1.))
    return ob,[('r1',0,m(8)+.07,OUV,on([*P.values(),*O.values()]),p1),('r2',m(8)+.07,m(13)+.07,OUV,on([P['gars'],O['gars']]),p2),('r3',m(13)+.07,m(18)+.07,dict(JOUR,sol=((.75,-.75,.62),'#ffe9c4',4.6,1.5)),on([B,BO]),p3),('r4',m(18)+.07,m(23)+.07,J2,nues([B,BO]),p4)]
