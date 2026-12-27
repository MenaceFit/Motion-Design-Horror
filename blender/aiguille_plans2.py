# Nouveaux plans de « Sans aiguilles » (charge par aiguille.py) : chaque coupe change de lieu, d'echelle et de couleur.
RAL=dict(croissant=(1.62,.10),tour=(1.33,0),attend=(1.0,2.0),corniche=(1.6,.0),seul=(1.5,.75),trotteuse=(1.3,.35),oeil=(1.27,0),midi=(1.12,0),ou=(.95,1.75),porte=(1.6,.1),quelle=(1,0),dame=(1.35,0),endormi=(1,0),coup=(.8,0))
CHA=dict(ciel=['#ffb060','#ff7a5a','#b04a8a','#4a2a7a'],sol=((-.55,-.66,.42),'#ffb868',5.4,.8),halo=('#ffcf80',.3,.4),brume=('#f08a60',40,.35,.62),amb=.70,expo=.14)
NUI=dict(ciel=['#5a4ab8','#2f2f90','#161a5c','#080a2c'],sol=((.35,.75,.55),'#a8b8ff',2.6,1.5),halo=('#c8c0ff',.2,.3),brume=('#3a3a98',40,.4,.6),amb=.62,expo=.22,etoiles=1.6,lampes=1)
GIV=dict(ciel=['#d8fbff','#7fe0f0','#28a0d8','#1260b0'],sol=((-.45,-.55,.70),'#f0faff',4.6,.8),halo=('#fff',.2,.3),brume=('#a8f0ff',35,.5,.7),amb=.85,expo=.10)
NEA=dict(ciel=['#140a08','#0a0608','#050308','#020104'],sol=((-.4,-.8,.5),'#ffd28a',2.2,2),halo=('#000',0,0),brume=('#000',900,0,0),amb=.5,expo=.15)
ROS=dict(ciel=['#ffe0c8','#ff9ac0','#c86ae0','#5a4ad0'],sol=((-.55,-.55,.62),'#ffe6c0',5.0,.8),halo=('#fff0d0',.3,.4),brume=('#ffb0c8',40,.4,.7),amb=.80,expo=.10)
ORO=dict(ciel=['#fff0a0','#ffc83a','#3ac0c8','#1470b8'],sol=((-.5,-.60,.62),'#ffe8a8',5.4,.7),halo=('#ffe890',.4,.5),brume=('#ffe090',50,.3,.6),amb=.78,expo=.10)
BEL=dict(ciel=['#ffe6b0','#a8dce8','#3a9ce0','#1a68c0'],sol=((-.52,-.62,.62),'#ffe2a8',5.4,.7),halo=('#ffe0a8',.2,.3),brume=('#d8ecf0',45,.3,.65),amb=.78,expo=.10)
GE2=dict(ciel=['#a8f0e8','#48c0c8','#1f80b0','#14508c'],sol=((-.50,-.62,.62),'#ffe8c0',4.4,1),halo=('#e9ffff',.12,.2),brume=('#70d0d0',45,.35,.7),amb=.82,expo=.14)
CO_M=dict(COMB,ciel=['#ff6aa0','#b03a98','#4a2a90','#18104a'],sol=((-.80,-.36,.34),'#ff9ab0',3.2,1));CO_V=dict(COMB,ciel=['#c8ff8a','#2ab090','#126a80','#0a2a4c'],sol=((-.80,-.36,.34),'#e8ffa0',3.2,1));CO_R=dict(COMB,ciel=['#ffc84a','#f04a2a','#8a1a3a','#2a0a2c'],sol=((-.80,-.36,.34),'#ffb050',3.6,1))
for n,L in dict(parade=CO_M,glisse=CO_V,saut=CO_R,coup=CO_R,rien=CO_V,attaque=CO_M,explose=CO_M,trotteuse=CO_V).items():PLANS_[n]['L']=L
PLANS_['croissant']['L']=PLANS_['attend']['L']=GE2;PLANS_['tour']['L']=GE2
N0=np.array([-300.,-300.,60.])
def vole_dragon(h,s,k=1.5,g=.5,am=1.,lat=2.4,ry=0.,nez=.22):
    """tete en h, le corps ondule derriere elle (vers +Y)"""
    P=lambda d:(h[0]+am*lat*math.sin(d*.26+s*4.)*min(1,max(0,d)/7)+ry*d,h[1]+d*.93 if d>0 else h[1]+d,h[2]+min(1,max(0,d)/9)*(3.2+2.2*math.sin(d*.34+s*3.)));MAG.dr.pose(P,g,k,nez=nez);return P
def cavaliere(h,s,k=1.5):
    for o in MAG.vo:o.scale=(.34,)*3;o.location=(h[0],h[1]+.75*k,h[2]+.72*k+.10*math.sin(s*14));o.rotation_euler=(-.10+.10*math.sin(s*9),.12*math.sin(s*7),0)
