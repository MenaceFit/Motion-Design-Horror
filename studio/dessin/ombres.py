"""« L'ombre de maman », conte dessine. python ombres.py sortie.mp4 [a,b] | planche.jpg t,t,t | image.png t | temps.json"""
import nuit as N
from nuit import *
VO='#8fb4ff'
PL=[('meurt',3.8,[(.1,'Dans ma ville,'),(1.05,'quand quelqu’un meurt,'),(2.45,'son ombre *reste.*')]),
('va',3.1,[(.1,'Elle va vivre chez celui'),(1.45,'qu’il aimait *le plus.*')]),
('danse',2.9,[(.1,'Celle de madame Pons'),(1.3,'danse avec son *mari.*')]),
('chien',2.7,[(.1,'Celle du vieux Roux'),(1.25,'a choisi son *chien.*')]),
('attend',3.6,[(.1,'Maman est morte au printemps.'),(2.05,'J’ai laissé la *porte ouverte.*')]),
('jamais',2.9,[(.1,'Son ombre'),(1.1,'n’est *jamais* venue.')]),
('photo',3.7,[(.1,'Alors j’ai compris.'),(1.6,'Elle aimait quelqu’un'),(2.65,'plus *que moi.*')]),
('monstre',3.1,[(.15,'Et la nuit,'),(1.15,'il y avait le *monstre.*')]),
('penche',2.6,[(.1,'Grand. Noir.'),(1.15,'Penché *sur mon lit.*')]),
('allume',2.4,[(.1,'Alors j’allumais.'),(1.3,'Et il partait.')]),
('cent',2.4,[(.0,'*Cent* nuits.'),(1.2,'*Cent* fois.')]),
('matin',3.5,[(.1,'Un matin, j’ai dit à papa :'),(1.6,'« Merci pour la couverture. »')]),
('papa',2.7,[(.55,'« Quelle *couverture* ? »')]),
('borde',3.9,[(1.5,'Chaque nuit,'),(2.6,'quelqu’un *me bordait.*')]),
('hesite',3.0,[(.1,'Ce soir-là,'),(1.2,'je n’ai pas *allumé.*')]),
('chignon',4.0,[(1.2,'Le monstre avait'),(2.4,'*son chignon.*')]),
('chasse',5.2,[(.2,'Cent nuits'),(1.1,'qu’elle venait *me border.*'),(2.9,'Cent nuits'),(3.8,'que *je la chassais.*')]),
('serre',3.9,[(.8,'Depuis, je dors'),(2.0,'dans *le noir.*')]),
('bras',4.2,[(1.0,'Dans *ses bras.*')])]
SON=dict(meurt=[(0,'chaise',1),(1.95,'souffle',1)],va=[(0,'vent',.6),(.1,'glisse',.8),(2.35,'porte',.5)],danse=[],chien=[(.5,'queue',1),(1.5,'ouaf',.8)],attend=[(0,'vent',.7),(.3,'grillons',1),(2.05,'porte_grince',.5)],jamais=[(0,'pluie',1)],photo=[(1.0,'laine',.5),(2.62,'tampon',.8)],monstre=[(0,'nuit',.8),(.5,'craque',.8),(1.15,'grave',1)],penche=[(0,'coeur',1),(.6,'craque',.8)],allume=[(0,'coeur',.8),(.95,'interrupteur',1)],cent=[(i*.3,'interrupteur',.38) for i in range(8)],matin=[(0,'oiseaux',1),(.6,'tasse',.6)],papa=[(0,'tasse',.8),(1.75,'sourd',1)],borde=[(.7,'laine',.9),(0,'souffle_nuit',1)],hesite=[(1.15,'tictac',1)],chignon=[(0,'nuit',.4)],chasse=[(.1,'goutte',.3)],serre=[(.3,'laine',.8)],bras=[(.2,'souffle_nuit',1)])
# ================= personnages
CH,CHO='#d9953f','#8a4a2c';PYN,PYNO='#f2d487','#b98a58'
def meches_noe(cv,L,front=1):
    c=L['c'];li=(c*L['la'],-3,L['li'])
    if front:P=[(-108,-96,1),(-118,-160),(-96,-214),(-112,-240,1),(-66,-236),(-50,-266,1),(-18,-246),(16,-276,1),(34,-246),(82,-256,1),(84,-222),(120,-206,1),(108,-160),(106,-96,1),(84,-128),(70,-150),(50,-118,1),(26,-152),(-2,-122,1),(-26,-154),(-52,-116,1),(-74,-146)]
    else:P=[(-106,-70),(-118,-150),(-96,-214),(-112,-240,1),(-66,-236),(-50,-266,1),(-18,-246),(16,-276,1),(34,-246),(82,-256,1),(84,-222),(120,-206,1),(112,-140),(104,-60),(70,-18,1),(50,-34),(28,-8,1),(0,-30),(-24,-6,1),(-52,-34),(-76,-16,1)]
    pi_(cv,bl(P),CH,(-c*34,22,CHO),li,9)
    for a in((-70,-200,-84,-140),(-30,-226,-30,-160),(18,-232,24,-166),(62,-210,74,-150)):trait(cv,[(a[0],a[1]),((a[0]+a[2])/2+4,(a[1]+a[3])/2),(a[2],a[3])],CHO,4,.6)
def noe_tete(cv,tour=0,lk=(0,0),cl=0,o=0,sm=0,sour=0,larme=0,L=LN,joue=.55,tri=0):
    """tri : sourcils tristes 0..1"""
    c=L['c'];O=lambda k:(-c*k,k*.55);li=(c*L['la'],-3,L['li']);d=tour*22
    for s in(-1,1):pi_(cv,cer(s*92,-74,20,26),PEAU,(-c*8,6,PEAUO),li);cv.drawPath(cer(s*93,-72,9,13),pt(PEAUO,.7))
    f=bl([(-90,-120),(-90,-56),(-54,-8),(0,6),(54,-8),(90,-56),(90,-120),(60,-190),(-60,-190)]);pi_(cv,f,PEAU,(*O(26),PEAUO),li,8);cv.save();cv.clipPath(f,skia.ClipOp.kIntersect,True);cv.drawPath(cer(0,-176,110,46),pt(PEAUO,.6,8))
    for s in(-1,1):cv.drawPath(cer(s*56+d,-42,23,16),pt('#e8604c',joue,8))
    cv.restore()
    for s in(-1,1):oeil(cv,s*39+d,-80,27*(1-.16*max(0,s*tour)),33,lk,cl)
    for s in(-1,1):trait(cv,[(s*64+d,-122+12*tri-4*sour),(s*42+d,-132+4*sour-2*tri),(s*20+d,-126+16*sour-12*tri)],CHO,8)
    cv.drawPath(cer(d*1.4,-48,11,8),pt('#dd8f74'));cv.drawPath(cer(d*1.4-3,-51,3.5),pt('#ffe0c4',.9));bouche(cv,d*1.15,-20,20+8*o,o,sm);meches_noe(cv,L)
    if larme:
        for s in(-1,1):
            x=s*44+d;cv.drawPath(tube([(x,-50),(x+s*5,-26),(x+s*3,-4)],4,3),pt('#c9f4fb',.7));goutte(cv,x+s*4,-46+(larme%1)*52,1.0)
