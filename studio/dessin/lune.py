"""« Le porteur de lune », conte dessine. python lune.py sortie.mp4 [a,b] | planche.jpg t,t,t | image.png t | temps.json"""
import nuit as N
from ombres import *
import gens
_bo=bo
def bo(x,y,l,ha,r=0):return _bo(x,y,l,ha,max(r,2.5))  # un rectangle parfait perd son remplissage inverse dans Skia : tout devient lisere
PL=[('porte',3.7,[(.1,'Dans ma ville,'),(1.0,'la lune ne se lève pas'),(2.4,'*toute seule.*')]),
('marches',3.1,[(.1,'Chaque soir,'),(.95,'quelqu’un la porte.'),(2.0,'*3 000 marches.*')]),
('mer',3.6,[(.1,'Si elle n’est pas là-haut'),(1.35,'à minuit…'),(2.2,'la *mer se lève.*')]),
('papi',2.8,[(.1,'Depuis quarante ans,'),(1.35,'c’est *mon grand-père.*')]),
('gateau',2.9,[(.1,'Il a raté'),(1.0,'tous *mes anniversaires.*')]),
('dit',3.2,[(.1,'« Ta lune,'),(1.0,'tu l’aimes *plus que moi ! »*')]),
('regarde',3.0,[(.1,'Il n’a rien répondu.'),(1.5,'Il a regardé *ses mains.*')]),
('tombe',3.0,[(.1,'Ce soir-là,'),(1.2,'il est *tombé.*')]),
('roule',3.1,[(.1,'La lune a roulé'),(1.5,'*jusqu’en bas.*')]),
('vague',2.7,[(.1,'Et la mer'),(1.1,'*s’est levée.*')]),
('pousse',3.1,[(.1,'Alors j’ai poussé.'),(1.6,'*Toute seule.*')]),
('mains',3.8,[(.1,'Puis une main.'),(1.15,'Puis dix.'),(2.1,'Puis *toute la ville.*')]),
('montee',3.2,[(.1,'On l’a portée'),(1.4,'*tous ensemble.*')]),
('leve',3.3,[(1.7,'Il était *minuit.*')]),
('decouvre',3.0,[(.1,'Et là-haut,'),(1.2,'j’ai compris.')]),
('taches',4.3,[(.1,'Les taches sur la lune…'),(1.75,'c’est *ses mains.*'),(3.05,'*Quarante ans* de ses mains.')]),
('fin',5.4,[(.2,'Regarde-la ce soir.'),(2.0,'La toute petite, en bas…'),(3.7,'c’est *la mienne.*')])]
SON=dict(porte=[(0,'vent',.6),(.1,'pas_lourds',1),(0,'lune',.8)],marches=[(0,'vent',.7),(.1,'pas_lourds',.5),(2.0,'cloche',.6)],mer=[(0,'mer',.8),(1.35,'cloche',.8),(2.2,'vague',.8)],papi=[(0,'souffle_papi',1),(.1,'pas_lourds',.8)],gateau=[(.2,'bougies',.8)],dit=[(0,'coup',.6)],regarde=[(.1,'horloge_lente',.8)],tombe=[(0,'pas_lourds',.8),(1.05,'glisse_pied',1),(1.25,'impact',1)],roule=[(0,'roule',1),(2.75,'impact',.9)],vague=[(0,'vague',1.2),(.1,'grave',1)],pousse=[(0,'racle',.6),(1.5,'racle',.6),(0,'mer',.6)],mains=[(.1,'paume',1),(1.15,'paume',.9),(1.32,'paume',.9),(1.46,'paume',.9),(1.6,'paume',.9)]+[(2.1+.09*i,'paume',.8) for i in range(9)],montee=[(0,'marche',1),(0,'mer',.8)],leve=[(.05,'lune',1.),(.55,'impact',.9),(.6,'retombe',1),(1.7,'cloche',1),(2.3,'cloche',.8)],decouvre=[(.2,'ting',.6)],taches=[(1.75,'paume',.8)],fin=[(0,'mer',.35),(3.7,'ting',.9)])
# ================= la lune
MARIA=((-.30,-.42,.27),(.20,-.38,.19),(.38,-.10,.22),(-.60,-.05,.24),(-.42,.12,.20),(-.16,.36,.20),(.70,-.32,.11),(.60,.16,.17),(.40,.28,.12),(-.50,.40,.13),(.02,-.12,.13))
def paume(cv,x,y,s,a,c='#6f7486',al=.55,gauche=0):
    with en(cv,x,y,s,a,-1 if gauche else 1,1):
        p=pt(c,al);cv.drawPath(bl([(-30,-14),(-24,-34),(0,-40),(24,-34),(31,-8),(26,24),(0,36),(-24,26)]),p)
        for q0,q1,r in(((-23,-30),(-34,-76),9),((-7,-38),(-10,-94),10),((10,-38),(14,-90),10),((25,-28),(35,-68),8),((28,6),(60,-22),10)):cv.drawPath(tube([q0,((q0[0]+q1[0])/2,(q0[1]+q1[1])/2),q1],r,r*.8),p)
PR=[]
for i,(x,y,r) in enumerate(MARIA):
    for j in range(int(5+r*34)):
        a,q=h(i,j)*2*pi,r*math.sqrt(h(i,j,2));PR.append((x+cos(a)*q,y+sin(a)*q,h(i,j,3)*70-35+(180 if h(i,j,7)>.88 else 0),.00072*(.9+.3*h(i,j,4)),h(i,j,5)>.5,.16+.22*h(i,j,6)))
def lune(cv,x,y,R,rot=0,al=1,petite=0,mer=1.):
    """disque peint ; les « mers » sont faites de dizaines d'empreintes de mains"""
    with en(cv,x,y,R,rot):
        c=cer(0,0,1);cv.drawPath(c,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(-.15,-.2),1.25,[K('#f3ecd4'),K('#eadcb0'),K('#c9a670')],[0,.55,1])));cv.save();cv.clipPath(c,skia.ClipOp.kIntersect,True)
        for i in range(34):
            a,q=h(i,21)*2*pi,math.sqrt(h(i,22))*.95;r=.018+.05*h(i,23)**2;X,Y=cos(a)*q,sin(a)*q;cv.drawPath(cer(X,Y,r),pt('#d8bf8c',.45));cv.drawPath(cer(X+r*.18,Y+r*.2,r*.84),pt('#fff6d6',.6))
        for mx,my,r in MARIA:cv.drawPath(cer(mx,my,r,r*.86),pt('#6d7090',.42*al*mer,.045))
        for X,Y,a,s,g,q in PR:paume(cv,X,Y,s,a,'#474d6e',q*1.75*al,g)
        for i in range(12):a=i*.55;trait(cv,[(.07+cos(a)*.05,.70+sin(a)*.05),(.07+cos(a)*(.16+.14*h(i,31)),.70+sin(a)*(.16+.14*h(i,31)))],'#fffdf0',.008,.55)
        cv.drawPath(cer(.07,.70,.045),pt('#fffdf0',.8))
        if petite:paume(cv,.12,.48,.00085,-8,'#2c3768',.95*petite)
        cv.drawPath(hors(cer(0,0,1),-.05,-.06),pt('#b98f6a',.35,.06));cv.restore()