@plan_('dragon',CHA,FO,plus=('foule',))
def _(u,s,t):
    foule(s+4,99);h=np.array([mix(1.0,.05,u),mix(2.6,-8.5,max(0,u)**1.05),mix(3.5,2.2,ss(0,.9,u))]);vole_dragon(h,s,1.95,mix(.30,.85,ss(.38,.78,u)),nez=mix(.42,-.34,ss(.42,.85,u)));cavaliere(h,s,1.95);x=mix(-.75,-1.0,u);y=mix(-6.4,-9.4,u);G.pose((x,y,0),.10,t,tete=(0,.0,0));G.marche(s*17,.72,.5,course=1.);G.corps.rotation_euler[0]=.25;[G.main(i,(w*1.5,-.7+.5*math.sin(s*17+i*PI),2.9)) or G.tenir(i,'ouvert') for i,w in enumerate((-1,1))];G.mine(ouv=1.3,pup=.45,bouche='cri',bo=.8,so=.7,sa=-.7,sueur=(s*2)%1);cle_((x,y,0),(-1.0,-3.0,1.8),70,'#ffd0a0');eclaire(RIM,(4.5,h[1]-6,5),tuple(h),'#ffc890',700,2);cadre((mix(.55,.10,u),mix(-12.2,-12.4,u),mix(.75,1.35,u)),(mix(.1,.05,u),mix(2,-8,u),mix(3.4,1.75,u)),mix(66,72,u),mix(-.12,.10,u),f=9,t=t,net=mix(6,3,u),tremble=.8)
@plan_('voisine',CHA,FO+('ville',),plus=())
def _(u,s,t):
    h=np.array([0,mix(12,-2,u),9+.6*math.sin(s*6)]);vole_dragon(h,s+1,1.8,.25,lat=1.2);cavaliere(h,s+.3,1.8);v=np.array([h[0],h[1]+1.35,h[2]+1.35]);cle_(v,(-2.2,-3.0,2.0),260,'#ffe0b0',2);contre(v,(2.4,2.4,2.),300,'#ff6ab0');cadre(tuple(v+[mix(.75,-.15,u),mix(-4.1,-3.1,u),mix(2.0,1.55,u)]),tuple(v+[0,.2,1.05]),46,mix(.16,-.04,u),f=4,t=t,tremble=.8)
def lune(p,r,rz=0):MAG.lu.location=tuple(p);MAG.lu.scale=(r,)*3;MAG.lu.rotation_euler=(.2,rz,.4)
def facteur(p,s,rz=0):
    for o in MAG.fa:o.scale=(.36,)*3;o.location=(p[0],p[1],p[2]+.05*abs(math.sin(s*9)));o.rotation_euler=(.30,.05*math.sin(s*9),rz)
    return np.array(p)+[-.35,-.30,1.28]
@plan_('lune',NUI,PL)
def _(u,s,t):
    p=(mix(.9,.2,u),mix(-3.0,-5.4,u),0);h=facteur(p,s,-.12);m=np.array([mix(3.4,.6,u),mix(34,23,u),mix(24,12.5,ss(0,1,u))]);lune(m,9.5,s*.25);MAG.corde(h,m+[-1,-9.2,-1.5],1.5);cle_(p,(-1.8,-3,2.0),170,'#ffd8a0');eclaire(RIM,(1.5,8,8),(0,-5,1),'#ffeeb0',3200,5);cadre((mix(-1.5,-1.0,u),mix(-7.6,-9.4,u),mix(.35,.55,u)),(mix(1.0,.4,u),8,mix(6.4,7.4,u)),mix(76,70,u),mix(.12,-.04,u),f=10,t=t,net=5,tremble=.4)
@plan_('lune2',NUI,PL+('foule',))
def _(u,s,t):
    foule(s+3,99);p=(.6,mix(-1.0,-2.0,u),0);h=facteur(p,s+1,-.12);m=np.array([mix(3,-.5,u),mix(40,27,u),mix(40,17,max(0,u)**1.2)]);lune(m,13.5,.6+s*.2);MAG.corde(h,m+[-1,-12.6,-4],2);eclaire(KEY,(mix(3,0,u),10,24),(0,-2,0),'#ffeeb0',2600,8);cadre((mix(-7.5,-1.5,u),mix(-16.5,-17.5,u),mix(3.0,8.5,u)),tuple(m*np.array([.8,1,1])+[0,0,mix(-14,-5,u)]),mix(70,74,u),mix(-.22,.05,u),f=14,t=t,net=18,tremble=.5)
def reine(p,s,e=0,k=.36):
    for o in MAG.gi:o.location=(p[0],p[1],p[2]+.06*math.sin(s*5));o.rotation_euler=(-.06,.05*math.sin(s*4),e);o.scale=(k,)*3
@plan_('gele',GIV,PL+('foule',))
def _(u,s,t):
    foule(s+2,99);z=1.5*math.sin(min(1,s/.34)*PI)*.8 if s<.34 else 0;reine((0,-2.4,z),s);MAG.eclot(MAG.cr,(0,-2.4),10.5,mix(0,12.5,ss(.20,1.,u)),110,(.9,3.4),1.1,rit=.5,av=.35,sec=lambda p:abs(p[0]-mix(0,.42,(-p[1]-2.4)/9))<.62 and p[1]<-2.6);etinc(s-.34,(0,-3.0,.4),8,30);cle_((0,-2.4,0),(-1.6,-3.2,1.8),150,'#fff');contre((0,-2.4,0),(2,3,3),250,'#3affff');cadre((mix(-.9,.45,u),mix(-6.4,-11.6,u),mix(.55,1.05,u)),(0,-2,mix(1.6,2.2,u)),mix(58,64,u),mix(-.14,.08,u),f=7,t=t,net=mix(4,8,u),tremble=.6)