def noe_corps(cv,bas=230,L=LN,mg=(-70,130),md=(70,130),cg=None,cd=None,jambes=1,dos=0):
    c=L['c'];li=(c*L['la'],-2,L['li'])
    if jambes:
        for s in(-1,1):pi_(cv,tube([(s*34,bas-30),(s*36,bas+74)],30,24),PYN,(-c*12,0,PYNO),li);pi_(cv,bl([(s*36-24,bas+72),(s*36+22,bas+72),(s*58+18,bas+102),(s*36-26,bas+104)]),PEAU,(-c*8,8,PEAUO),li)
    b=bl([(-46,2),(46,2),(68,60),(76,bas-10),(66,bas+10),(-66,bas+10),(-76,bas-10),(-68,60)]);pi_(cv,b,PYN,(-c*24,14,PYNO),li,9);cv.save();cv.clipPath(b,skia.ClipOp.kIntersect,True)
    for i in range(-3,4):trait(cv,[(i*26,-10),(i*28,bas+30)],'#4f8fa8',6,.75)
    cv.restore()
    if not dos:
        for s in(-1,1):cv.drawPath(bl([(0,8),(s*44,2),(s*34,38),(s*8,32)]),pt('#fff0cc'))
        for i in range(3):cv.drawPath(cer(0,58+i*48,6),pt('#d85a45'))
    for s,m,co in((-1,mg,cg),(1,md,cd)):
        if m is None:continue
        co=co or ((s*62+m[0])/2+s*24,(34+m[1])/2+14);pi_(cv,tube([(s*48,30),co,m],25,20,rm=25),PYN,(-c*12,10,PYNO),li,6);main(cv,m[0],m[1],19,a=math.degrees(math.atan2(m[1]-co[1],m[0]-co[0])))
def homme_tete(cv,ch='#4a3436',cho='#22182a',barbe=1,vieux=0,tour=0,lk=(0,0),cl=0,o=0,sm=0,tri=0,L=LN,larme=0):
    c=L['c'];li=(c*L['la'],-3,L['li']);O=lambda k:(-c*k,k*.5);d=tour*20;P='#e8b48c' if not vieux else '#efc0a0'
    for s in(-1,1):pi_(cv,cer(s*88,-92,18,26),P,(-c*8,6,PEAUO),li)
    f=bl([(-84,-140),(-88,-70),(-66,-6),(0,24),(66,-6),(88,-70),(84,-140),(56,-206),(-56,-206)]);pi_(cv,f,P,(*O(26),'#b87a68'),li,8);cv.save();cv.clipPath(f,skia.ClipOp.kIntersect,True)
    if barbe:
        cv.drawPath(bl([(-100,-90),(-74,-54),(-40,-52),(0,-62),(40,-52),(74,-54),(100,-90),(90,60),(-90,60)]),pt(ch));cv.drawPath(bl([(-40,10),(40,10),(90,70),(-90,70)]),pt(cho,.7,12))
    for s in(-1,1):cv.drawPath(cer(s*56+d,-62,18,11),pt('#e0594f',.35,7));trait(cv,[(s*54+d,-74),(s*38+d,-68),(s*24+d,-74)],'#a8705c',4,.7)
    cv.restore()
    for s in(-1,1):oeil(cv,s*37+d,-102,22,26,lk,cl,haut=.0);trait(cv,[(s*62+d,-140+12*tri),(s*40+d,-150),(s*18+d,-144-12*tri)],ch if not vieux else '#f4ead9',11)
    cv.drawPath(bl([(d*1.4-15,-58),(d*1.4-6,-92),(d*1.4+6,-92),(d*1.4+15,-58),(d*1.4,-48)]),pt('#d8957a'))
    if vieux:pi_(cv,bl([(d-54,-28),(d-30,-50),(d,-42),(d+30,-50),(d+54,-28),(d+22,-22),(d,-32),(d-22,-22)]),'#f4ead9',(0,8,'#b7a3b0'))
    bouche(cv,d*1.1,-12 if vieux else -22,19,o,sm)
    if vieux:H_=[(-90,-120,1),(-104,-176),(-70,-196),(-86,-150)],[(90,-120,1),(104,-176),(70,-196),(86,-150)]
    else:H_=([(-92,-116,1),(-104,-180),(-70,-244),(-8,-262),(64,-250),(104,-186),(92,-116,1),(74,-168),(36,-190),(-20,-176),(-64,-184),(-78,-158)],)
    for h_ in H_:pi_(cv,bl(h_),ch,(*O(20),cho),li)
    if larme:
        for s in(-1,1):goutte(cv,s*44+d,-66+(larme%1)*50,1.)
def homme_corps(cv,bas=330,c1='#2f5a78',c2='#17304a',mg=(-110,170),md=(110,170),cg=None,cd=None,L=LN,noeud=0,jambes=0):
    c=L['c'];li=(c*L['la'],-3,L['li'])
    if jambes:
        for s in(-1,1):pi_(cv,tube([(s*44,bas-10),(s*46,bas+190)],38,28),'#4a4458',(-c*14,0,'#28243a'),li);pi_(cv,bl([(s*46-34,bas+186),(s*46+30,bas+186),(s*70+24,bas+224),(s*46-36,bas+226)]),'#5a3428',(0,10,'#2a1820'),li)
    b=bl([(-56,0),(56,0),(120,44),(124,bas-20),(104,bas+20),(-104,bas+20),(-124,bas-20),(-120,44)]);pi_(cv,b,c1,(-c*34,16,c2),li,10);cv.save();cv.clipPath(b,skia.ClipOp.kIntersect,True)
    for i in range(int(bas/26)+1):trait(cv,[(-140,30+i*26),(140,30+i*26)],c2,4,.35)
    cv.restore();pi_(cv,bl([(-60,-6),(60,-6),(66,22),(0,40),(-66,22)]),mel(c1,'#ffffff',.12),(0,14,c2),li)
    if noeud:cv.drawPath(bl([(0,30,1),(-34,12),(-34,48)]),pt('#d85a45'));cv.drawPath(bl([(0,30,1),(34,12),(34,48)]),pt('#b8403a'));cv.drawPath(cer(0,30,9),pt('#8f2a2b'))
    for s,m,co in((-1,mg,cg),(1,md,cd)):
        if m is None:continue
        q=co or ((s*130+m[0])/2+s*26,(60+m[1])/2+26);pi_(cv,tube([(s*94,52),q,m],36,24,rm=33),c1,(-c*16,12,c2),li);main(cv,m[0],m[1],24,'#e8b48c','#b87a68',math.degrees(math.atan2(m[1]-q[1],m[0]-q[0])))
MCH,MCHO='#5a2c30','#2c1420'
def maman(cv,L=LN,lk=(0,0),cl=0,sm=.9,bras=0):
    c=L['c'];li=(c*L['la'],-3,L['li']);O=lambda k:(-c*k,k*.5)
    b=bl([(-46,0),(46,0),(100,50),(112,320),(-112,320),(-100,50)]);pi_(cv,b,'#3f8f80',(-c*30,16,'#1f4f58'),li,10);cv.drawPath(bl([(-38,-4),(38,-4),(0,58,1)]),pt(PEAU))
    pi_(cv,bl([(-104,-60),(-112,-150),(-60,-216),(0,-226),(60,-216),(112,-150),(104,-60),(70,-10),(-70,-10)]),MCH,(*O(26),MCHO),li)
    for s in(-1,1):trait(cv,[(s*8,-236),(s*76,-318)],'#e8b04a',9);cv.drawPath(cer(s*76,-318,12),pt('#d85a45'))
    pi_(cv,cer(0,-248,56,48),MCH,(*O(20),MCHO),li);[trait(cv,[(-32+i*8,-262+i*18),(0,-280+i*22),(32-i*8,-262+i*18)],MCHO,4,.8) for i in range(3)]
    f=bl([(-80,-120),(-82,-60),(-50,-12),(0,8),(50,-12),(82,-60),(80,-120),(46,-172),(-46,-172)]);pi_(cv,f,PEAU,(*O(24),PEAUO),None,8)
    for s in(-1,1):cv.drawPath(cer(s*52,-46,20,14),pt('#e8604c',.5,7));oeil(cv,s*36,-84,23,28,lk,cl);trait(cv,[(s*60,-126),(s*38,-134),(s*18,-128)],MCHO,7);cv.drawPath(cer(s*86,-34,9),pt('#e8b04a'))
    trait(cv,[(-5,-52),(1,-47),(7,-52)],'#b8695a',5);bouche(cv,0,-24,21,0,sm)
    pi_(cv,bl([(-94,-96,1),(-100,-150),(-56,-208),(0,-218),(56,-208),(100,-150),(94,-96,1),(64,-146),(10,-172,1),(-50,-150)]),MCH,(*O(20),MCHO),li)