def eclat(cv,x,y,R,a=1):
    """couronne : la lumiere est autour du disque, presque rien dessus, sinon les empreintes et les personnages brulent"""
    for k,c,f in((2.7,'#8fb0ff',.34),(1.7,'#ffe0a0',.50)):
        q=1/k;p=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),R*k,[K(c,.02*a),K(c,.03*a),K(c,f*a),K(c,f*.3*a),K(c,0)],[0,q*.95,q*1.01,q+(1-q)*.42,1]));cv.drawRect(skia.Rect.MakeLTRB(x-R*k,y-R*k,x+R*k,y+R*k),p)
def ciel(cv,t,c=('#060b26','#122456','#2b4a86','#5f7fb4'),y1=1300,n=90):
    cv.drawRect(GR,deg(0,-200,0,y1,list(c)))
    for i in range(n):x,y=h(i,41)*1500-200,h(i,42)*y1*1.05-100;cv.drawPath(cer(x,y,1.2+2.6*h(i,43)**3),pt('#ffffff',.35+.6*abs(sin(t*1.6+i*2.1))))
    for i in range(6):x,y=h(i,44)*1100,150+h(i,45)*700;[cv.drawPath(tube([(x+k*30-160,y+k*16),(x+40,y+8+k*16),(x+240-k*30,y+k*14)],2,2,rm=15),pt('#8fa8e0',.10,8)) for k in range(3)]
def mer_(cv,t,y,c='#17386b',c2='#0a1a40',refl=None,n=8,amp=1.):
    for k in range(n):
        u=k/(n-1);Y=y+(u**1.5)*760;A=(5+26*u)*amp;P=[(-300,Y+400)]+[(x,Y+A*sin(x*(.017-.010*u)+t*(1.2+.5*u)*(1 if k%2 else -1)+k*1.9)) for x in range(-300,1401,50)]+[(1400,Y+1400),(-300,Y+1400)]
        cv.drawPath(poly(P),pt(mel(c,c2,u)));p=skia.Path();p.addPoly([skia.Point(*q) for q in P[1:-2]],False);cv.drawPath(p,pt('#a8c8f0',.30+.2*u,0,2+4*u))
    if refl:
        for i in range(46):u=h(i,51);Y=y+8+u**1.6*640;w=(30+150*u)*(.4+h(i,52));X=refl+(h(i,53)-.5)*(90+260*u)+14*sin(t*2+i);trait(cv,[(X-w/2,Y),(X+w/2,Y)],'#ffe9b0',3+6*u,(.3+.5*abs(sin(t*2.3+i*1.7)))*(1-.4*u))
def maison(cv,x,y,l,ha,k,lum=1,t=0):
    c,o=(('#a85a4c','#4e2440'),('#c08a50','#5e3a40'),('#5f7f98','#26395a'),('#8a6a8a','#3a2850'),('#4f8a80','#1f4454'))[k%5];pi_(cv,bo(x,y-ha,l,ha+30),c,(-l*.3,0,o),(3,-2,'#ffe9c0'),8)
    pi_(cv,poly([(x-l*.12,y-ha),(x+l*1.12,y-ha),(x+l*.5,y-ha-l*.62)]),mel('#3a3f66',o,.3),(-l*.25,0,'#1a1c3a'),(3,-3,'#ffe9c0'),6)
    for i in range(2):
        for j in range(max(1,int(ha/70))):
            on=h(k,i,j)<lum;a,b=x+l*(.18+.4*i),y-ha+16+j*62;cv.drawRect(skia.Rect.MakeXYWH(a,b,l*.24,34),pt('#ffcf6a' if on else '#141a38'))
            if on:cv.drawRect(skia.Rect.MakeXYWH(a+l*.11,b,3,34),pt('#7a4a3a'))
def village(cv,lum=1,x0=-60,x1=1140,y=1420,g=0):
    for r in range(3):
        for i in range(12):
            x=x0+(x1-x0)*i/11+(r%2)*46+18*h(i,r,g);maison(cv,x-40,y-84+r*92+20*h(i,r,1),78+20*h(i,r,2),96+80*h(i,r,3),i*3+r+g,lum)
# --- rocher et escalier
ZIG=[(250,1340),(900,1200),(330,1060),(830,930),(420,800),(760,690),(500,590),(640,500)]
def surz(u):
    L=[math.dist(a,b) for a,b in zip(ZIG,ZIG[1:])];s=max(0,min(1,u))*sum(L)
    for (a,b),l in zip(zip(ZIG,ZIG[1:]),L):
        if s<=l:k=s/l;return a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k
        s-=l
    return ZIG[-1]
def rocher(cv,lampes=1,t=0):
    pi_(cv,bl([(60,1500,1),(170,1300),(260,1080),(300,900),(380,760),(430,620),(520,500,1),(760,490,1),(800,640),(850,800),(880,960),(960,1140),(1010,1320),(1080,1500,1)]),'#3f4a78',(-150,40,'#161d42'),(7,-7,'#d8dcff'),40)
    for i in range(40):
        x,y=300+h(i,61)*560,620+h(i,62)*800;trait(cv,[(x,y),(x+30+40*h(i,63),y+24),(x+44+60*h(i,64),y+80)],'#161d42',5,.45)
    for a,b in zip(ZIG,ZIG[1:]):
        n=int(math.dist(a,b)/16);trait(cv,[(a[0],a[1]+12),(b[0],b[1]+12)],'#10163a',22,.6,5)
        for i in range(n+1):k=i/n;x,y=a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k;cv.drawRect(skia.Rect.MakeXYWH(x-10,y,20,9),pt('#b8bce0' if i%2 else '#8f94c0'))
    if lampes:
        for i in range(22):x,y=surz(i/21);cv.drawPath(cer(x,y-16,4),pt('#ffd880'));halo(cv,x,y-16,34,'#ffb050',.35)