@plan_('gele2',GIV,PL+('foule','rang'))
def _(u,s,t):
    foule(2.9,0);x=mix(-1.9,.9,ss(0,1,u))
    for i,o in enumerate(MAG.cr[:78]):R=random.Random(i);cx=-4.6+9.2*(i+.5)/78+R.uniform(-.1,.1);dv=(i*7)%3;y=(-7.42,-6.45,-7.62)[dv]+R.uniform(-.1,.1);z=R.uniform(*((.45,1.15),(1.3,2.5),(.25,.7))[dv]);k=back(min(1,max(0,(-3.2+8.6*u-cx)/1.1)));o.location=(cx,y,0);o.rotation_euler=(.12*(dv!=1),R.uniform(-.28,.28),R.uniform(0,6));o.scale=(max(.001,k*z*.9),)*2+(max(.001,k*z),)
    cle_((x,-7,0),(-1,-2.8,2),160,'#e8ffff');cadre((x-.5,mix(-10.6,-10.2,u),mix(.7,1.25,u)),(x+.6,-6.8,1.28),50,mix(.12,-.08,u),f=5,t=t,net=3.6,tremble=.4)
def gros_rouages(s,v=1.,yy=3.):
    for i,(o,(x,y,z,r)) in enumerate(zip(ROUE[:36:1],[(3.2*math.cos(i*2.4+.3)*(1+.055*i),yy+(i%6)*.9-2.*(i%5==0),3.4*math.sin(i*2.4+.3)*(1+.055*i),3.2+(i*7%5)*.9) for i in range(36)])):
        if i%6>3:o.location=LOIN;continue
        o.location=tuple(N0+[x,y,z]);o.rotation_euler=(PI/2,0,v*s*(1 if i%2 else -1)*(2.2-.25*(i%4))+i);o.scale=(r,)*3
def neant(p=(0,0,0),e=1.):
    q=N0+np.array(p);eclaire(KEY,tuple(q+[-3,-4,3]),tuple(q),'#ffc878',900*e,1.6);eclaire(RIM,tuple(q+[4,2.5,2]),tuple(q),'#3a8cff',700*e,2.);eclaire(DIAL,tuple(q+[-4,3,-3]),tuple(q),'#ff6a2a',500*e,2.)
@plan_('cadran',NEA,())
def _(u,s,t):
    gros_rouages(s);neant();MAG.mw.location=tuple(N0);MAG.mw.rotation_euler=(.05*math.sin(s*3),0,mix(.75,.0,ss(0,.8,u)));MAG.mw.scale=(1.,)*3;n=min(3,int(s/.4));q=s-n*.4;m=56+n+back(min(1,q/.09)) if n<3 else 59+(0 if s<9 else 0);MAG.heures(m/60+11,m);k=ss(0,1,u);cadre(tuple(N0+[mix(-2.6,.25,k),mix(-4.4,-2.3,k),mix(1.7,.15,k)]),tuple(N0+[0,0,mix(.2,.12,k)]),mix(58,46,k),mix(-.7,.0,k),f=5,t=t,net=mix(4.9,2.2,k),tremble=.3)
@plan_('minuit',NEA,())
def _(u,s,t):
    gros_rouages(s+1.6,2.);c=.62;neant(e=1+3*(s>c)*math.exp(-max(0,s-c)*5));MAG.mw.location=tuple(N0);v=.02*math.sin(s*90)*(s<c)*(s>.2);MAG.mw.rotation_euler=(0,v,0);m=59-.35*ss(.1,c-.06,s)+1.35*back((s-c+.05)/.08) if s>c-.05 else 59-.35*ss(.1,c-.06,s);MAG.heures(12 if s>c else 11.98,m);e=max(0,s-c);MAG.on.location=tuple(N0+[0,-.35,0]) if e>0 else LOIN;MAG.on.scale=(.3+9*e,)*3;etinc(e*.55 if s>c else -1,N0+[0,-.3,.1],10,44,0,dirn=(0,-1,.1),gr=9);k=ss(0,c,s)-1.0*outC(e/.4);cadre(tuple(N0+[mix(.9,.15,k),mix(-2.1,-1.2,k),mix(-.5,.30,k)]),tuple(N0+[0,0,mix(.1,.52,k)]),mix(56,40,k),mix(.30,-.10,k),f=3.5,t=t,tremble=.5)
@plan_('envol',ORO,PL+('mages','foule'))
def _(u,s,t):
    foule(s+5,99);monte(s*3.4+.95,0);braises(1+s*2,t);cle_((0,-3,1),(-2,-4,1),260,'#fff0c0',2);cadre((mix(-1.6,1.2,u),-7.6,mix(.35,.55,u)),(mix(.4,-.2,u),1,mix(3.0,5.4,u)),74,mix(.2,-.12,u),f=9,t=t,net=5,tremble=.6)
@plan_('fleurs',ROS,PL+('foule',))
def _(u,s,t):
    foule(s+5,99);MAG.fleurs(46,mix(1.2,11,max(0,u)**.8),(0,2),14,sec=lambda p:abs(p[0]-.4*0)<1.2 and p[1]<-3,t=t);z=mix(1.0,7.6,ss(0,1,u));cle_((0,-4,z),(-2,-5,1),500,'#fff0e0',3);cadre((mix(1.5,-1.0,u),mix(-10.4,-11.6,u),z),(0,2,z+mix(.8,-1.0,u)),70,mix(-.22,.14,u),f=9,t=t,net=8,tremble=.4)