NO='#0a0d1f'
def ombre(cv,x,y,m,g,d,t,s=1,pen=120,a=.93,flou=4,Hn=700,tete=0):
    """ombre de maman, profil tourne vers la droite. m 1 monstre etire .. 0 elle-meme. g,d mains (repere ecran). (x,y) bas de la robe"""
    with couche(cv,a,flou=flou):
        H_=mix(Hn,Hn*1.36,m)*s;w=7*sin(t*1.7)*m;P=[(x,y),(x-24*s-30*m,y-H_*.42),(x+pen*.25-20*m,y-H_*.76),(x+pen+w,y-H_)];C=pt(NO)
        cv.drawPath(tube([(x-10*s,y+30),(x-20*s,y-H_*.25),(x-22*s-26*m,y-H_*.50)],mix(175,120,m)*s,mix(56,40,m)*s),C);cv.drawPath(tube([P[1],(x+pen*.05-24*m,y-H_*.62),(x+pen*.45-16*m,y-H_*.80)],mix(56,40,m)*s,mix(64,56,m)*s,rm=mix(76,56,m)*s),C)
        hx,hy=x+pen+w,y-H_;cv.drawPath(tube([(x+pen*.45-16*m,y-H_*.82),(hx-4*s,hy+30*s)],mix(38,26,m)*s,mix(26,17,m)*s),C)
        for k,q in enumerate((g,d)):
            if q is None:continue
            sx,sy=x+pen*.42-16*m,y-H_*.78;ex_,ey=(sx+q[0])/2+(-50 if k==0 else 20)*(1+m),(sy+q[1])/2+(30-90*m);cv.drawPath(tube([(sx,sy),(ex_,ey),q],mix(34,24,m)*s,mix(18,11,m)*s,rm=mix(28,16,m)*s),C)
            an=math.atan2(q[1]-ey,q[0]-ex_);cv.drawPath(cer(q[0],q[1],mix(24,18,m)*s),C)
            for i in range(5):b=an+(i-2)*mix(.24,.34,m)+.06*m*sin(t*3+i);l=mix(48,128,m)*s*(1-.12*abs(i-2));cv.drawPath(tube([q,(q[0]+cos(b)*l*.55,q[1]+sin(b)*l*.55-10*m),(q[0]+cos(b+.12*m)*l,q[1]+sin(b+.12*m)*l)],mix(9,9,m)*s,mix(6,1.6,m)*s),C)
        with en(cv,hx,hy,s*mix(1.12,.92,m),18+14*m+tete,1,1+.16*m):
            cv.drawPath(bl([(-66,-6),(-58,-66),(0,-92),(52,-70),(66,-30),(64,-16),(92,8,1),(70,18),(76,30),(68,40),(72,52),(48,74),(6,72),(-34,60)]),C)
            cv.drawPath(cer(-60,-76,mix(44,36,m)),C)
            for q in((-40,-120-60*m),(-122-50*m,-108-30*m)):cv.drawPath(tube([(-60,-76),(q[0],q[1])],mix(6,13,m),mix(5,1.5,m)),C);cv.drawPath(cer(q[0],q[1],mix(10,0,m) or .1),C)
def noire(cv,f,a=.8,flou=5):
    with couche(cv,a,flou=flou,teinte='#0a0d1f'):f()