def vague(cv,t,m,a=1.,x0=0):
    """mur d'eau venant de la droite, crete enroulee au-dessus de la ville. m 0..1 hauteur"""
    if m<=.01:return
    cv.save();cv.translate(x0,1560);cv.scale(1,mix(.05,1,m));cv.translate(0,-1560);w=12*sin(t*1.7)
    corps=[(1500,1700,1),(1500,200,1),(1280,120+w),(1000,110+w),(730,190+w),(520,340+w),(430,500+w),(440,590+w,1),(560,520+w),(690,540+w),(770,680),(790,880),(740,1120),(600,1380),(300,1560),(-100,1700,1)];p=bl(corps);cv.drawPath(p,deg(400,150,900,1600,['#6fc0dc','#2a78ac','#123a72','#081c48']));cv.save();cv.clipPath(p,skia.ClipOp.kIntersect,True)
    for i in range(15):
        k=i/14;q=(t*.05)%.0714;kk=k+q;trait(cv,[(300+520*kk,1640),(690+380*kk,1300-60*kk),(800+440*kk,900-140*kk),(760+500*kk,560-250*kk),(600+560*kk,400-190*kk),(470+440*kk,520-200*kk)],'#bfeaf6' if i%3 else '#0a2656',8 if i%3 else 20,.42)
    cv.drawPath(tube([(560,560+w),(700,570),(790,760),(780,960),(660,1260)],10,60,rm=40),pt('#051438',.55,30));cv.restore()
    for i in range(46):
        k=i/45;j=k*5;P=[(1300,120),(1000,110),(730,190),(520,340),(430,500),(440,600)];n=min(4,int(j));f=j-n;x,y=P[n][0]+(P[n+1][0]-P[n][0])*f,P[n][1]+(P[n+1][1]-P[n][1])*f+w;r=(24+34*h(i,71))*(.7+.6*k);cv.drawPath(cer(x+16*sin(t*2+i),y+12*sin(t*2.6+i*2),r),pt('#f4fbff' if i%2 else '#c4e6f4'))
    for i in range(40):u=(t*(.35+.3*h(i,72))+h(i,73))%1;x=440+h(i,74)*520;y=480+(x-440)*-.45+u*620;cv.drawPath(cer(x-60*u,y+w,(4+10*h(i,75))*(1-u*.5)),pt('#eaf8ff',.9*(1-u)))
    cv.restore()
# ================= Lina et papi
CIRE,CIREO='#f5b52e','#a8622c'
def noirs():gens.ROUX,gens.ROUXO='#3b3157','#1a1632'
def lina_tete(cv,**k):
    s=gens.ROUX,gens.ROUXO;noirs();L=k.get('L',LN);li=(L['c']*L['la'],-3,L['li'])
    for q in(-1,1):pi_(cv,bl([(q*104,-70),(q*150,-50),(q*166,20),(q*140,86),(q*120,96),(q*104,40)]),'#3b3157',(-L['c']*16,16,'#1a1632'),li);cv.drawPath(cer(q*122,-36,13),pt('#e2542b'))
    mina_tete(cv,**k);gens.ROUX,gens.ROUXO=s
def lina_dos(cv,L=LN):
    s=gens.ROUX,gens.ROUXO;noirs();li=(L['c']*L['la'],-3,L['li'])
    pi_(cv,bl([(-110,-60),(-124,-140),(-84,-222),(0,-246),(84,-222),(124,-140),(110,-60),(60,-6),(-60,-6)]),'#3b3157',(-L['c']*40,24,'#1a1632'),li,9);trait(cv,[(0,-240),(4,-120),(0,-10)],'#1a1632',6,.8)
    for q in(-1,1):
        for i in range(3):trait(cv,[(q*(20+26*i),-226+i*18),(q*(50+26*i),-140+i*14),(q*(84+10*i),-60)],'#1a1632',4,.5)
        pi_(cv,bl([(q*96,-74),(q*146,-50),(q*160,20),(q*136,88),(q*112,96),(q*98,40)]),'#3b3157',(-L['c']*16,16,'#1a1632'),li);cv.drawPath(cer(q*118,-40,13),pt('#e2542b'))
    gens.ROUX,gens.ROUXO=s
def lina_corps(cv,bas=230,L=LN,mg=(-76,130),md=(76,130),cg=None,cd=None,jambes=1,dos=0,marche=None):
    c=L['c'];li=(c*L['la'],-2,L['li'])
    if jambes:
        for s in(-1,1):
            dy=0 if marche is None else -22*max(0,sin(marche*7+(0 if s>0 else pi)));pi_(cv,tube([(s*32,bas-30),(s*34,bas+40+dy)],20,18),'#3f5f98',(-c*9,0,'#24355e'),li);pi_(cv,bl([(s*34-26,bas+28+dy),(s*34+26,bas+28+dy),(s*34+28,bas+84+dy),(s*(34+16)+18,bas+100+dy),(s*34-30,bas+100+dy)]),'#d8452f',(-c*12,10,'#7a1f30'),li)
    b=bl([(-48,0),(48,0),(74,60),(106,bas-10),(92,bas+16),(0,bas+24),(-92,bas+16),(-106,bas-10),(-74,60)]);pi_(cv,b,CIRE,(-c*30,16,CIREO),li,10)
    if not dos:
        trait(cv,[(0,14),(0,bas+16)],CIREO,5,.8);[cv.drawPath(cer(14,54+i*50,8),pt('#fff0c0')) for i in range(4)];[pi_(cv,bo(s*52-24,bas-74,48,44,8),mel(CIRE,CIREO,.18),(0,-10,CIREO)) for s in(-1,1)]
    else:pi_(cv,bl([(-60,-2),(60,-2),(56,54),(0,86),(-56,54)]),mel(CIRE,'#ffffff',.12),(0,18,CIREO),li)
    for s,m,co in((-1,mg,cg),(1,md,cd)):
        if m is None:continue
        co=co or ((s*66+m[0])/2+s*24,(34+m[1])/2+14);pi_(cv,tube([(s*52,30),co,m],29,24,rm=29),CIRE,(-c*14,12,CIREO),li,6);main(cv,m[0],m[1],19,a=math.degrees(math.atan2(m[1]-co[1],m[0]-co[0])))
def casquette(cv,L,dos=0):
    li=(L['c']*L['la'],-3,L['li']);pi_(cv,bl([(-104,-176,1),(-118,-232),(-60,-276),(20,-282),(96,-250),(110,-176,1),(40,-196),(-40,-196)]),'#2f4a78',(-L['c']*30,16,'#15234a'),li,9)
    if not dos:pi_(cv,bl([(-92,-190),(0,-206),(96,-190),(112,-164),(0,-172),(-108,-164)]),'#223a66',(0,10,'#101c40'),li)
def papi_tete(cv,L=LN,casq=1,**k):
    k={'lk':(0,0),'cl':0,'o':0,'sm':0,'tri':0,'tour':0}|k;d=k['tour']*20;li=(L['c']*L['la'],-3,L['li']);homme_tete(cv,'#f1ebe0','#a99fb8',0,1,L=L,**k)
    pi_(cv,bl([(-90,-86),(-60,-50),(d-52,-36),(d,-26),(d+52,-36),(60,-50),(90,-86),(96,-10),(66,70),(20,120),(0,132),(-24,118),(-66,70),(-96,-10)]),'#f1ebe0',(-L['c']*34,26,'#a99fb8'),li,10)
    for i in range(-3,4):trait(cv,[(i*22+d*.5,-10),(i*18,40),(i*12,96)],'#a99fb8',5,.6)
    bouche(cv,d*1.1,-8,17,k['o'],k['sm']);pi_(cv,bl([(d-62,-22),(d-34,-50),(d,-42),(d+34,-50),(d+62,-22),(d+24,-20),(d,-32),(d-24,-20)]),'#fbf7ee',(0,9,'#a99fb8'))
    if casq:casquette(cv,L)