@plan_('maisons',ORO,('place','tour','cadran','verre','nues_haut','foule','mages'))
def _(u,s,t):
    foule(s+5,99);monte(4+s,0);MAG.maisons(t*1.5,13,back(min(1,(s+.10)/.65)));h=np.array([mix(-9,7,u),mix(22,2,u),mix(16,9,u)]);vole_dragon(h,s*1.4+2,1.3,.5,ry=-.55);cle_((0,-6,1),(-1,-4,1),200,'#fff0c0',2);cadre((mix(-1.8,1.6,u),mix(-9.5,-11,u),mix(.4,1.2,u)),(mix(-1.2,1.0,u),14,mix(8.5,11,u)),76,mix(.24,-.16,u),f=12,t=t,net=16,tremble=.6)
def monde_magique(s,t0=6.):
    """tout a la fois ; s fige = temps arrete"""
    foule(s+3,99);monte(4+s,0);MAG.maisons(t0+s,13);MAG.fleurs(30,99,(0,9),16,sec=lambda p:abs(p[0])<2.6 and p[1]<7 or abs(p[0])<5 and p[1]<1,t=t0+s,h=(1.,4.2));MAG.eclot(MAG.cr,(7.8,-3.),4.6,99,46,(.7,2.4),.6,gr=2,sec=lambda p:p[0]<4.2)
    for i in range(46,86):o=MAG.cr[i];R=random.Random(i);a=i*2.4;r=3.6*math.sqrt((i-45)/40);o.location=(-9.0+r*math.cos(a),1.5+r*math.sin(a),0);o.rotation_euler=(-.25*math.sin(a),.25*math.cos(a),a);z=R.uniform(.6,2.2);o.scale=(z*.85,z*.85,z)
def dragon_place(s,c=(0,6),r=9.,z=8.5,k=1.35):
    """il tourne au-dessus de la place"""
    P=lambda d:(c[0]+r*math.cos(s*1.5-d/r+PI*1.1),c[1]+r*math.sin(s*1.5-d/r+PI*1.1),z+1.7*math.sin(d*.22+s*2));MAG.dr.pose(P,.45,k,38)
@plan_('moi',BEL,FO+('mages',),plus=('foule',))
def _(u,s,t):
    monde_magique(s);dragon_place(s+1.2,(1,14),8,6.5,1.1);p=(0,-6.6,0);a=ss(.0,.22,s);G.pose(p,mix(.9,.06,a),t,tete=(.02,mix(.5,0,a),.10*ss(.5,.7,s)));G.main(1,(mix(1.5,.95,a),mix(0,-1.25,a),mix(-.1,1.15,a)),(1,.3,-.7),(-.4*a,0,0));G.tenir(1,'ouvert');G.main(0,(-1.5,0,-.1));G.mine(ouv=(1.0 if s<.42 else .62)*cl(s,1.7),sod=.7*(s>.42),so=.2,**dit(t,'coin'));bon(0,.12*math.sin(s*5),0);cle_(p,(-1.6,-3.0,1.7),95,'#ffe8c8');contre(p,(2.2,2.4,2.4),200,'#4ad8ff');k=ss(0,1,u);cadre((mix(.9,.12,k),mix(-9.0,-8.75,k),1.50),(0,-6.6,mix(1.40,1.52,k)),mix(46,40,k),mix(.10,-.02,k),f=3.2,t=t)
@plan_('essaie',BEL,FO+('mages',),plus=('foule',))
def _(u,s,t):
    monde_magique(s+1);dragon_place(s+2.3,(-1,14),8,7.5,1.1);p=(0,-6.6,0);ef=s<.40;v=.03*math.sin(s*85)*ef;G.pose((v,p[1],0),0,t,tete=(.25*ef,0,.14*(s>.62)),pen=.12*ef);[G.main(i,(w*(1.5 if ef else mix(1.5,1.25,ss(.4,.55,s))),-1.0,mix(2.5,2.7,s) if ef else mix(2.5,1.1,ss(.40,.58,s))),(w,.4,-.5)) or G.tenir(i,'prise' if ef else 'ouvert') for i,w in enumerate((-1,1))]
    if ef:G.mine(ouv=0,bouche='dents',bo=.4,sa=.8,so=-.1,sueur=(s*2)%1)
    elif s<.62:G.mine(ouv=1.25,pup=.7,bouche='o',bo=.3,so=.6,rx=.5,ry=-.2)
    else:G.mine(ouv=.45*cl(s,2.4),bouche='plat',**{} if bo(t)<.1 else dict(bo=.4)) if bo(t)<.1 else G.mine(ouv=.45,**dit(t,'plat'))
    etinc(s-.40,(.45,-7.1,.95),1.4,5,gr=4);cle_(p,(-1.6,-3.0,1.7),95,'#ffe8c8');contre(p,(2.2,2.4,2.4),200,'#4ad8ff');k=ss(.36,.60,s);cadre((mix(-.7,-.1,k),mix(-9.6,-9.0,k),mix(.8,1.35,k)),(0,-6.6,mix(1.30,1.42,k)),mix(48,44,k),mix(-.10,.0,k),f=3.6,t=t,tremble=.5*ef+.05)