# ================= lieux
def chambre(cv,t,on=0,cov=.7,noe=None,om=None,lune=1,avant=None,traits=0,photo=1,debr=0,tb=0):
    """chambre vue du pied du lit. on : veilleuse ; cov : couverture 0..1 ; noe(cv) enfant assis au cou (540,1245) ; om(cv) ombre au mur"""
    papier(cv,'#5a7f98','#456a86',y1=1420);[ (trait(cv,[(120+i*90,300+130*h(i,1)),(120+i*90,300+130*h(i,1))],'#ffe9a8',9,.35)) for i in range(11)]
    lambris(cv,1420,'#6d5a78','#443a5c',170);parquet(cv,1420,'#9a6248','#4f2e36')
    for i,(x,y) in enumerate(((120,760),(220,820),(90,900))):  # dessins d'enfant
        with en(cv,x,y,1,(-5,4,-3)[i]):
            cv.drawRect(skia.Rect.MakeXYWH(-46,-60,92,116),pt('#f4ead2'));c=('#d85a45','#4f8fa8','#e8b04a')[i];cv.drawPath(cer(-14,-14,13),pt(c));trait(cv,[(-14,0),(-14,34)],c,6);cv.drawPath(cer(20,2,9),pt('#d9953f'));trait(cv,[(20,10),(20,34)],'#d9953f',6);cv.drawPath(cer(0,-62,5),pt('#d85a45'))
    for i in range(traits):
        k=i%5;x=770+(i//5%5)*52+k*9;y=700+(i//25)*78;trait(cv,[(x,y),(x+2,y+50)] if k<4 else [(x-40,y+42),(x+2,y+8)],'#f7efe0',5,.85)
    if lune and not on:
        cv.drawPath(poly([(140,250),(500,190),(640,1060),(250,1130)]),pt('#a9c8ff',.13))
    if om:om(cv)
    pi_(cv,bl([(250,1500,1),(250,1090),(300,1010),(420,980),(540,940),(660,980),(780,1010),(830,1090),(830,1500,1)]),'#a8683f',(-40,16,'#5e3336'),(-6,-5,'#ffd08a'),14);cv.drawPath(cer(540,1010,26),pt('#5e3336'));cv.drawPath(bl([(552,990),(540,1010),(552,1030),(526,1010)]),pt('#e8b04a'))
    # table et veilleuse
    pi_(cv,bo(880,1300,210,300,8),'#8a5a44',(-24,20,'#4e2c34'),(-5,-5,'#ffd08a'));pi_(cv,bo(868,1284,230,26,6),'#a8683f',(0,10,'#5e3336'),(-3,-4,'#ffd08a'));cv.drawPath(cer(985,1400,11),pt('#e8b04a'))
    pi_(cv,tube([(1000,1284),(1000,1215)],13,10),'#e8e0d0',(-6,0,'#9a8a90'));pi_(cv,bl([(925,1222,1),(938,1160),(1000,1128),(1062,1160),(1075,1222,1),(1000,1236)]),mel('#8a6a70','#fff0b8',on),(-26,6,mel('#4a3a50','#ffb050',on)),(-5,-4,mel('#a8c0e0','#ffffff',on)),9)
    if not debr:trait(cv,[(1000,1284),(1030,1330),(1078,1352)],'#2a2038',5)
    if photo:
        with en(cv,912,1240,.62,-8,1,1 if photo==1 else 1):
            if photo==1:cadre(cv,-50,-66,100,132,lambda:(cv.drawRect(GR,pt('#e8c890')),cv.translate(0,42),cv.scale(.28,.28),maman(cv)))
            else:pi_(cv,poly([(-56,48),(56,40),(64,66),(-50,70)]),'#8a5a34',(0,8,'#4a2a28'))
    # oreiller, enfant, couverture
    pi_(cv,bl([(330,1240),(350,1130),(540,1104),(730,1130),(750,1240),(720,1360),(360,1360)]),'#eef0f2',(-30,30,'#9aa6c4'),(-5,-5,'#ffffff'),16)
    if noe:noe(cv)
    y=mix(1530,1290,cov);p=bl([(262,y+30),(330,y+4),(540,y-10),(750,y+4),(818,y+30),(880,1650),(930,2060),(150,2060),(200,1650)]);pi_(cv,p,'#c04a3c',(-60,40,'#6a2236'),(-6,-6,'#ffb890'),22);cv.save();cv.clipPath(p,skia.ClipOp.kIntersect,True)
    for i in range(7):
        for j in range(8):
            x=220+j*92+(i%2)*46;yy_=y+110+i*96
            with en(cv,x,yy_,.8+.05*i,h(i,j)*40):cv.drawPath(bl([(cos(k*pi/5-pi/2)*(20 if k%2==0 else 9),sin(k*pi/5-pi/2)*(20 if k%2==0 else 9),1) for k in range(10)]),pt('#f2c55a',.85))
    for a,b in((380,330),(540,560),(700,770)):trait(cv,[(a,y+20),((a+b)/2+14,1600),(b,2000)],'#6a2236',16,.35,9)
    cv.drawPath(bl([(200,y+70),(330,y+48),(540,y+34),(750,y+48),(880,y+70),(840,y-40),(240,y-40)]),pt('#f4ead2'));trait(cv,[(210,y+68),(330,y+47),(540,y+33),(750,y+47),(870,y+68)],'#b7a3b0',6,.8)
    cv.restore()
    if avant:avant(cv)
def nuitL(cv,on,amb='#26345e',extra=None):
    with lumiere(cv,mel(amb,'#8a6a6a',on)):
        cv.drawPath(poly([(140,250),(500,190),(700,1500),(330,1560)]),pt('#8fb4ff',.55*(1-on),38));cv.drawRect(GR,rad(420,800,900,'#6d92dc',.60*(1-on)));cv.drawRect(GR,rad(540,1230,460,'#a8c4ff',.50*(1-on)))
        if on:cv.drawRect(GR,rad(1000,1180,1500,'#ffc878',1.*on));cv.drawRect(GR,rad(1000,1180,600,'#ffe0a0',.6*on))
        if extra:extra()
    if on:halo(cv,1000,1180,520,'#ffb050',.55*on)
LL=dict(c=-1,li='#b8d4ff',la=6);LA=dict(c=1,li='#ffe0a0',la=6)
def au_lit(t,L=LL,mains=1,r=0,yy_=0,**k):
    def f(cv):
        with en(cv,540,1262+3*sin(t*1.6)+yy_,1.12,r):
            noe_corps(cv,jambes=0,L=L,mg=None if not mains else (-60,96),md=None if not mains else (60,96));noe_tete(cv,L=L,**k)
    return f
def poings(t,y,L=LL):
    """deux petites mains agrippees au drap"""
    def f(cv):
        for s in(-1,1):pi_(cv,tube([(540+s*130,y+26),(540+s*96,y-4)],26,22),PYN,(8,8,PYNO),(-3,-3,L['li']));main(cv,540+s*92,y-6+1.5*sin(t*40),21,a=-80)
    return f
# ================= plans
def fauteuil(cv,x,y,c='#5f7f6a',o='#2f4a4c'):
    L=(-6,-5,'#ffd8a0');pi_(cv,bl([(x-170,y-330),(x-146,y-420),(x-60,y-462),(x+60,y-462),(x+146,y-420),(x+170,y-330),(x+160,y),(x-160,y)]),c,(50,20,o),L,16)
def assise(cv,t,bras=0):
    mamie_corps(cv,bas=250,mg=(-60,200),md=(60,200));mamie_tete(cv,.1,(.1,.2),cl=1 if t>1.2 else (1 if .5<t<.62 else 0),sm=.6)
def meurt(cv,t,q,d):
    dis=dx(seg(q,1.75,2.35));lv=dx(seg(q,2.65,3.7))
    with vue(cv,540,1000-14*t,1.08+.03*t):
        papier(cv,'#d9b27a','#c89a62',y1=1450);lambris(cv,1450,'#9a6a4c','#5e3a38',210);parquet(cv,1450,'#a8683f','#5a302e')
        # l'ombre au mur, plus grande
        def om():
            with en(cv,690,960,1.5):fauteuil(cv,0,300)
            with en(cv,690-60*lv,944-250*lv,1.5*1.16,4*sin(q*1.2)*(1-lv)-5*lv):assise(cv,0)
        noire(cv,om,.80,7)
        cv.drawPath(cer(430,1640,330,46),pt('#140a1c',.5,18));fauteuil(cv,430,1560)
        if dis<1:
            with couche(cv,1-dis):
                with en(cv,430,1240+3*sin(q*2),1.18):assise(cv,q)
        for s in(-1,1):pi_(cv,bl([(430+s*180-52,1330),(430+s*180-20,1290),(430+s*180+20,1290),(430+s*180+52,1330),(430+s*180+46,1660),(430+s*180-46,1660)]),'#6d8f78',(26,20,'#2f4a4c'),(-6,-5,'#ffd8a0'))
        pi_(cv,bo(280,1490,300,130,24),'#6d8f78',(0,40,'#2f4a4c'),(-4,-5,'#ffd8a0'))
        for i in range(46):
            v=seg(q,1.75+.5*h(i,5),2.6+1.0*h(i,5))
            if 0<v<1:cv.drawPath(cer(430+(h(i,1)-.5)*260+50*sin(v*4+i),1430-h(i,2)*420-300*v,(3+6*h(i,3))*(1-v*.6)),pt('#fff0b8',sin(pi*v)))
        with lumiere(cv,'#5a4468'):cv.drawRect(GR,rad(60,1300,1450,'#ffc478',1.));cv.drawRect(GR,rad(200,1400,700,'#ffe0a0',.5))
        halo(cv,-20,1360,620,'#ffb050',.5)
def facade_rue(cv,i,x,ouv=0):
    c,o=(('#b8705a','#6a3440'),('#d0a868','#7a5448'),('#7a94a0','#3f5468'))[i%3];pi_(cv,bo(x,200,620,1240),c,(-60,0,o),None,20)
    for k in range(60):cv.drawPath(bo(x+20+h(k,i)*560,240+h(k,i,2)*1150,44,14,3),pt(o,.28))
    for a in(80,360):cv.drawRect(skia.Rect.MakeXYWH(x+a,380,180,240),pt('#152038'));pi_(cv,bo(x+a-16,616,212,20,3),'#e8dcc8');[cv.drawRect(skia.Rect.MakeXYWH(*r),pt('#e8dcc8')) for r in((x+a+84,380,10,240),(x+a,494,180,10))];[pi_(cv,bo(x+a+s,376,62,250,4),'#3f7a72',(-16,0,'#22444c')) for s in(-66,184)]
    if ouv<.02:porte(cv,x+310,1440,270,560,str(5+i*3),'#3f7a72','#1f4048')
    else:
        cv.drawRect(skia.Rect.MakeXYWH(x+160,860,300,580),pt('#6d5140'));cv.drawRect(skia.Rect.MakeXYWH(x+175,880,270,560),deg(0,880,0,1440,['#ffe9a8','#ff9f4a']));pi_(cv,poly([(x+175,880),(x+175+60,910),(x+175+60,1470),(x+175,1440)]),'#3f7a72',None,(4,0,'#ffe0a0'))
        with en(cv,x+318,1200,.62):homme_corps(cv,mg=(-120,90),md=(120,90),jambes=1,c1='#b8504a',c2='#6a2436',bas=230);homme_tete(cv,'#f4ead9','#b7a3b0',0,1,cl=1,sm=1)
def va(cv,t,q,d):
    u=dx(seg(t,0,2.3));cx=mix(-420,750,u)
    with vue(cv,540,1010,1.06+.05*seg(t,2.1,3.1)):
        with en(cv,-cx-60,0):
            cv.drawRect(GR,pt('#223a5e'));[facade_rue(cv,i,-240+i*640,1 if i==2 else 0) for i in range(-1,4)]
            cv.drawRect(skia.Rect.MakeLTRB(-2000,1440,4000,1500),pt('#8a90a0'));cv.drawRect(skia.Rect.MakeLTRB(-2000,1500,4000,2600),pt('#4a5268'));[cv.drawPath(bo(-600+i*150+(j%2)*70,1520+j*62,134,50,14),pt('#5d6680' if (i+j)%3 else '#525b74')) for i in range(24) for j in range(8)]
            sx=mix(120,1150,dx(seg(q,0,2.2)));fi=dx(seg(q,2.25,2.85))
            if fi<1:
                with en(cv,sx+170*fi,1130+260*fi,1.5*(1-.8*fi),8,-1,1-.3*fi+.03*sin(q*9)):noire(cv,lambda:(mamie_corps(cv,bas=230,mg=(-150,120),md=(60,170)),mamie_tete(cv)),.86,6)
        with lumiere(cv,'#3e4f86'):
            cv.drawRect(GR,rad(540,700,900,'#8fa8e8',.5))
            cv.drawRect(GR,rad(-60-cx+1040+310,1180,800,'#ffb060',.95))
        halo(cv,-cx-60+1350,1160,480,'#ffa040',.35)
def salon(cv):
    papier(cv,'#c87f5a','#b06a48',y1=1420);lambris(cv,1420,'#8a4f48','#532c38',200);parquet(cv,1420,'#a8683f','#5a302e');cadre(cv,60,430,180,220,lambda:cv.drawRect(GR,deg(60,430,60,640,['#8fc0d0','#5f9a6a'])))
def danse(cv,t,q,d):
    a=q*2.2;r=7*sin(a);X=440+46*sin(a*.5);b=abs(sin(a))*14
    def pons(cl=1):homme_corps(cv,bas=250,c1='#5a7a9a',c2='#2f4a6a',mg=(70,120),md=(178,20),cg=(-150,150),noeud=1,jambes=1);homme_tete(cv,'#f4ead9','#b7a3b0',0,1,tour=.5,cl=cl,sm=1)
    with vue(cv,540,1040,1.06+.03*t):
        salon(cv)
        with en(cv,X+110,930-b*1.2,1.18,r):noire(cv,lambda:(pons(),cv.translate(236,-6),cv.scale(-1,1),mamie_corps(cv,bas=360,mg=(-64,40),md=(120,120)),mamie_tete(cv)),.80,7)
        cv.drawPath(cer(X-120,1680,180,28),pt('#140a1c',.45,14))
        with en(cv,X-130,1200-b,1.02,r):pons()
        for i in range(5):u=((t*.35+i*.2)%1);x=780+80*sin(i*2+t);trait(cv,[(x,640-260*u),(x,590-260*u),(x+24,600-260*u)],'#ffe9a8',6,.7*sin(pi*u));cv.drawPath(cer(x-10,642-260*u,12,9),pt('#ffe9a8',.7*sin(pi*u)))
        with lumiere(cv,'#6a4a68'):cv.drawRect(GR,rad(0,1250,1400,'#ffc478',1.));cv.drawRect(GR,rad(500,900,600,'#ffd8a0',.45))
        halo(cv,-40,1300,600,'#ffb050',.45)
def chienD(cv,q):
    c,o='#c8823f','#7a4430';L=(-6,-4,'#ffe0a8');w=24*sin(q*16)
    pi_(cv,tube([(120,200),(210,150+w*.4),(250+w*.3,60+w)],22,10),c,(0,10,o),L);pi_(cv,bl([(-90,20),(60,0),(140,120),(150,250),(-110,250),(-110,120)]),c,(-34,20,o),L,12);cv.drawPath(cer(-40,130,54,80),pt('#f4e2c4',.9))
    for s in(-80,-10):pi_(cv,tube([(s,130),(s,240)],26,24),c,(-10,0,o),L);cv.drawPath(cer(s,250,34,18),pt('#f4e2c4'))
    pi_(cv,bl([(-130,-60),(-120,-150),(-40,-190),(50,-150),(66,-60),(20,10),(-80,14)]),c,(-24,16,o),L,9)
    for s,x in((-1,-118),(1,56)):pi_(cv,bl([(x-10*s,-150),(x+34*s,-130),(x+44*s,-40),(x+14*s,-10),(x-14*s,-70)]),o,(0,16,'#4a2428'),L)
    cv.drawPath(cer(-36,-30,62,46),pt('#f4e2c4'));cv.drawPath(cer(-36,-58,24,17),pt('#1c1424'));cv.drawPath(cer(-42,-63,6),pt('#ffffff',.8));[oeil(cv,-36+s*46,-98,20,23,(.1,-.6),1 if 1.7<q%2.2<1.8 else 0,pu=.7) for s in(-1,1)]
    cv.drawPath(bl([(-52,-18),(-20,-18),(-22,22),(-36,34),(-50,22)]),pt('#e8706a'));trait(cv,[(-64,-24),(-50,-14),(-36,-24),(-22,-14),(-8,-24)],'#1c1424',6);cv.drawPath(tube([(-96,20),(-36,40),(30,14)],10,10),pt('#d84a45'));cv.drawPath(cer(-36,52,14),pt('#f2c55a'))
def chien(cv,t,q,d):
    with vue(cv,540,1080,1.08+.035*t):
        papier(cv,'#7fa08a','#688a78',y1=1420);lambris(cv,1420,'#8a6a4a','#54382e',200);parquet(cv,1420,'#a8683f','#5a302e')
        with couche(cv,.80,flou=6):   # l'ombre du vieux Roux, assise, chapeau, la main sur le chien
            C=pt(NO);y=-8*sin(q*2);cv.save();cv.clipRect(skia.Rect.MakeLTRB(-600,-600,1700,1424));cv.drawPath(tube([(380,1560),(380,1150),(400,900+y)],170,86,rm=130),C);cv.drawPath(cer(420,760+y,96,110),C);cv.drawPath(bl([(506,740+y),(550,776+y),(506,800+y)]),C);cv.drawPath(cer(420,690+y,168,24),C);cv.drawPath(bl([(320,690+y),(330,580+y),(420,560+y),(510,580+y),(520,690+y)]),C);cv.drawPath(tube([(430,930),(600,960),(706+22*sin(q*5),1040)],40,24,rm=32),C);cv.drawPath(cer(724+22*sin(q*5),1048,30,20),C);cv.restore()
        cv.drawPath(cer(700,1660,210,32),pt('#140a1c',.45,14))
        with en(cv,720,1330,1.28,2*sin(q*5)):chienD(cv,q)
        pi_(cv,bl([(260,1630),(470,1630),(450,1700),(280,1700)]),'#4f8fa8',(-20,10,'#24485e'),(-4,-4,'#ffe0a8'));cv.drawPath(cer(365,1632,104,20),pt('#7a4a34'))
        with lumiere(cv,'#5e5470'):cv.drawRect(GR,rad(40,1200,1400,'#ffcf88',1.));cv.drawRect(GR,rad(700,1200,560,'#ffdca0',.5))
        halo(cv,-20,1200,520,'#ffb050',.4)
def attend(cv,t,q,d):
    with vue(cv,540,1060-10*t,1.12-.02*t):
        cv.drawRect(GR,deg(0,300,0,1500,['#1b2f5c','#5a6a9c','#c8908a']));
        for i in range(30):cv.drawPath(cer(300+h(i,1)*500,420+h(i,2)*420,1.5+2*h(i,3)),pt('#ffffff',.4+.5*abs(sin(t*2+i))))
        for i in range(4):x=250+i*160;ha=200+90*h(i,3);cv.drawPath(poly([(x,1330),(x,1330-ha),(x+75,1250-ha),(x+150,1330-ha),(x+150,1330)]),pt('#2a3560'));cv.drawRect(skia.Rect.MakeXYWH(x+56,1390-ha,36,48),pt('#ffcf7a',.8))
        cv.drawPath(poly([(200,1330),(880,1330),(1000,1560),(80,1560)]),pt('#59648c'));cv.drawPath(poly([(480,1330),(600,1330),(740,1560),(340,1560)]),pt('#8a90b0'))
        trait(cv,[(760,1360),(760,840)],'#1a2140',14);cv.drawPath(cer(760,820,34,40),pt('#ffe9a8'));cv.drawPath(poly([(724,800),(796,800),(760,764)]),pt('#1a2140'))
        # murs interieurs autour de l'ouverture
        cv.save();m=skia.Path();m.addRect(skia.Rect.MakeLTRB(290,430,790,1520));cv.clipPath(m,skia.ClipOp.kDifference,True);papier(cv,'#5a7f98','#456a86',y1=1520);lambris(cv,1520,'#6d5a78','#443a5c',260);cv.restore()
        cv.drawRect(skia.Rect.MakeLTRB(-600,1520,1700,2600),pt('#6a4438'));[trait(cv,[(540+i*80,1520),(540+i*260,2500)],'#3f2630',5,.7) for i in range(-10,11)]
        pi_(cv,bo(256,396,40,1124),'#8a6a5a',(-10,0,'#4a343c'));pi_(cv,bo(784,396,40,1124),'#8a6a5a',(-10,0,'#4a343c'));pi_(cv,bo(256,390,568,44),'#8a6a5a',(0,14,'#4a343c'))
        pi_(cv,poly([(824,396),(1010,330),(1010,1640),(824,1520)]),'#a8452f',(-40,0,'#5f1f2a'),(4,0,'#ffd9a0'));cv.drawPath(cer(980,960,15),pt('#e0a83e'))
        cv.drawPath(poly([(296,1520),(784,1520),(960,1960),(120,1960)]),pt('#ffc890',.22,14))
        L=dict(c=1,li='#ffd0a0',la=6)
        with en(cv,500,1390+3*sin(q*1.5),1.16,2*sin(q*.9)):
            cv.drawPath(bl([(-120,240),(120,240),(210,420),(-60,470),(-200,400)]),pt('#0a0d1f',.45,14));noe_corps(cv,bas=170,mg=(-60,150),md=(60,150),jambes=0,dos=1,L=L)
            for s in(-1,1):pi_(cv,tube([(s*40,150),(s*86,210),(s*40,236)],32,24),PYN,(-12,8,PYNO),(3,-2,'#ffd0a0'))
            noe_corps(cv,bas=170,mg=(-60,150),md=(60,150),jambes=0,dos=1,L=L);[pi_(cv,cer(s*92,-74,20,26),PEAU,None,(2,-2,'#ffd0a0')) for s in(-1,1)];pi_(cv,bl([(-60,-60),(60,-60),(34,12),(-34,12)]),PEAU,(-20,0,PEAUO));meches_noe(cv,L,0)
        with lumiere(cv,'#56609a'):cv.drawRect(GR,rad(540,1100,900,'#ffd0a0',.75));cv.drawRect(GR,rad(760,820,360,'#ffe0a0',.8))
        halo(cv,760,820,260,'#ffb860',.5)
    for i in range(14):u=(t*.10+h(i,1))%1;cv.drawPath(cer(300+480*h(i,2)+30*sin(t+i),900+420*h(i,3)-120*u,3),pt('#ffe9a8',.7*sin(pi*u)))
def pluie(cv,t):
    for i in range(70):u=(t*(1.4+h(i,2))+h(i,1))%1;x=h(i,3)*1200-60;trait(cv,[(x,u*2100-100),(x-8,u*2100-30)],'#bcd4ff',3,.4)
def jamais(cv,t,q,d):
    with vue(cv,540,960,1.05+.05*t):
        cv.drawRect(GR,pt('#6d4a50'));[cv.drawPath(bo(-60+h(i,1)*1200,h(i,2)*1900,90,26,4),pt('#4a3044' if i%2 else '#8a6068',.5)) for i in range(90)]
        cv.drawRect(skia.Rect.MakeXYWH(150,300,780,1160),deg(0,300,0,1460,['#5a4a5a','#d8965a']));L=dict(c=1,li='#ffcf80',la=7)
        cv.save();cv.clipRect(skia.Rect.MakeXYWH(150,300,780,1160))
        with en(cv,540,1130+4*sin(q*1.4),2.35,-3):noe_corps(cv,jambes=0,mg=None,md=None,L=L);noe_tete(cv,-.1,(-.3+.6*dx(seg(q,.8,1.1))-.3*seg(q,1.9,2.1),-.1),cl=1 if 1.55<q<1.66 else 0,sm=-.55,tri=1,L=L)
        cv.restore();cv.drawPath(cer(560,1120,150,80),pt('#e8f0ff',.22+.10*sin(q*1.4),26))
        for i in range(26):x=170+h(i,1)*740;u=(t*(.10+.25*h(i,2))+h(i,3))%1;y=310+u*1140;trait(cv,[(x,y-60*h(i,4)-20),(x+3,y)],'#dcecff',6,.45);cv.drawPath(cer(x+3,y,8,10),pt('#f0f8ff',.7))
        for r in((130,280,820,34),(130,1440,820,60),(130,280,34,1200),(916,280,34,1200),(150,820,780,22)):pi_(cv,bo(*r,4),'#e3d4c0',(-8,10,'#8a7a80'))
        cv.drawPath(poly([(150,300),(330,300),(150,700)]),pt('#ffffff',.10))
        with lumiere(cv,'#5a6aa0'):cv.drawRect(GR,rad(540,960,860,'#ffd8a8',.8))
    pluie(cv,t)
def photo(cv,t,q,d):
    f=dx(seg(q,2.25,2.62));L=LN
    with vue(cv,540,960,1.02+.03*t):
        papier(cv,'#5a7f98','#456a86',y1=1350);cv.drawRect(skia.Rect.MakeLTRB(-600,1350,1700,2600),pt('#a8683f'));[trait(cv,[(-600,1420+i*90),(1700,1400+i*96)],'#6d3a34',5,.5) for i in range(8)];cv.drawRect(skia.Rect.MakeLTRB(-600,1330,1700,1362),pt('#ffd08a',.5))
        cv.drawPath(cer(540,1500,360+60*f,40+50*f),pt('#1a0d18',.55,18))
        with en(cv,540,1500,1,-3*(1-f),1,mix(1,.15,f)):
            if f<.93:cadre(cv,-310,-800,620,800,lambda:(cv.drawRect(GR,rad(0,-460,620,'#ffe6b0',1.)),cv.drawPath(cer(-160,-640,60),pt('#ffffff',.25)),cv.translate(0,-262),cv.scale(1.62,1.62),maman(cv,cl=0)));cv.drawPath(poly([(-296,-786),(-60,-786),(-296,-380)]),pt('#ffffff',.14))
            else:pi_(cv,bo(-310,-800,620,800,10),'#b8804e',(0,260,'#6d4430'),(0,-30,'#ffd9a0'))
        a=dx(seg(q,1.55,2.1));hx=mix(1300,800,a)-90*f;hy=mix(1300,820,a)+560*f
        if q>1.5:pi_(cv,tube([(1300,1560),(1130,hy+240),(hx+50,hy+30)],86,58),PYN,(-20,30,PYNO),(-6,-5,'#ffe0a8'));main(cv,hx,hy,58,a=-150)
        for i in range(24):
            v=seg(q,2.62,3.5)
            if 0<v<1:cv.drawPath(cer(540+(h(i,1)-.5)*760*(1+v*.4),1480-140*v*h(i,2),5+7*h(i,3)),pt('#ffe9c8',.5*(1-v),2))
        with lumiere(cv,mel('#8a7284','#5a6494',f)):cv.drawRect(GR,rad(240,700,1250,'#ffcf90',.95-.5*f))
        halo(cv,120,500,560,'#ffb860',.28*(1-.7*f))
def monstre(cv,t,q,d):
    u=dx(seg(q,.35,1.7));tr=1.5*sin(q*46)
    with vue(cv,540,1020-10*t,1.03+.03*t,1,-1+.5*t):
        chambre(cv,q,0,.92,au_lit(q,mains=0,yy_=26+tr*.4,lk=(-.6,-.7),tri=1,sm=-.4,cl=0),lambda c:ombre(c,mix(-260,150,u),1440,1,(mix(-200,330,u),mix(1000,720,u)),(mix(-200,560,u),mix(900,640,u)),q,s=1.0,pen=mix(20,230,u)),avant=poings(q,1296),photo=2);nuitL(cv,0)
def penche(cv,t,q,d):
    u=dx(seg(q,0,1.5));j=.8*sin(q*50)
    with vue(cv,540,900+40*u,1.24+.05*t,1,3-1.4*t):
        chambre(cv,q,0,.98,au_lit(q,mains=0,yy_=34+j,lk=(0,-.95),tri=1,sm=-.5,o=.1),lambda c:ombre(c,40,1460,1,(250,960+60*u),(820,900+90*u),q,s=1.12,pen=mix(330,440,u),a=.97,Hn=610,tete=26*u),avant=poings(q,1286),photo=2);nuitL(cv,0,'#1e2a52')
        with couche(cv,.93,flou=3):
            for k in range(2):
                for i in range(4):x=(180+i*46) if k==0 else (760+i*46);y=1180+150*u+20*sin(i*2);cv.drawPath(tube([(x+(30 if k==0 else -10),y-260),(x+10*sin(q*3+i),y-120),(x+(26 if k==0 else -26),y)],15,2),pt(NO))
def allume(cv,t,q,d):
    on=1. if q>=1. else 0;v=math.exp(-(q-1)*7) if on else 0
    with vue(cv,mix(700,600,seg(t,1,1.4)),1150,1.30+.03*t-(.12*dx(seg(t,1,1.5)))):
        def om(c):
            if not on:ombre(c,130,1440,1,(420,900),(640,1000),q,pen=300)
        def av(c):
            poings(q,1296)(c) if on else None
            b=dx(seg(q,.35,.95))*(1-dx(seg(q,1.35,1.8)))
            if b>.02:x,y=mix(690,930,b),mix(1330,1236,b);L=LA if on else LL;pi_(c,tube([(650,1360),(mix(680,800,b),1346),(x,y)],30,22),PYN,(0,12,PYNO),(-3,-3,L['li']));main(c,x+8,y-4,22,a=-20)
        chambre(cv,q,on,.85,au_lit(q,L=LA if on else LL,mains=0,yy_=(8 if on else 26)+(5*sin(q*9) if on else 0),lk=(.7,.1) if q<1.25 else (-.5,-.4),tri=1,o=.35 if on else 0,sm=-.3),om,avant=av,photo=2);nuitL(cv,on)
def cent(cv,t,q,d):
    i=int(t/.3+1e-6);on=i%2;n=[3,3,14,14,38,38,99,99][min(7,i)];x=(540,620,470,560,650,430,540,540)[min(7,i)]
    with vue(cv,x,1000+20*(i%3),1.04+.05*(i%4)+.12*(t-i*.3),1,(-2,2,1,-1)[i%4]):
        chambre(cv,q,on,(.95,.8,.9,.7)[i%4],au_lit(q,L=LA if on else LL,mains=0,yy_=22,lk=((-.6,-.7),(.6,-.2))[on],tri=1,o=.4 if on else .1,sm=-.4),None if on else lambda c:ombre(c,(120,60,190,90)[i//2%4],1440,1,(330+40*(i%3),760),(640,700+60*(i%4)),q+i,pen=(230,330,180,300)[i//2%4]),avant=poings(q,1300),traits=n,photo=2);nuitL(cv,on)
def matin(cv,t,q,d):
    with vue(cv,540,1080,1.05+.025*t):
        cuisine(cv,q,lune=0,ciel=('#8fd0e8','#ffe8b8'))
        cv.drawPath(cer(880,740,44),pt('#fff3c0'))
        with en(cv,300,900+3*sin(q*1.5),1.24):homme_corps(cv,bas=330,mg=(-104,170),md=(96+4*sin(q*3),236),L=LA);homme_tete(cv,tour=.55 if q>1.5 else -.1,lk=(.6,.3) if q>1.5 else (-.1,.5),cl=1 if 1.4<q<1.5 else 0,sm=.25,L=LA)
        with en(cv,770,1100+3*sin(q*1.9),1.12,-2):noe_corps(cv,jambes=0,mg=(-64,120),md=(64,120),L=LA);noe_tete(cv,-.6,(-.6,-.2),cl=0,sm=.7,o=.28*abs(sin(q*10))*(1.6<q<3.),L=LA)
        nap(cv,110,970,1240)
        pi_(cv,bl([(690,1270),(860,1270),(836,1350),(714,1350)]),'#4f8fa8',(-20,10,'#24485e'),(4,-4,'#ffe0a8'));cv.drawPath(cer(775,1272,85,17),pt('#fff6e6'));vapeur(cv,775,1262,t,.8,.4);tasse(cv,410,1345,1.25,*TA[2],t=t)
        with lumiere(cv,'#b098a4'):cv.drawRect(GR,rad(830,620,1500,'#ffe0a0',.95))
        halo(cv,820,640,620,'#ffd890',.35)
def papa(cv,t,q,d):
    k=dx(seg(q,1.6,2.0))
    with vue(cv,540,960,1.0+.05*t+.06*k):
        with couche(cv,flou=10):
            with en(cv,0,120):cuisine(cv,q,lune=0,ciel=('#8fd0e8','#ffe8b8'))
        with en(cv,520,1230+3*sin(q*1.4),2.5):homme_corps(cv,bas=360,mg=None,md=None,L=LA);homme_tete(cv,tour=.4,lk=(.45,.25*(1-k)),cl=1 if .3<q<.42 or 1.45<q<1.55 else 0,o=.26*abs(sin(q*10))*(.55<q<1.5),sm=-.1,tri=.35+.5*k,L=LA)
        with lumiere(cv,mel('#b098a4','#5a628c',k)):cv.drawRect(GR,rad(960,700,1300,'#ffe0a0',.9-.45*k))
def borde(cv,t,q,d):
    c=dx(seg(q,.7,2.6));y=mix(1530,1290,.12+.82*c)
    def av(cv):
        with couche(cv,.90,flou=3):
            for k,x in enumerate((330,478)):
                hx,hy=x,y+30-8*sin(pi*c);cv.drawPath(tube([(120+k*70,900),((mix(120,x,.45),1040) if k==0 else (205,1235)),(hx-10,hy-26)],30,17,rm=25),pt(NO));cv.drawPath(cer(hx,hy-12,25,20),pt(NO));[cv.drawPath(tube([(hx-16+i*11,hy-6),(hx-20+i*14,hy+34-3*abs(i-1.5))],8,6),pt(NO)) for i in range(4)]
    with vue(cv,540,1130-14*t,1.18+.03*t):
        chambre(cv,q,0,.12+.82*c,au_lit(q,mains=0,yy_=20,r=-7,cl=1,sm=.25+.4*c,joue=.7),lambda c2:ombre(c2,60,1440,.42,None,None,q,pen=190+30*c,Hn=720),avant=av,photo=2);nuitL(cv,0,'#2e3c6a')
def hesite(cv,t,q,d):
    a=dx(seg(q,.1,.95));b=dx(seg(q,1.5,2.4))
    with vue(cv,740,1190,1.62+.03*t):
        def av(c):
            x,y=mix(690,940,a)-110*b,mix(1330,1232,a)+70*b;pi_(c,tube([(640,1370),(mix(680,800,a),1350),(x,y)],30,22),PYN,(0,12,PYNO),(-3,-3,LL['li']));main(c,x+8,y-4,22,a=-20+60*b)
        chambre(cv,q,0,.80,au_lit(q,mains=0,yy_=10,lk=(.75-1.3*b,.1-.6*b),tri=1,sm=-.2,cl=1 if 1.3<q<1.42 else 0),lambda c:ombre(c,120,1440,.95,(360,900),(560,980),q,pen=260),avant=av,photo=2);nuitL(cv,0)
def chignon(cv,t,q,d):
    m=1-dx(seg(q,.5,2.3));z=dx(seg(t,.3,2.5))
    with vue(cv,mix(540,440,z),mix(1000,740,z),mix(1.06,1.42,z)):
        chambre(cv,q,0,.72,au_lit(q,mains=0,yy_=6,lk=(-.45,-.85),tri=1,o=.12),lambda c:ombre(c,mix(170,200,m),1440,m,(mix(380,300,m),mix(1090,800,m)),(mix(480,600,m),mix(1120,760,m)),q,pen=mix(150,250,m),Hn=760),photo=2);nuitL(cv,0,'#30406e',lambda:cv.drawRect(GR,rad(360,720,600,'#ffd8b0',.5*(1-m))))
        halo(cv,360,700,480,'#8fb4ff',.16*(1-m))
def chasse(cv,t,q,d):
    k=dx(seg(q,.3,1.5))
    with vue(cv,540,960,1.0+.03*t):
        papier(cv,'#5a7f98','#456a86',y1=2600)
        cv.drawPath(poly([(-50,60),(460,-40),(760,1920),(140,1920)]),pt('#a9c8ff',.16))
        ombre(cv,-90,2150,0,None,None,q,s=1.9,pen=250,Hn=690,a=.88,flou=7,tete=8)
        with en(cv,640,1290+4*sin(q*1.4),2.45,-5*k):
            noe_corps(cv,jambes=0,mg=None,md=None,L=LL);noe_tete(cv,-.35,(-.5,-.75),cl=(1 if 2.5<q<2.68 else 0) if q<4.5 else dx(seg(q,4.5,4.8)),sm=-.5+.1*k,tri=1,larme=(.05+q*.42) if q>.7 else 0,L=LL,joue=.75)
        with couche(cv,.86,flou=4):   # la main d'ombre sur la joue
            x,y=mix(140,392,k),mix(1360,1232,k);cv.drawPath(tube([(-120,1560),(120,1440),(x-60,y+60)],80,40),pt(NO));cv.drawPath(cer(x-36,y+30,58,50),pt(NO));[cv.drawPath(tube([(x-40+i*18,y+14),(x-14+i*24,y-54+7*i*i-10*sin(q*1.2)),(x+2+i*25,y-104+13*i*i)],19,12),pt(NO)) for i in range(4)];cv.drawPath(tube([(x-20,y+56),(x+34,y+50),(x+70,y+26)],18,12),pt(NO))
        with lumiere(cv,'#3a4a80'):cv.drawRect(GR,rad(640,1050,820,'#c8d8ff',.75));cv.drawRect(GR,rad(200,560,700,'#ffcf9a',.40+.1*k))
def serre(cv,t,q,d):
    k=dx(seg(q,0,1.1))
    with vue(cv,540,990,1.20+.03*t):
        def om(c):
            ombre(c,430,1440,0,None,None,q,s=1.12,pen=60,Hn=700,a=.90,tete=22*k)
        def noe(c):
            with en(c,mix(620,590,k),1090+3*sin(q*1.5),1.12,-7*k):
                L=dict(c=1,li='#c8dcff',la=6);noe_corps(c,bas=230,mg=None,md=None,dos=1,L=L);[pi_(c,tube([(s*46,32),(s*76,78),(s*(80-16*k),118-40*k)],26,23),PYN,(-12,10,PYNO),(3,-2,'#c8dcff')) for s in(-1,1)];[pi_(c,cer(s*92,-74,20,26),PEAU,None,(2,-2,'#c8dcff')) for s in(-1,1)];pi_(c,bl([(-60,-60),(60,-60),(34,12),(-34,12)]),PEAU,(-20,0,PEAUO));meches_noe(c,L,0)
        def av(c):
            with couche(c,.90,flou=4):
                for a,b in((1130,1190),(1210,1290)):
                    X=mix(420,700,k);c.drawPath(tube([(400,a-110),(mix(400,500,k),b+16),(X,b-30)],40,22,rm=34),pt(NO));[c.drawPath(tube([(X-6,b-42+i*12),(X+46*k,b-60+i*17)],9,6),pt(NO)) for i in range(4)]
        chambre(cv,q,0,.18,noe,om,avant=av,photo=2);nuitL(cv,0,'#34447a',lambda:cv.drawRect(GR,rad(540,1000,640,'#ffd0a0',.6)))
        halo(cv,540,1000,620,'#ffb880',.10)
def bras(cv,t,q,d):
    with vue(cv,540,mix(1080,980,dx(t/d)),1.24-.045*t):
        def av(c):
            with couche(c,.88,flou=4):
                b=3*sin(q*1.4);c.drawPath(tube([(300,1010),(330,1240),(500,1372+b),(640,1366+b)],44,22,rm=36),pt(NO));[c.drawPath(tube([(630,1352+b+i*10),(690,1346+b+i*14)],9,6),pt(NO)) for i in range(4)]
        chambre(cv,q,0,.80,au_lit(q,mains=0,yy_=10,r=-13,cl=1,sm=.75,joue=.75),lambda c:ombre(c,230,1440,0,None,None,q*.8,s=1.05,pen=130,Hn=600,a=.90,tete=16+2*sin(q*1.4)),avant=av,photo=1,debr=1,traits=99);nuitL(cv,0,'#34447a',lambda:(cv.drawRect(GR,rad(500,1080,700,'#ffd0a0',.55)),cv.drawRect(GR,rad(912,1230,150,'#ffe0b0',.8))))
        halo(cv,500,1050,640,'#ffb880',.08)
        for i in range(18):u=(t*.07+h(i,1))%1;cv.drawPath(cer(160+760*h(i,2)+24*sin(t*.8+i),1150-700*u,3+3*h(i,3)),pt('#dce8ff',.6*sin(pi*u)))
SC=dict(meurt=meurt,va=va,danse=danse,chien=chien,attend=attend,jamais=jamais,photo=photo,monstre=monstre,penche=penche,allume=allume,cent=cent,matin=matin,papa=papa,borde=borde,hesite=hesite,chignon=chignon,chasse=chasse,serre=serre,bras=bras)
T0=[];_t=0
for n,d,_ in PL:T0.append(_t);_t+=d
N.PL,N.SC,N.SON,N.T0,N.T=PL,SC,SON,T0,round(_t,3)
N.SUR=dict(borde=1660,serre=1660,bras=330,hesite=1590,chignon=290,allume=1600,chasse=1650,papa=1610,matin=1620,photo=1600,danse=1600,chien=1620,attend=1690,jamais=1590,penche=1610,monstre=1610,cent=1610)
N.COUL=dict(matin='#fff8e8',papa='#a8d0ff');N.FL=dict(allume=0.,matin=.8)
N.MOT={k:CO for k in('jamais','monstre.','chassais.','moi.','je','la')}|{'son':LI,'chignon.':LI,'bordait.':LI,'border.':LI,'me':LI,'ses':LI,'bras.':LI,'reste.':GL,'noir.':OR,'que':CO,'le':OR}
if __name__=='__main__':N.main_()