def papi_corps(cv,L=LN,**k):homme_corps(cv,c1='#2f5a78',c2='#142c50',L=L,**k)
def papi_profil(cv,q,s=1.,marche=1,trb=0):
    """de profil, plie en deux, monte vers la droite. pieds en (0,0) ; la charge repose vers (-10,-250)"""
    L=(3,-6,'#fff0c0');a=q*4.2*marche
    with en(cv,0,0,s,trb):
        for k in(1,0):
            f=a+k*pi;x,y=34*cos(f),-22*max(0,sin(f));pi_(cv,tube([(-18,-104),(8+x*.5,-58+y*.6),(x-6,-14+y)],22,16),'#3a4468' if k else '#4a5680',(-8,0,'#1c2448'),L);pi_(cv,bl([(x-24,-20+y),(x+4,-22+y),(x+30,-6+y),(x+28,4+y),(x-24,4+y)]),'#5a3428',(0,8,'#2a1420'),L)
        b=2*sin(a*2);pi_(cv,bl([(-52,-96),(-66,-170+b),(-30,-226+b),(34,-226+b),(66,-180+b),(40,-120),(20,-80),(-40,-78)]),'#2f5a78',(-26,22,'#142c50'),L,8)
        with en(cv,72,-196+b,.44,14):
            pi_(cv,bl([(-70,-110),(-20,-150),(50,-130),(66,-70),(92,-46),(66,-30),(40,20),(-40,20),(-76,-40)]),'#efc0a0',(-20,20,'#b87a68'),(4,-6,'#fff0c0'));pi_(cv,bl([(-40,-30),(20,-34),(64,-26),(70,30),(40,96),(-6,80),(-50,30)]),'#f1ebe0',(-20,20,'#a99fb8'),(4,-6,'#fff0c0'));trait(cv,[(26,-76),(38,-68),(50,-76)],'#1c2040',8);trait(cv,[(20,-100),(40,-108),(56,-100)],'#f1ebe0',12)
            pi_(cv,bl([(-84,-90),(-80,-160),(-10,-190),(60,-164),(70,-120),(112,-104),(108,-94),(40,-104),(-30,-92)]),'#2f4a78',(-20,20,'#15234a'),(4,-6,'#fff0c0'))
        for k in(0,1):x=-40+50*k;pi_(cv,tube([(30-20*k,-204+b),(56-50*k,-250+b),(x,-262+b)],17,13),'#2f5a78',(-6,8,'#142c50'),L);main(cv,x-4,-266+b,13,'#e8b48c','#b87a68',-120)
def lunaire(cv,x,y,R,amb='#22356e',k=1.):
    with lumiere(cv,amb):cv.drawRect(GR,rad(x,y,R*5.2,'#ffeec4',.95*k));cv.drawRect(GR,rad(x,y,R*2.3,'#fff6dc',.9*k))
LM=dict(c=1,li='#fff0c0',la=7)
def gens_(cv,x,y,s,k,q,L=(0,-6,'#fff0c0'),bras=1):
    """petit habitant vu de dos, bras leves"""
    c,o=(('#b8504a','#5a1f3a'),('#4f8a80','#1c3c50'),('#c8923f','#6a3a34'),('#7a5a98','#34245a'),('#5a7ab0','#22345e'),('#d8d0c0','#7a7690'))[k%6];ch=('#5a3a34','#e8e0d4','#2a2440','#a8502e','#c89a4a')[k%5];j=5*abs(sin(q*5+k*1.7))
    with en(cv,x,y-j*s,s):
        for d in(-1,1):trait(cv,[(d*14,-40),(d*16,j*(d>0))],'#1e2444',17)
        pi_(cv,bl([(-34,-120),(34,-120),(46,-34),(-46,-34)]),c,(-14,8,o),L,5)
        if bras:[pi_(cv,tube([(d*30,-108),(d*50,-150),(d*34,-196)],12,9),c,None,L) for d in(-1,1)];[cv.drawPath(cer(d*34,-200,10),pt('#efc0a0')) for d in(-1,1)]
        pi_(cv,cer(0,-152,33),ch,(-10,10,mel(ch,'#0a0a20',.5)),L,4)
# ================= plans
def bas_ville(cv,t,y=1750):
    for i in range(26):
        x=-80+i*52+20*h(i,81);yy_=y+90*h(i,82);cv.drawPath(bo(x,yy_-60,44,90),pt(('#33406e','#2a3462','#3c3a68')[i%3]));cv.drawPath(poly([(x-6,yy_-60),(x+50,yy_-60),(x+22,yy_-92)]),pt('#1a2148'));cv.drawRect(skia.Rect.MakeXYWH(x+12,yy_-42,12,16),pt('#ffcf6a'))
def escalier(cv,dx_,pas=74,haut=46,y0=1420,x0=-400):
    """marches de profil qui montent vers la droite"""
    P=[(x0-dx_,3000)];x,y=x0-dx_,y0+400*46/74
    for i in range(26):P+=[(x,y),(x+pas,y)];x+=pas;y-=haut
    P.append((x,3000));p=poly(P);pi_(cv,p,'#4a5488',(0,90,'#141a40'),None,40)
    x,y=x0-dx_,y0+400*46/74
    for i in range(26):cv.drawRect(skia.Rect.MakeXYWH(x,y-3,pas+3,12),pt('#e4e2ff',.9));cv.drawRect(skia.Rect.MakeXYWH(x,y+9,pas,12),pt('#0e1438',.5));x+=pas;y-=haut
def porte_(cv,t,q,d):
    s=t*62;z=1.0+.0*t
    with vue(cv,540,960-10*t,1.10-.035*t,1,-2+.7*t):
        ciel(cv,t,y1=1700);mer_(cv,t,1500,'#234a86','#0a1a44',refl=300);bas_ville(cv,t,1640)
        y=lambda x:1420+400*46/74-(x+400+s)*46/74
        mx,my=500,930-6*sin(q*8.4);lune(cv,mx,my-2*sin(q*4.2),385,-7+t*3+1.2*sin(q*4.2));eclat(cv,mx,my,385)
        escalier(cv,(s)%74,y0=1470)
        papi_profil(cv,q,1.28*1.12) if 0 else None
        with en(cv,520,1470+400*46/74-(520+400)*46/74+14):papi_profil(cv,q,1.32)
        lunaire(cv,mx,my,385,'#2a3f7a')
        for i in range(26):u=(t*.16+h(i,91))%1;a=h(i,92)*2*pi;R=400+230*u;cv.drawPath(cer(mx+cos(a)*R,my+sin(a)*R+60*u,2+4*h(i,93)),pt('#fff3c0',.9*sin(pi*u)))