@plan_('vide',NEA,())
def _(u,s,t):
    gros_rouages(1.6+.10*math.exp(-s*8),1.);neant(e=.9);a=-1.35*(1-math.exp(-s*3))+.12*math.sin(s*9);MAG.mw.location=tuple(N0);MAG.mw.rotation_euler=(.10*math.sin(s*7)*math.exp(-s*2),.06*math.sin(s*5),0)
    for i,(q,L) in enumerate(((s-.12,0),(s-.02,1))):MAG.h[i].location=(.15*max(0,q)*(1 if i else -1),-.15-.3*max(0,q),-7.5*max(0,q)**2);MAG.h[i].rotation_euler=(max(0,q)*3,(11.98*PI/6 if i==0 else -.1)+max(0,q)*7*(1 if i else -1),0)
    k=ss(0,1,u);cadre(tuple(N0+[mix(.15,-.35,k),mix(-2.0,-2.7,k),mix(.1,-.35,k)]),tuple(N0+[0,0,mix(.05,-.02,k)]),mix(48,54,k),mix(.06,-.12,k),f=4,t=t,tremble=.15)
@plan_('colis',BEL,FO+('mages',),plus=('foule',))
def _(u,s,t):
    monde_magique(s+2);h=np.array([mix(-14,9,u),-3.4+.5*math.sin(s*4),2.6+.5*math.sin(s*6)]);MAG.dr.pose(lambda d:(h[0]-d*.95,h[1]+1.2*math.sin(d*.3),h[2]+min(1,max(0,d)/6)*(1.2+1.3*math.sin(d*.4-s*3))),.5,1.15)
    x=mix(-4.4,3.6,u);j=max(0,math.sin((u-.36)/.28*PI))*.75 if .36<u<.64 else 0;p=(x,-8.4,j);G.pose(p,PI/2-.30,t,tete=(.0,-.45,0));G.marche(s*17,.75,.4,course=1.,bras=False);G.corps.rotation_euler[0]=.22;[G.main(i,(w*.62,-1.45,.45)) or G.tenir(i,'ouvert') for i,w in enumerate((-1,1))];COL_.location=(x+.62,-8.55,.82+j+.06*abs(math.sin(s*17)));COL_.rotation_euler=(.04*math.sin(s*13),.14*math.sin(s*11),0);COL_.scale=(.72,)*3;G.mine(ouv=.62 if j==0 else 1.2,bouche='coin' if j==0 else 'dents',rx=-.3,sod=.5,sueur=(s*1.3)%1);G.cou.rotation_euler=(0,.1*math.sin(s*9),-.75)
    MAG.cr[100].location=(mix(-4.4,3.6,.5),-8.3,0);MAG.cr[100].scale=(.62,)*3;cle_(p,(-1.0,-3,2.2),140);contre(p,(1.5,2.6,2.6),200,'#ff9a4a');cadre((x+mix(1.7,.2,u),mix(-12.4,-11.9,u),mix(.75,.95,u)),(x+.35,-8.2,1.38),52,mix(.08,-.08,u),f=5,t=t,tremble=.7)
STOP=.87
@plan_('stop',BEL,FO+('mages','ville'),plus=('foule',))
def _(u,s,t):
    """tout bouge... et plus rien. La camera, elle, continue."""
    q=min(s,STOP);monde_magique(q+3);dragon_place(q*1.5+4.2,(1,14),9,8.5,1.35);y=-3.5;p=(mix(-1.6,.2,min(1,s/1.15)),y,0);G.pose(p,PI/2-.6 if s<1.15 else mix(PI/2-.6,-.9,ss(1.2,1.6,s)),t,tete=(-.15,0,0));s<1.15 and G.marche(s*14,.6,.4,course=.6);COL_.location=(p[0]+.62 if s<STOP else mix(-1.6,.2,STOP/1.15)+.62,y-.2,.85);COL_.scale=(.66,)*3;G.mine(ouv=1.1);cle_(p,(1.5,-4.5,4),420,'#fff0d0',2);k=ss(0,.62,u);e=max(0,s-STOP);a=mix(-2.0,-1.30,k)+.10*e;r=mix(19,16.5,k);cadre((r*math.cos(a),4+r*math.sin(a),mix(3.5,10.5,k)-.6*e),(0,mix(6,1.0,k),mix(6.5,2.4,k)),mix(74,66,k),mix(-.26,.10,k)-.05*e,f=14,t=t if s<STOP else 0,net=14,tremble=.4 if s<STOP else .0)
def arrete(d=(1,14),v=9,z=8.5,k=1.35):monde_magique(STOP+3);dragon_place(STOP*1.5+4.2,d,v,z,k)
@plan_('quoi',GE2,FO+('mages',),plus=('foule',))
def _(u,s,t):
    arrete();p=(0,-6.6,0);n=int(s/.30);G.pose(p,(.35,-.35,.05,.05,.05)[min(4,n)],t,tete=(.02,(.5,-.5,0,0,.0)[min(4,n)],(0,0,0,.14,.14)[min(4,n)]));[G.main(i,(w*1.5,-.1,.0)) for i,w in enumerate((-1,1))];G.mine(**[dict(ouv=1.15,rx=.9,bouche='plat',so=.4),dict(ouv=1.15,rx=-.9,bouche='o',bo=.2,so=.5),dict(ouv=1.35,pup=.38,bouche='dents',so=.7,sa=-.8,sueur=.3),dict(ouv=.75,bouche='plat',so=.1,sod=.8),dict(ouv=.62,bouche='coin',sod=.8,sa=.2)][min(4,n)]);cle_(p,(-1.6,-3.0,1.7),95,'#ffe8c8');contre(p,(2.2,2.4,2.4),220,'#3ad8ff');d=(2.9,2.6,2.0,2.15,2.05)[min(4,n)];cadre(((.3,-.3,0,.1,.05)[min(4,n)],-6.6-d,1.48),(0,-6.6,1.50),42,(.05,-.05,0,.04,.0)[min(4,n)],f=3,t=t,tremble=.05)
@plan_('fige',GE2,FO+('mages',),plus=('foule',))
def _(u,s,t):
    """toc toc : il range un colis dans la gueule du dragon"""
    monde_magique(STOP+3);h=np.array([1.75,-4.7,1.8]);vole_dragon(h,1.2,1.25,.50,nez=-.05);cavaliere(h,.3,1.25);p=(-.50,-8.0,0);a=ss(.0,.28,s);b=ss(.42,.58,s);G.pose(p,mix(1.75,.35,b),t,pen=.12*(1-b),tete=(.05,.0,.12*b));G.main(1,(mix(.9,1.2,b),mix(-1.7,-1.1,b),mix(1.6,2.35,b)+.12*math.sin(s*28)*b),(1,.3,-.6),(-2.4*b,0,0));G.tenir(1,'ouvert');G.main(0,(-1.3,-.3,.3));COL_.location=tuple(np.array([mix(.1,1.55,a),mix(-7.8,-6.6,a),mix(1.0,.92,a)]));COL_.scale=(.55,)*3;COL_.rotation_euler=(0,0,.4);G.mine(ouv=.62*cl(s,.2),bouche='coin' if s>.4 else 'plat',sod=.75,so=.1,rx=.7*(1-b));cle_((0,-7,0),(-1.6,-3.2,2.0),190,'#ffe8c8',2);contre(p,(-1.8,2.6,2.6),220,'#3ad8ff');k=ss(0,1,u);cadre((mix(1.5,-.3,k),mix(-11.9,-11.6,k),mix(.8,1.4,k)),(mix(.35,.15,k),-7.4,mix(1.55,1.62,k)),mix(58,54,k),mix(.14,-.05,k),f=5,t=t,net=4)
@plan_('almahaut',BEL,HT+('ville',),hs='J')
def _(u,s,t):
    p=L_(-.6,-8.3,0);J.pose(tuple(p),.1,t,tete=(.05,0,.1*math.sin(s*9)));[J.main(i,(w*(1.3+.35*math.sin(s*17+i)),-.3,3.0),(w,.3,-.4)) or J.tenir(i,'ouvert') for i,w in enumerate((-1,1))];J.mine(ouv=1.1,bouche='ouvert',bo=.6,so=.4);jour(.9);cle_(p,(-2,-3,1.6),150);k=ss(0,1,u);cadre(tuple(L_(mix(-34,-3.2,k),mix(-52,-14.8,k),mix(-24,.6,k))),tuple(L_(mix(0,-.5,k),-6,mix(8,1.9,k))),mix(66,46,k),mix(-.35,.03,k),f=10,t=t,net=mix(60,6.6,k),tremble=.4)
def almaj(s,t,p,b):
    J.pose(p,.05+.08*math.sin(s*3),t,tete=(.05*math.sin(s*4),0,.10*math.sin(s*4.4)),pen=.10*b)
@plan_('alma',BEL,HT+('ville',),hs='J')
def _(u,s,t):
    p=tuple(L_(-.6,-8.3,0));almaj(s,t,p,0);a=math.sin(s*15);J.main(1,(1.7+.3*a,-.35,2.8),(1,.4,-.3),(-2.8,0,.3*a));J.tenir(1,'ouvert');J.main(0,(-1.35,-.5,.4),(-1,.8,0));J.mine(ouv=1.05*cl(s,.9),so=.35,bouche='large' if bo(t)>.1 else 'sourire',bo=min(1,.2+bo(t)*.8));jour(.5);cle_(p,(-1.5,-3,1.6),95,'#ffe8c8');contre(p,(2.2,2.4,2.4),220,'#ff9a3a');k=ss(0,1,u);cadre(tuple(np.array(p)+[mix(-1.4,.5,k),mix(-4.2,-3.4,k),mix(1.2,1.55,k)]),tuple(np.array(p)+[.05,0,1.42]),42,mix(-.08,.05,k),f=3.6,t=t)
@plan_('alma2',ROS,HT+('ville',),hs='J')
def _(u,s,t):
    p=tuple(L_(-.6,-8.3,0));d=ss(0,.2,s);almaj(s,t,p,1);J.main(1,(.55,mix(-1.1,-1.85,d),mix(1.0,1.62+.10*math.sin(s*14),d)),(1,.4,-.3),(-1.35,0,0));J.tenir(1,'index');J.main(0,(-1.5,.2,.3),(-1,.8,0));J.mine(ouv=.9,ouvd=.0 if s>.95 else None,so=.1,sa=.3,sod=.4,**dit(t,'coin'));jour(.5);cle_(p,(-1.5,-3,1.6),95,'#ffe8c8');contre(p,(2.2,2.4,2.4),220,'#ff5ab0');cadre(tuple(np.array(p)+[mix(.25,.1,u),mix(-2.7,-2.35,u),1.50]),tuple(np.array(p)+[0,0,1.46]),40,mix(.05,-.03,u),f=2.8,t=t)