def pano(cv,t,q,u,m=0,lum=1,R=74,file=0,lun=1,mxy=None,amb='#26396e'):
    ciel(cv,t);mer_(cv,t,1130,'#28508c','#0c1c48',refl=None)
    vague(cv,t,m)
    rocher(cv,lampes=lum,t=t);x,y=surz(u);mx,my=mxy or (x,y-R-34)
    if lun:lune(cv,mx,my,R,u*500,petite=0)
    if file:
        for i in range(file):
            a=u-.012*(i+1)*1.15
            if a>0:X,Y=surz(a);gens_(cv,X,Y+4,.34,i,q,bras=i<3)
        for i in range(5):gens_(cv,x-44+i*22,y+4,.40,i+2,q)
    elif lun and not mxy:papi_profil_(cv,x,y,q)
    village(cv,lum)
    with lumiere(cv,amb):
        if lun:cv.drawRect(GR,rad(mx,my,R*15,'#ffeec4',.85));cv.drawRect(GR,rad(mx,my,R*5,'#fff6dc',.9))
        if lum:cv.drawRect(GR,rad(540,1450,620,'#ffb060',.45*lum))
    if lun:eclat(cv,mx,my,R)
    return mx,my
def papi_profil_(cv,x,y,q):
    with en(cv,x,y+4,.24,0,1 if int(q*0)==0 else -1,1):papi_profil(cv,q)
def marches(cv,t,q,d):
    u=.30+.10*t
    with vue(cv,540,1000-30*t,1.32-.09*t):pano(cv,t,q,u)
def mer(cv,t,q,d):
    m=dx(seg(t,1.7,3.6))*.92
    with vue(cv,540,960,1.02+.05*seg(t,1.7,3.6),1,-1.2*m):
        pano(cv,t,q,.25,m,lum=1,lun=0,amb='#3a4c84')
    if t<2.05:
        a=1-seg(t,1.8,2.05);b=dep(seg(q,1.2,1.5))
        if b>0:
            with couche(cv,a):
                with en(cv,540,560,2.1*b):
                    cv.drawPath(cer(6,12,134),pt('#03061a',.6,16));pi_(cv,cer(0,0,130),'#c98238',(-20,14,'#6d3426'),(-5,-5,'#ffe0a0'));cv.drawPath(cer(0,0,106),pt('#f7ecd2'))
                    for i in range(12):g=i*pi/6;trait(cv,[(cos(g)*84,sin(g)*84),(cos(g)*96,sin(g)*96)],'#2a1a2a',7 if i%3==0 else 4)
                    trait(cv,[(0,0),(0,-52)],'#2a1a2a',12);w=-.12*(1-ex(seg(q,1.4,1.8)));trait(cv,[(0,0),(sin(w)*82,-cos(w)*82)],'#c0392b',8);cv.drawPath(cer(0,0,9),pt('#2a1a2a'))
def papi(cv,t,q,d):
    with vue(cv,540,960,1.02+.045*t,1,1.5*sin(q*3.2)):
        ciel(cv,t,('#0a1238','#1c3570','#3a5c9a','#6a88c0'),1900);lune(cv,560,190,860,8+2*t)
        b=9*sin(q*6.4)
        with en(cv,540,1130+b,2.15,2*sin(q*3.2)):
            L=dict(c=0.0001,li='#fff6d0',la=1);L=dict(c=1,li='#fff0c0',la=7);papi_corps(cv,L=L,bas=360,mg=(-206,-190),md=(206,-190),cg=(-196,-10),cd=(196,-10));papi_tete(cv,L=L,lk=(0,.25-.4*(q>1.4)),cl=1 if 1.25<q<1.4 else 0,sm=.1+.6*(q>1.4),tri=.4,o=.12*(q<1.2)*abs(sin(q*5)))
            for i in range(4):u=(q*.7+i*.25)%1;goutte(cv,(-86,84,-70,92)[i],-150+u*130,.7)
        with lumiere(cv,'#4a5a98'):cv.drawRect(GR,rad(560,300,1300,'#fff0cc',1.))
        halo(cv,560,150,900,'#ffe6a8',.22)
def gateau(cv,t,q,d):
    with vue(cv,540,1060,1.05+.035*t):
        cuisine(cv,q,lune=0);cv.save();cv.clipRect(skia.Rect.MakeXYWH(660,428,310,410));lune(cv,820,870-90*t,62,20);halo(cv,820,870-90*t,200,'#ffe6a8',.4);cv.restore()
        for r in((805,408,18,450),(640,620,350,14)):pi_(cv,bo(*r,3),'#e3cba4',(-6,6,'#9a7a6c'))
        chaise(cv,830,1240,1.05)
        with en(cv,400,1010+3*sin(q*1.6),1.3,-2):lina_corps(cv,jambes=0,mg=(-70,130),md=(70,130),L=LA);lina_tete(cv,tour=.6*dx(seg(q,.9,1.2)),lk=(.75*dx(seg(q,.9,1.2)),-.15),cl=1 if .8<q<.92 else 0,sm=-.55,L=LA);trait(cv,[(-40,-232),(0,-330),(40,-232)],'#4fb0a0',5);cv.drawPath(poly([(-46,-226),(46,-226),(0,-336)]),pt('#4fb0a0'));[cv.drawPath(cer((-16,14,0)[i],(-246,-256,-292)[i],8),pt('#ffe08a')) for i in range(3)];cv.drawPath(cer(0,-340,15),pt('#e2542b'))
        nap(cv,110,970,1260)
        pi_(cv,bo(400,1210,300,130,18),'#f6e6d0',(-50,20,'#b88a80'),(4,-4,'#fff6d8'));cv.drawPath(cer(550,1212,150,30),pt('#fff3e4'))
        for i in range(8):cv.drawPath(cer(418+i*38,1236+8*(i%2),22),pt('#e8707a'))
        for i in range(8):
            x=440+i*31;y=1204-10*sin(pi*i/7);pi_(cv,bo(x-5,y-58,10,58,3),('#5fb4c4','#f2c55a')[i%2]);f=1+.2*sin(q*20+i*2);cv.drawPath(bl([(x,y-96*f+4,1),(x+9,y-72),(x,y-60),(x-9,y-72)]),pt('#ffd860'));halo(cv,x,y-76,70,'#ffb040',.35)
        with lumiere(cv,'#4a4a78'):cv.drawRect(GR,rad(550,1120,760,'#ffc478',1.));cv.drawRect(GR,rad(820,800,360,'#a8c0ff',.5))
def dit(cv,t,q,d):
    k=q>1.0;s=max(0,q-1.0);a=14*math.exp(-s*5)*k
    with vue(cv,540+a*sin(q*90),960+a*sin(q*70),1.0+.04*t+.07*(ex(seg(s,0,.15)) if k else 0),1,-2+a*.05*sin(q*50)):
        with couche(cv,flou=11):cuisine(cv,q,lune=0)
        with en(cv,520,1150,2.65,-3 if k else 0):lina_corps(cv,jambes=0,mg=(-104,84) if k else (-80,130),md=(104,84) if k else (80,130),L=LA);lina_tete(cv,tour=.45,lk=(.55,-.35),sour=1,o=(.55+.25*sin(q*34)) if (q<.8 or k) and q<2.6 else 0,sm=-.4,larme=(.2+.5*seg(q,1.4,3)) if q>1.4 else 0,joue=.9,L=LA)
        with lumiere(cv,'#5a4a78'):cv.drawRect(GR,rad(760,1000,1100,'#ffbe78',1.))
def regarde(cv,t,q,d):
    k=dx(seg(t,1.25,1.7))
    with vue(cv,540,mix(960,1230,k),1.02+.03*t+.42*k):
        with couche(cv,flou=11):cuisine(cv,q,lune=0)
        with en(cv,540,990+3*sin(q*1.3),1.95):
            papi_corps(cv,bas=720,mg=None,md=None,L=LA);papi_tete(cv,casq=0,lk=(0,.1+.7*dx(seg(q,.9,1.3))),cl=1 if .75<q<.88 else (.35 if q>1.3 else 0),tri=1,sm=-.2,L=LA)
        for s in(-1,1):
            pi_(cv,tube([(540+s*250,1230),(540+s*270,1420),(540+s*168,1440)],70,48),'#2f5a78',(-20,20,'#142c50'),(4,-4,'#ffe0a0'))
            with en(cv,540+s*140,1392+4*sin(q*1.7+s),2.0,s*10,-s,1):
                c=pt('#dfa07c');cv.drawPath(bl([(-30,-14),(-24,-34),(0,-40),(24,-34),(31,-8),(28,28),(0,40),(-26,30)]),c)
                for q0,q1,r in(((-23,-30),(-34,-76),11),((-7,-38),(-10,-90),12),((10,-38),(14,-88),12),((25,-28),(35,-66),10),((28,6),(60,-20),12)):cv.drawPath(tube([q0,((q0[0]+q1[0])/2,(q0[1]+q1[1])/2),q1],r,r*.8),c)
                cv.drawPath(cer(0,0,24,26),pt('#fff0c8',.75,8));[cv.drawPath(cer(x,y,8),pt('#fff0c8',.8,3)) for x,y in((-34,-74),(-10,-88),(14,-86),(35,-64),(58,-20))]
                trait(cv,[(-22,-6),(0,4),(22,-12)],'#a8604c',3.5,.8);trait(cv,[(-16,-22),(4,-16),(24,-24)],'#a8604c',3.5,.8);trait(cv,[(14,-10),(4,10),(10,32)],'#a8604c',3.5,.8)
        for i in range(24):u=(t*.25+h(i,95))%1;cv.drawPath(cer(330+420*h(i,96)+18*sin(t+i),1420-260*u,3+3*h(i,97)),pt('#fff3c0',.9*sin(pi*u)*k))
        with lumiere(cv,'#54507c'):cv.drawRect(GR,rad(900,900,1300,'#ffc07a',.95));cv.drawRect(GR,rad(540,1400,420,'#fff0c8',.6*k))
        halo(cv,540,1390,330,'#ffe6a8',.30*k)
def tombe(cv,t,q,d):
    u=seg(q,1.05,1.5);f=dx(u);r=max(0,t-1.25);s=62*min(t,1.1);a=20*math.exp(-max(0,t-1.3)*5)*(t>1.3)
    with vue(cv,540+a*sin(t*90),940+a*sin(t*77),1.06,1,2-6*dx(seg(t,1.1,2.2))):
        ciel(cv,t,y1=1700);mer_(cv,t,1500,'#234a86','#0a1a44',refl=300);bas_ville(cv,t,1640)
        mx,my=500-240*r-420*r*r,930-70*sin(pi*min(1,r*1.6))*(r>0)+(240*r+420*r*r)*46/74+90*min(1,r*3);lune(cv,mx,my,385,-7+t*3-(80*r+90*r*r));eclat(cv,mx,my,385)
        escalier(cv,s%74,y0=1470);y=1470+400*46/74-(520+400)*46/74+14
        with en(cv,520+70*f,y-10*f,1,70*f):papi_profil(cv,q if q<1.05 else 1.05,1.32,trb=(6*sin(q*30) if .8<q<1.1 else 0))
        for i in range(12):
            v=seg(t,1.35,2.2)
            if 0<v<1:cv.drawPath(cer(620+(i-6)*34*(1+v),y-20-70*v*h(i,98),18*(1+v)),pt('#d8dcff',.35*(1-v),8))
        lunaire(cv,mx,my,385,'#263a74')
def roule(cv,t,q,d):
    u=(t/d);z=u**2.6;R=mix(46,900,z);x=540+70*sin(t*3.2)*(1-u);y=mix(690,1000,z)-abs(sin(t*6))*60*(1-z)-R*.35*(1-z);sh=6+26*z
    with vue(cv,540+sh*sin(t*61),960+sh*sin(t*83),1.04):
        ciel(cv,t,y1=900,n=40)
        cv.drawPath(poly([(470,760),(610,760),(1500,2200),(-420,2200)]),pt('#56609a'))
        for i in range(24):k=(i/23)**2.0;Y=770+1300*k;w=70+640*k;cv.drawRect(skia.Rect.MakeLTRB(540-w,Y,540+w,Y+3+26*k),pt('#8c96cc',.8));cv.drawRect(skia.Rect.MakeLTRB(540-w,Y+3+26*k,540+w,Y+8+48*k),pt('#1e2652',.6))
        for i in range(7):
            k=(i/6)**1.5
            for s in(-1,1):
                X=540+s*(80+520*k);l=74+330*k;ha=240+900*k;Y=790+760*k;c,o=(('#a85a4c','#4e2440'),('#c08a50','#5e3a40'),('#5f7f98','#26395a'),('#8a6a8a','#3a2850'))[(i*2+(s>0))%4];x0=X if s>0 else X-l
                pi_(cv,bo(x0,Y-ha,l,ha+200*k+40),c,(s*l*.4,0,o),(-s*(2+5*k),0,'#fff0c0'),4+16*k);pi_(cv,poly([(x0-l*.1,Y-ha),(x0+l*1.1,Y-ha),(x0+l*.5,Y-ha-l*.55)]),'#33396a',(s*l*.3,0,'#161a3c'),(-s*3,-3,'#fff0c0'))
                for j in range(2):
                    for g in range(2):cv.drawRect(skia.Rect.MakeXYWH(x0+l*(.16+.42*g),Y-ha*(.86-.36*j),l*.26,ha*.17),pt('#ffd070' if u*7>6-i+.3 else '#141a38'))
        lune(cv,x,y,R,-t*330)
        for i in range(18):v=(t*1.5+h(i,99))%1;a=pi*(.05+.9*h(i,100));cv.drawPath(cer(x+cos(a)*R*(1+.5*v),y+sin(a)*R*(1+.3*v),(6+12*h(i,101))*(1-v)*(.4+z)),pt('#ffe9b0',.9*(1-v)))
        lunaire(cv,x,y,max(R,150),'#22316a');eclat(cv,x,y,R,1-.75*z)