@plan_('monte',GE2,FO+('mages',),plus=('foule',))
def _(u,s,t):
    arrete((0,20),7,9);y=mix(-8.6,1.5,max(0,u)**1.3);p=(0,y,0);G.pose(p,PI,t,tete=(.3,0,0));G.marche(s*18,.78,.5,course=1.);G.corps.rotation_euler[0]=.42;G.mine();cle_(p,(-1.6,-3.0,1.4),120,'#ffe8c8');contre(p,(-2.4,1.8,2.2),160,'#ffd9a8');cadre((mix(.7,.2,u),y-mix(2.0,3.6,u),mix(.35,.9,u)),(0,y+8,mix(2.4,6.5,u)),mix(70,78,u),mix(.10,-.08,u),f=9,t=t,net=3.,tremble=1.)
@plan_('dos',HAU,('tour','cadran','verre','corniche','garde','ville','nues'))
def _(u,s,t):
    """le dragon fige est devenu un escalier"""
    k=1.7;H=np.array([.5,YF-30,82.]);Dn=np.array([.05,-.78,-.62]);P=lambda d:tuple(H+Dn*d+np.array([1.5*math.sin(d*.2),0,1.1*math.sin(d*.33)])*min(1,max(0,d)/5));MAG.dr.pose(P,.7,k,40);d=mix(26,7,u);b=(d/(k*.62*2))%1;c=np.array(P(d))+np.array([-.15,-.62,.78])*1.12+[0,0,.55*4*b*(1-b)];G.pose(tuple(c),PI,t,pen=.25,tete=(.15,.55*(s>.95),0));G.marche(s*13,.8,.5,course=1.);[G.main(i,(w*1.7,-.2,2.0+.6*math.sin(s*13+i*PI)),(w*.4,.9,-.3)) or G.tenir(i,'ouvert') for i,w in enumerate((-1,1))];G.mine(ouv=1.0,**dit(t,'dents'),so=.4,sa=-.2);cle_(c,(-2.6,-2.4,1.8),150);contre(c,(2.4,1,2.6),200,'#4ad8ff');q=ss(0,1,u);cadre(tuple(c+[mix(-2.2,2.6,q),mix(-4.6,-5.2,q),mix(1.7,1.0,q)]),tuple(c+[0,mix(1.5,3.,q),mix(.6,1.4,q)]),mix(56,66,q),mix(.20,-.14,q),f=7,t=t,net=5.5,tremble=.8)
@plan_('msaut',ORO,('tour','cadran','verre','corniche','garde','ville','nues'))
def _(u,s,t):
    """de toit en toit, au-dessus du vide"""
    C=np.array([0,YF-34,78.]);Q=[(-6.5,-4,-1.5),(-1.4,2.5,.6),(4.4,8.5,3.0),(11,3,9),(-13,9,6),(-9,18,12),(9,-10,-6),(2,-18,-9)]
    for i,o in enumerate(MAG.ma[:8]):o.location=tuple(C+Q[i]+[0,0,-10.8 if (i*3)%8%2 else -8.4]);o.rotation_euler=(.10*math.sin(i*3),.13*math.sin(i*5),.4*math.sin(i*2));o.scale=(.92,)*3
    n=0 if u<.5 else 1;q=(u-.5*n)*2;a,b=C+Q[n]+[0,2,.2],C+Q[n+1]+[0,2,.2];e=ss(.08,1,q);z=4*q*(1-q);c=a+(b-a)*e+[0,0,2.0*z+.35];G.pose(tuple(c),PI-.7+.5*math.sin(q*PI),t,pen=.2,tete=(.1,.6,0));[G.pied(k,(w*.45,(-.85 if (k+n)%2 else .9)*z,.55*z)) or G.main(k,(w*(1.6+.3*z),-.3,1.0+1.5*z),(w*.4,.9,-.3)) or G.tenir(k,'ouvert') for k,w in enumerate((-1,1))];G.mine(ouv=1.15,**dit(t,'sourire'),so=.5);cle_(c,(-2.4,-3.0,1.8),180);cadre(tuple(c+[mix(2.6,-1.5,u),mix(-5.6,-6.6,u),mix(3.6,1.6,u)]),tuple(c+[.2,1,mix(-.3,1.0,u)]),mix(62,58,u),mix(-.22,.16,u),f=8,t=t,net=6.5,tremble=.8)
@plan_('derriere',HAU,DE)
def _(u,s,t):
    """il parle ; derriere lui, un oeil se leve"""
    p=L_(.35,-6.0,0);r=ss(1.22,1.42,s);G.pose(tuple(p),PI+.05,t,tete=(.0,1.0*r,.08*(1-r)));G.main(0,(-1.5,0,-.05));G.main(1,(1.5,0,-.05));G.mine(ouv=(1.0 if s<.8 else 1.3)*cl(s,1.2),pup=.9 if s<.8 else .42,rx=.0 if s<.8 else .75,bouche='plat' if s<.8 else 'dents',so=.1+.5*(s>.8),sa=-.6*(s>.8),sueur=(s*.9)%1 if s>.8 else 0);z=mix(-3.6,2.3,ss(.10,1.35,s));y=-12.6;T.pose(tuple(L_(-1.5,y,z)),PI-.15,.12,.08*math.sin(s*4),.15+.45*ss(1.0,1.5,s),t,[tuple(L_(-1.5+x_,y+y_,z_)) for x_,y_,z_ in((2.9,2.9,.3),(3.4,1,.2),(3,-2,-2),(-2.7,2.9,.3),(-3.4,1,.2),(-3,-2,-2))],(-.2,.1));eclaire(KEY,tuple(L_(1.9,-2.8,2.7)),tuple(L_(.35,-6,1.4)),'#ffd0a0',90,1.5);eclaire(RIM,tuple(L_(1.5,-9.5,5)),tuple(L_(-1.5,y,z)),'#ff5a4a',700,2);k=ss(0,1,u);cadre(tuple(L_(mix(1.0,.75,k),mix(-3.0,-2.6,k),1.50)),tuple(L_(mix(.05,-.10,k),-6.4,mix(1.45,1.62,k))),mix(42,48,k),mix(-.05,.05,k),f=4,t=t,net=3.4,tremble=.15)