def vaguep(cv,t,q,d):
    m=.55+.45*dx(t/d)
    with vue(cv,560,mix(1120,930,dx(t/d)),1.24-.08*t,1,-2+1.*t):
        ciel(cv,t,('#050817','#0d1836','#1c3358','#33557c'));mer_(cv,t,1130,'#1d3d6c','#081434',amp=1.8);vague(cv,t,m);rocher(cv,0);village(cv,.12);lune(cv,250,1475,96,-40)
        for i in range(6):maison(cv,60+i*180,1640+30*h(i,1),130,150,i+2,.1)
        with lumiere(cv,'#3c5088'):cv.drawRect(GR,rad(250,1470,520,'#ffeec4',.9));cv.drawRect(GR,rad(700,500,800,'#a8dcff',.55))
        eclat(cv,250,1475,96,.8);pluie(cv,t)
def rampe_(cv,t,m=1.):
    """rue en escalier vue de derriere, montant vers le rocher ; la vague au fond"""
    ciel(cv,t,('#050817','#0d1836','#1c3358','#33557c'));
    for i in range(20):
        k=i/19;Y=1180+900*k**1.4;cv.drawRect(skia.Rect.MakeLTRB(-600,Y,1700,2600),pt(mel('#38427a','#5a66a4',(i%2)*.6)));cv.drawRect(skia.Rect.MakeLTRB(-600,Y,1700,Y+6+8*k),pt('#c8ccf4',.75));cv.drawRect(skia.Rect.MakeLTRB(-600,Y+6+8*k,1700,Y+16+22*k),pt('#141a40',.5))
def pousse(cv,t,q,d):
    e=abs(sin(q*3.6));g=-16*e;sl=30*max(0,sin(q*3.6+2.2))
    with vue(cv,540+4*sin(q*50)*e,1010,1.20-.05*t):
        rampe_(cv,t);mx,my=540,800+g;lune(cv,mx,my,560,10+5*e);eclat(cv,mx,my,560,.8)
        cv.drawPath(cer(540,1395,430,36),pt('#0a1034',.55,18))
        with en(cv,540+6*sin(q*40)*e,1520+sl,.98,4*sin(q*3.6)):lina_corps(cv,dos=1,mg=(-84,-190-sl*.6),md=(84,-190-sl*.6),cg=(-118,-70),cd=(118,-70),L=LM,marche=q);lina_dos(cv,LM)
        lunaire(cv,mx,my,560,'#22326a',.9);pluie(cv,t)
MN=[(1.15,-1,250,1010,0),(1.32,1,830,1040,1),(1.46,-1,150,1190,2),(1.60,1,940,1220,3)]+[(2.1+.09*i,-1 if i%2 else 1,(330,760,120,960,220,870,420,680,60)[i],(860,840,960,930,760,740,700,690,1080)[i],i+2) for i in range(9)]
def mainsp(cv,t,q,d):
    z=dx(seg(t,1.9,3.2));n=sum(q>=a for a,*_ in MN)
    with vue(cv,540,mix(1150,1010,z),mix(1.42,1.06,z)+.02*t):
        rampe_(cv,t);mx,my=540,760-60*dx(seg(t,2.8,3.8));lune(cv,mx,my,660,14);eclat(cv,mx,my,660,.7)
        if q>=.1 and 1:
            v=ex(seg(q,.1,.4));pi_(cv,tube([(1240,1560),(980,1480),(mix(1100,760,v),mix(1420,1190,v))],66,44),'#2f5a78',(-20,20,'#142c50'),(3,-7,'#fff0c0'));paume(cv,mix(1100,740,v),mix(1400,1160,v),1.05,-30,'#d9a07c',1,1)
        for a,s,x,y,k in sorted(MN,key=lambda m:m[3]):
            v=ex(seg(q,a-.12,a+.12))
            if v<=0:continue
            s=1 if x>540 else -1;c,o=(('#b8504a','#5a1f3a'),('#4f8a80','#1c3c50'),('#c8923f','#6a3a34'),('#7a5a98','#34245a'),('#5a7ab0','#22345e'),('#e8dcc8','#7a7690'))[k%6];hx,hy=mix(x+s*130,x,v),mix(1900,y,v);pi_(cv,tube([(x+s*190,2150),(x+s*130,(hy+2150)/2),(hx+s*12,hy+50)],58,31),c,(-14,16,o),(3,-6,'#fff0c0'));paume(cv,hx,hy,.86,-s*10,('#efc0a0','#c98a62','#8a5a44')[k%3],1,s<0)
            w=seg(q,a,a+.5)
            if 0<w<1:cv.drawPath(cer(x,y,60+130*w),pt('#fffbe0',.8*(1-w),0,8*(1-w)+1))
        with en(cv,540,1560,1.05):lina_corps(cv,dos=1,mg=(-80,-190),md=(80,-190),cg=(-116,-70),cd=(116,-70),L=LM,marche=q*.5);lina_dos(cv,LM)
        if z>.1:
            for i in range(9):gens_(cv,40+i*125,2120-260*z+30*(i%2),1.5,i,q)
        lunaire(cv,mx,my,660,mel('#22326a','#3a4480',z),.95)
def montee(cv,t,q,d):
    with vue(cv,560,mix(1040,900,t/d),1.12+.03*t,1,-1.5+1.*t):
        pano(cv,t,q,.60+.115*t,.92+.08*sin(t),lum=1,file=44,R=78,amb='#2c3f78')
        for i in range(60):u=(t*.10+h(i,111))%1;x,y=surz(.05+.6*h(i,112));cv.drawPath(cer(x,y-20-60*u,3),pt('#ffd880',.8*sin(pi*u)))
    pluie(cv,t)
def leve(cv,t,q,d):
    a=dx(seg(t,.15,2.4));m=1-dx(seg(t,.55,1.9));f=math.exp(-max(0,t-.55)*2.2)*(t>.55)
    mx,my=640,mix(388,250,a)-0
    with vue(cv,560+16*f*sin(t*60),mix(850,960,a),mix(1.36,1.0,a)):
        pano(cv,t,q,1,m,lum=1,file=60,R=78,mxy=(mx,my),amb=mel('#2c3f78','#46609c',a));
        with couche(cv,min(1,f*1.2+.12)):
            for i in range(24):g=i/24*2*pi+t*.1;w=.03+.03*h(i,5);cv.drawPath(poly([(mx+cos(g)*90,my+sin(g)*90),(mx+cos(g-w)*1700,my+sin(g-w)*1700),(mx+cos(g+w)*1700,my+sin(g+w)*1700)]),pt('#ffeeb8',.30,6))
        if t>.55:v=seg(t,.55,1.7);cv.drawPath(cer(mx,my,90+1300*v),pt('#fff6d8',.8*(1-v),6,30*(1-v)+2))
        halo(cv,mx,my,900,'#ffe6a8',.35*f+.12)
def decouvre(cv,t,q,d):
    with vue(cv,540,mix(1000,900,dx(t/d)),1.04+.05*t):
        ciel(cv,t,('#0a1238','#1a3270','#38599a','#7a98cc'),1900);lune(cv,540,560,600,0);eclat(cv,540,560,600,.8)
        for i in range(3):cv.drawPath(bl([(-300,1500+i*90),(200,1470+i*90),(700,1490+i*90),(1400,1470+i*90),(1400,2600),(-300,2600)]),pt(('#5a66a4','#434d88','#2c346a')[i]))
        with en(cv,540,1330+3*sin(q*1.6),1.35):lina_corps(cv,dos=1,mg=(-88,120),md=(88,120),L=LM);lina_dos(cv,LM)
        lunaire(cv,540,560,600,'#33468a',.95)
def taches(cv,t,q,d):
    a=dx(seg(t,0,1.6));b=dx(seg(t,2.9,4.2));R=mix(mix(900,3300,a),2300,b)
    fx,fy=-.30,-.42;cx,cy=540-fx*R*mix(.55,1,a),900-fy*R*mix(.4,1,a)
    cv.drawRect(GR,pt('#1a2a5c'));lune(cv,cx,cy,R,0,al=1.1,mer=.35)
    v=dep(seg(q,1.45,1.8),1.2)
    if q>1.35:
        x,y=mix(900,540,min(1,v)),mix(1500,930,v);x+=0
        paume(cv,540,930,2.35*mix(1,.72,b),-6,'#5a6078',.75)
        X=lambda k:k;s=2.35*mix(1,.72,b);pi_(cv,tube([(1000,2100),(760,1560),(x+10,y+90*s/2.35)],150*s/2.35,84*s/2.35),'#2f5a78',(-40,30,'#142c50'),(7,-7,'#fff6d8'),20);paume(cv,x,y,s*.98,-6,'#e0a47e',1)
        with en(cv,x,y,s*.98,-6):trait(cv,[(-20,-12),(0,-20),(20,-14)],'#a8604c',2.4,.6);[trait(cv,[(p,-46-i*14),(p+8,-45-i*14)],'#a8604c',2.2,.5) for p in(-13,8) for i in range(3)];cv.drawPath(cer(-2,14,16,12),pt('#ffd9b0',.35,5))
    for i in range(36):u=(t*.13+h(i,121))%1;cv.drawPath(cer(1080*h(i,122)+20*sin(t+i),1800-1500*u,3+5*h(i,123)),pt('#fffdf0',.8*sin(pi*u),1))
    with lumiere(cv,'#d2b698'):cv.drawRect(GR,rad(540,900,1250,'#ffffff',.28))
def fin(cv,t,q,d):
    a=dx(t/d);R=mix(330,290,a)
    with vue(cv,540,960-0*a,1.10-.07*a):
        ciel(cv,t,('#070d2c','#142a60','#33558f','#86a0cc'),1250,120);mx,my=540,620;lune(cv,mx,my,R,0,petite=dx(seg(q,1.9,2.6)));eclat(cv,mx,my,R,.9);mer_(cv,t,1230,'#3a66a4','#10265a',refl=540)
        pi_(cv,bl([(-200,1700),(120,1560),(420,1510),(700,1512),(960,1580),(1300,1700),(1300,2500),(-200,2500)]),'#2a3468',(0,120,'#0c1234'),(0,-7,'#fff0c0'),40)
        with en(cv,410,1400+3*sin(q*1.3),.92,3):papi_corps(cv,bas=190,mg=None,md=None,L=LM);pi_(cv,bo(-44,-60,88,76,20),'#e0a888',(-20,0,'#a06a68'));[pi_(cv,cer(e*98,-104,20,28),'#e8b48c',(-6,6,'#a06a68'),(4,-3,'#fff0c0')) for e in(-1,1)];pi_(cv,bl([(-96,-110),(-92,-190),(0,-240),(92,-190),(96,-110),(70,-52),(34,-36),(0,-46),(-34,-36),(-70,-52)]),'#e6dfd6',(-30,18,'#978db0'),(6,-3,'#fff0c0'));[trait(cv,[(e*22,-160),(e*26,-100),(e*20,-52)],'#a99fb8',4,.6) for e in(-2.6,-1.3,0,1.3,2.6)];casquette(cv,LM,1)
        with en(cv,650,1425+3*sin(q*1.6),.80,-7):lina_corps(cv,bas=180,jambes=0,dos=1,mg=None,md=(84,120),L=LM);lina_dos(cv,LM)
        pi_(cv,tube([(490,1452),(600,1490),(700,1480)],32,25),'#2f5a78',(0,12,'#142c50'),(2,-5,'#fff0c0'));main(cv,712,1478,21,'#e8b48c','#b87a68',10)
        lunaire(cv,mx,my,R,'#3c5296',.95)
        g=seg(q,3.6,4.5)
        if g>0:
            X,Y=mx+.12*R,my+.48*R;s=sin(pi*min(1,g*1.0))
            cv.drawPath(cer(X,Y,30+34*g),pt('#fffbe0',.9*(1-g*.4),0,4));halo(cv,X,Y,110,'#ffd860',.5*s)
            for i in range(4):e=i*pi/2;trait(cv,[(X+cos(e)*(46+20*g),Y+sin(e)*(46+20*g)),(X+cos(e)*(64+34*g),Y+sin(e)*(64+34*g))],'#fffbe0',5,1-g*.5)
    for i in range(10):u=(t*.06+h(i,131))%1;cv.drawPath(cer(1080*h(i,132),1500-700*u,3),pt('#fff3c0',.6*sin(pi*u)))
SC=dict(porte=porte_,marches=marches,mer=mer,papi=papi,gateau=gateau,dit=dit,regarde=regarde,tombe=tombe,roule=roule,vague=vaguep,pousse=pousse,mains=mainsp,montee=montee,leve=leve,decouvre=decouvre,taches=taches,fin=fin)
T0=[];_t=0
for n,d,_ in PL:T0.append(_t);_t+=d
N.PL,N.SC,N.SON,N.T0,N.T=PL,SC,SON,T0,round(_t,3)
N.SUR=dict(porte=1640,marches=1640,mer=1640,tombe=1650,mains=1660,taches=1640,fin=1700,montee=1660,vague=1640,regarde=1700)
N.COUL=dict(dit=CO);N.FL=dict(vague=.9,leve=0,pousse=.0)
N.MOT={'tombé.':CO,'mer':GL,'se':GL,'s’est':GL,'levée.':GL,'lève.':GL,'moi':'#ffd9cc','plus':'#ffd9cc','que':'#ffd9cc','!':'#ffd9cc','»':'#ffd9cc'}
if __name__=='__main__':N.main_()