@plan_('mange',CO_M,HT)
def _(u,s,t):
    """les montres de ceux qu'elle a manges"""
    g=.55+.55*math.sin(s*7.5);x,y,z=-.2,-4.6,3.4;T.pose(tuple(L_(x,y,z)),mix(-.25,.2,u),.22,.06*math.sin(s*3),max(.05,g),t,[tuple(L_(*q)) for q in PT(x,y,0,s,.12,5)],(.25*math.sin(s*3),.35),bal=2.2);jour(.9);eclaire(KEY,tuple(L_(-2.6,-9.5,2.0)),tuple(L_(x,y,z)),'#ffc0d8',420,1.8);eclaire(RIM,tuple(L_(3.6,-7,1.0)),tuple(L_(x,y,2)),'#3ae0ff',420,1.6);k=ss(0,1,u);cadre(tuple(L_(mix(-2.6,1.1,k),mix(-8.2,-7.4,k),mix(.55,1.75,k))),tuple(L_(mix(-.3,-.1,k),y,mix(1.9,3.5,k))),mix(52,50,k),mix(.22,-.10,k),f=5,t=t,net=mix(3.6,3.0,k),tremble=.5)
@plan_('peur',CO_R,HT)
def _(u,s,t):
    AS(s,t);epee_cadran(PI-.12);n=min(3,int(s/.29));G.main(0,(-1.3,-.7,-.25));G.main(1,(1.3,-.7,-.25));G.cou.rotation_euler=(-.05,(.35,-.35,0,.1)[n],(.0,.0,.05,.14)[n]);G.mine(**[dict(ouv=1.35,pup=.36,bouche='dents',so=.8,sa=-.8,rx=.4,sueur=.2),dict(ouv=1.35,pup=.36,bouche='cri',bo=.3,so=.8,sa=-.8,rx=-.4,sueur=.6),dict(ouv=.0,bouche='vague',sa=-.5),dict(ouv=.7,bouche='plat',sa=.75,ry=-.4)][n]);p=L_(.05,-1.35,0);eclaire(KEY,tuple(L_(-1.4,-4.4,2.2)),tuple(p+[0,0,.9]),'#ffb890',85,1.4);contre(p,(2.0,-1.0,2.0),90,'#3ae0ff');d=(2.7,2.35,2.2,2.0)[n];cadre(tuple(L_((.4,-.35,.1,.0)[n],-1.55-d,(1.05,.85,.95,.95)[n])),tuple(L_(.05,-1.5,.98)),44,(.10,-.10,.0,.02)[n],f=3.4,t=t,tremble=.4)
@plan_('paupiere',ROU,HE)
def _(u,s,t):
    """derriere le cadran : quelque chose dort"""
    W_['AIG'][0].scale=W_['AIG'][1].scale=(.001,)*3;g=.085+.03*math.sin(s*4);W_['pau'][0].rotation_euler=(-g,0,0);W_['pau'][1].rotation_euler=(.5*g,0,0);FX.update(pup=.3,lueur=.55+.25*math.sin(s*5));eclaire(DIAL,tuple(L_(0,-12,30)),tuple(L_(0,0,26)),'#ff8a4a',5200,16);k=ss(0,1,u);cadre(tuple(L_(mix(-19,9,k),mix(-19,-13,k),mix(20,24.5,k))),tuple(L_(mix(-9,-5,k),4,mix(26.5,26.2,k))),mix(60,54,k),mix(-.25,.12,k),f=14,t=t,net=26,tremble=.3)
@plan_('aigu',FINA,HT,hs='G')
def _(u,s,t):
    """le long de la lame, jusqu'a ses yeux"""
    p=L_(3.5,-6.4,0);G.pose(tuple(p),.20,t,tete=(.0,mix(-.35,.0,ss(1.2,1.5,s)),.05));G.main(1,(1.0,-1.35,1.05),(1,.4,-.5));G.tenir(1,'prise');tip=epee(G,1,(-.62,-.22,.62));G.main(0,(-1.5,.0,-.1));G.mine(ouv=1.1*cl(s,1.0),pup=.7,rx=-.6 if s<1.2 else .2,ry=-.1,bouche='vague',so=.4,sa=-.4);b=np.array(EPEE.location);jour(.7);cle_(p,(-1.6,-3,1.7),90);eclaire(RIM,tuple(b+[-1.2,-1.2,1.8]),tuple(b+[-.6,0,.8]),'#ff4a2a',20+45*abs(math.sin(s*5)),.8);k=ss(.0,.86,u);w=tip+(b-tip)*mix(.26,.74,k);e=p+np.array([.0,0,1.46]);q=ss(.60,.95,u);c=w*(1-q)+e*q;cadre(tuple(c+[mix(-.35,.10,q),mix(-1.15,-2.7,q),mix(.25,.05,q)]),tuple(c),mix(40,42,q),mix(-.5,.02,q),f=mix(3,3,q),t=t,tremble=.1)
