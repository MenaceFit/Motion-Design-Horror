"""« La dame du troisieme », version courte dessinee. python nuit.py sortie.mp4 | planche.jpg t,t,t | image.png t | temps.json"""
import sys,json,subprocess
from gens import *
FPS=24;OR,CO,LI,GL='#ffc861','#ff8064','#dcb8ff','#a9f0fb'
PL=[('pleure',3.3,[(.05,'Dans mon immeuble,'),(1.0,'quand la dame du 3e'),(2.05,'*pleure* devant ta porte…')]),
('tourne',2.3,[(.1,'quelqu’un *meurt*'),(1.15,'chez toi.')]),
('facade',2.1,[(.1,'Toujours'),(.75,'le *lendemain.*')]),
('dessous',2.7,[(.1,'Hier soir, elle a pleuré'),(1.35,'devant *la nôtre.*')]),
('deux',3.0,[(.1,'Chez nous, on est deux.'),(1.35,'Mamie.'),(2.15,'Et *moi.*')]),
('chaise',2.0,[(.1,'J’ai bloqué *la porte.*')]),
('tasses',2.9,[(.1,'Mamie, elle,'),(.95,'a sorti *trois tasses.*')]),
('viens',2.0,[(.1,'« Viens t’asseoir, ma puce. »')]),
('cri',2.1,[(.05,'« PAS MAINTENANT ! »'),(1.05,'« VA-T’EN ! »')]),
('nuit',2.6,[(.1,'J’ai tenu'),(1.0,'*toute la nuit.*')]),
('matin',1.9,[(.15,'J’avais *gagné.*')]),
('vide',3.2,[(.9,'Le soir,'),(1.7,'son fauteuil était *vide.*')]),
('previent',3.5,[(.1,'La dame ne tue personne.'),(1.95,'Elle *prévient.*')]),
('fenetres',2.7,[(.1,'Elle pleure pour te laisser'),(1.45,'une *dernière nuit.*')]),
('seule',3.9,[(.3,'Moi, la mienne,'),(1.6,'je l’ai passée'),(2.5,'à tenir *une chaise.*')]),
('fin',4.8,[(.6,'N’attends pas.'),(2.2,'Appelle-les *ce soir.*')])]
T0=[];_t=0
for n,d,_ in PL:T0.append(_t);_t+=d
T=round(_t,3)
SUR={'deux':955,'cri':1560,'fin':300,'seule':330,'fenetres':1560,'dessous':330,'chaise':1590,'tasses':1600,'facade':1500}
COUL={'viens':LI,'cri':CO};MOT={'pleure':GL,'meurt':CO,'lendemain.':CO,'la':OR,'nôtre.':CO,'moi.':CO,'trois':LI,'tasses.':LI,'vide.':GL,'prévient.':GL,'dernière':OR,'nuit.':OR,'chaise.':CO}
SON=dict(pleure=[(0,'nuit',1),(.1,'pleurs',1),(0,'gouttes',1)],
 tourne=[(0,'grave',1),(.1,'craque',1),(1.12,'impact',.8)],
 facade=[(0,'vent',.8),(.78,'interrupteur',1),(.78,'cloche',.7)],
 dessous=[(0,'pleurs_loin',1),(1.2,'gouttes',.8)],
 deux=[(0,'whoosh',.8),(1.25,'poc',.8),(2.05,'pouf',.7)],
 chaise=[(.05,'racle',.8),(.75,'coup',1),(.78,'craque',.7)],
 tasses=[(.0,'horloge',.7),(1.2,'tasse',1),(1.6,'tasse',1),(2.0,'tasse',1)],
 viens=[(0,'horloge',.7),(.2,'laine',.6)],
 cri=[(0,'coup',1),(1.05,'impact',1)],
 nuit=[(0,'horloge',1),(0,'coeur_lent',.8),(.2,'whoosh',.4)],
 matin=[(0,'fanfare',1)],
 vide=[(.4,'horloge_lente',1),(0,'vent',.3)],
 previent=[(0,'pleurs_doux',.8),(1.95,'cloche',.7)],
 fenetres=[(.05,'ting',.5),(.7,'ting',.4),(1.45,'cloche',.7)],
 seule=[(.2,'horloge_lente',.7),(2.5,'craque',.35)],
 fin=[(.3,'tasse',.6),(2.2,'boite',.5)])
# ================= decors
def papier(cv,c,c2,x0=-600,x1=1700,y0=-600,y1=1400):
    cv.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),pt(c))
    for i in range(int((x1-x0)/90)):
        x=x0+i*90+45;trait(cv,[(x-45,y0),(x-45,y1)],c2,3,.5)
        for j in range(int((y1-y0)/120)):
            y=y0+j*120+(60 if i%2 else 0)
            with en(cv,x,y):cv.drawPath(bl([(0,-30,1),(11,-10),(0,8,1),(-11,-10)]),pt(c2,.6));cv.drawPath(bl([(0,10,1),(24,-4),(14,16)]),pt(c2,.45));cv.drawPath(bl([(0,10,1),(-24,-4),(-14,16)]),pt(c2,.45))
def lambris(cv,y,c,c2,ha=300,x0=-600,x1=1700):
    cv.drawRect(skia.Rect.MakeLTRB(x0,y-ha,x1,y),pt(c));cv.drawRect(skia.Rect.MakeLTRB(x0,y-ha-20,x1,y-ha),pt(mel(c,'#ffffff',.14)));cv.drawRect(skia.Rect.MakeLTRB(x0,y-ha,x1,y-ha+12),pt(c2,.7,4));cv.drawRect(skia.Rect.MakeLTRB(x0,y-40,x1,y),pt(mel(c,'#ffffff',.07)))
    for i in range(int((x1-x0)/190)):b=bo(x0+i*190+20,y-ha+36,150,ha-104,6);pi_(cv,b,c,(-10,-10,c2),(-4,-4,mel(c,'#ffffff',.2)),5)
def parquet(cv,y,c,c2,y1=2700):
    cv.drawRect(skia.Rect.MakeLTRB(-900,y,2000,y1),deg(0,y,0,y+650,[c2,c]))
    for i in range(-16,17):trait(cv,[(540+i*70,y),(540+i*260,y+1000)],c2,5,.7)
    for i in range(-16,16):
        for j in range(3):
            u=(j+h(i,j))/3;k=70+190*u;a=y+1000*u;trait(cv,[(540+i*k,a),(540+(i+1)*k,a)],c2,4,.7)
            trait(cv,[(540+(i+.3)*k,a+30),(540+(i+.36)*(k+22),a+140)],c2,3,.35)
def carreaux(cv,y,c,c2):
    cv.drawRect(skia.Rect.MakeLTRB(-900,y,2000,2700),pt(c));Y=[y+14*(1.62**k-1)*1.6 for k in range(11)]
    for k in range(10):
        a,b=[(q-y)/1000 for q in Y[k:k+2]]
        for i in range(-14,14):
            if (i+k)%2:cv.drawPath(poly([(540+i*(90+250*a),Y[k]),(540+(i+1)*(90+250*a),Y[k]),(540+(i+1)*(90+250*b),Y[k+1]),(540+i*(90+250*b),Y[k+1])]),pt(c2))
    cv.drawRect(skia.Rect.MakeLTRB(-900,y,2000,y+130),deg(0,y,0,y+130,[('#05070f',.6),('#05070f',0)]))
def porte(cv,x,y,l,ha,num,c='#a8452f',o='#5f1f2a',judas=1):
    """x milieu, y bas"""
    cv.drawPath(bo(x-l/2-34,y-ha-34,l+68,ha+34,6),pt('#241a28'));pi_(cv,bo(x-l/2-26,y-ha-26,l+52,ha+26,4),'#6d5140',(-10,10,'#3a2a30'),(-5,-5,'#b48a5e'));cv.drawRect(skia.Rect.MakeXYWH(x-l/2,y-ha,l,ha),pt('#0c0a12'));pi_(cv,bo(x-l/2+4,y-ha+4,l-8,ha-14,4),c,(-22,10,o),(-5,-3,mel(c,'#ffd9a0',.45)),12)
    for a,b,q,w in((-.38,-.93,.33,.40),(.05,-.93,.33,.40),(-.38,-.42,.33,.34),(.05,-.42,.33,.34)):r=bo(x+a*l,y+b*ha,q*l,w*ha,4);pi_(cv,r,mel(c,o,.35),(10,-10,o),(5,5,mel(c,'#ffd9a0',.25)),6)
    cv.drawPath(cer(x+l*.41,y-ha*.47,17),pt(o));pi_(cv,cer(x+l*.41,y-ha*.48,17),'#e0a83e',(-6,6,'#8a5320'),(-4,-4,'#fff0b0'),2)
    if judas:pi_(cv,cer(x,y-ha*.77,34),'#e0a83e',(-8,8,'#8a5320'),(-4,-4,'#fff0b0'),3);f=skia.Font(PO7,44);cv.drawString(num,x-f.measureText(num)/2,y-ha*.77+16,f,pt('#3a1c1c'))
def applique(cv,x,y,on=1):
    pi_(cv,bo(x-8,y,16,50,6),'#8a5320');pi_(cv,poly([(x-34,y),(x+34,y),(x+20,y-58),(x-20,y-58)]),mel('#6a5a50','#ffe0a0',on),(-14,0,mel('#40364a','#ff9d4a',on)))
def cadre(cv,x,y,l,ha,f=None):
    pi_(cv,bo(x,y,l,ha,4),'#8a5a34',(-6,6,'#4a2a28'),(-4,-4,'#e0b070'));cv.drawRect(skia.Rect.MakeXYWH(x+14,y+14,l-28,ha-28),pt('#d9c9a4'))
    cv.save();cv.clipRect(skia.Rect.MakeXYWH(x+14,y+14,l-28,ha-28));f and f();cv.restore()
def tasse(cv,x,y,s=1,c='#e2542b',co='#8f2a2b',t=0,vap=1,g=0):
    with en(cv,x,y,s):
        cv.drawPath(cer(0,6,78,13),pt('#1a0d18',.45,6));pi_(cv,cer(0,0,72,13),'#f4e8d2',(-20,4,'#b99c90'));cv.drawPath(cer(56,-44,23,21),pt(co,1,0,11))
        pi_(cv,bl([(-50,-78,1),(50,-78,1),(44,-26),(24,-4),(-24,-4),(-44,-26)]),c,(-24,6,co),(-6,-2,'#ffe0b0'),6);cv.drawPath(cer(0,-78,50,11),pt(mel(c,'#ffffff',.35)));cv.drawPath(cer(0,-76,43,8),pt('#6e2f16'))
        [cv.drawPath(cer(-24+i*24,-42,6),pt('#fff0cc',.9)) for i in range(3)]
        if vap:vapeur(cv,0,-80,t,.9,.5,g=g)
TA=(('#e2542b','#8f2a2b'),('#8d4a78','#4a2450'),('#5fb4c4','#2a6480'))
def chaise(cv,x,y,s=1,r=0,c='#c98238',o='#6d3426'):
    with en(cv,x,y,s,r):
        for a in(-86,86):pi_(cv,tube([(a,-20),(a*1.12,250)],15,11),c,(6,0,o),(-4,0,'#ffd58a'));pi_(cv,tube([(a*.95,-330),(a,0)],13,16),c,(6,0,o),(-4,0,'#ffd58a'))
        for yy in(-310,-220,-130):pi_(cv,bo(-90,yy,180,34,14),c,(0,10,o),(-3,-3,'#ffd58a'))
        pi_(cv,bl([(-104,-26),(104,-26),(122,14),(-122,14)]),c,(0,14,o),(-4,-4,'#ffd58a'));pi_(cv,tube([(-94,130),(94,130)],9,9),o)
def entree(cv,t,froid=1,pieds=1,flaque=0,num=0,sec=0):
    papier(cv,'#3f7a72','#2f6260',y1=1130);lambris(cv,1390,'#7d4f3c','#4a2a30',270);parquet(cv,1390,'#a8683f','#5a302e')
    porte(cv,540,1390,440,900,'5',judas=0,c='#b04a30');cadre(cv,60,520,170,220,lambda:(cv.drawPath(cer(145,650,46,60),pt('#8a6a5a')),cv.drawPath(cer(145,600,30,32),pt('#5a4040'))));cadre(cv,870,600,150,150,lambda:cv.drawPath(cer(945,690,34,40),pt('#e2542b')))
    pi_(cv,bo(850,840,190,16,6),'#5a3428');
    for i,(c,o) in enumerate((('#8d4a78','#4a2450'),('#e0a83e','#8a5320'))):x=890+i*96;pi_(cv,bl([(x-16,866),(x+16,866),(x+44,1120),(x+34,1210),(x-34,1210),(x-44,1120)]),c,(-14,6,o),(-4,-2,'#ffe0b0'))
    if pieds:
        w=10*sin(t*2.1);cv.drawRect(skia.Rect.MakeLTRB(326,1374,754,1392),pt('#d6fbff',froid))
        for x in(450,610):cv.drawRect(skia.Rect.MakeLTRB(x+w-30,1374,x+w+30,1392),pt('#071018'))
    if flaque:
        p=bl([(540-250*flaque,1400),(400,1392),(660,1392),(540+240*flaque,1404),(540+300*flaque,1450+40*flaque),(600,1470+70*flaque),(420,1462+60*flaque),(540-310*flaque,1440+30*flaque)]);cv.drawPath(p,pt('#9fe0ea',.62));cv.save();cv.clipPath(p,skia.ClipOp.kIntersect,True);cv.drawRect(skia.Rect.MakeLTRB(330,1390,750,1600),deg(0,1390,0,1560,[('#b04a30',.55),('#b04a30',0)]));trait(cv,[(300,1452),(520,1446),(700,1456)],'#ffffff',5,.6);cv.restore()
def rais(cv,a=1,l=1.):
    """lumiere glacee sous la porte, en eventail sur le sol, coupee par deux pieds"""
    p=skia.Paint(deg(0,1385,0,1900,[('#a8f4ff',.95*a),('#58b8d8',.35*a),('#58b8d8',0)]));
    for A,B in((330,415),(480,575),(645,750)):cv.drawPath(poly([(A,1385),(B,1385),(540+(B-540)*2.3*l,1920),(540+(A-540)*2.3*l,1920)]),p)
def cuisine(cv,t,lampe=1,lune=1,ciel=('#0d2140','#29507a')):
    papier(cv,'#4b8078','#38696a',y1=1200);lambris(cv,1330,'#8a5540','#4e2c34',240);parquet(cv,1330,'#a8683f','#5a302e')
    cv.drawRect(skia.Rect.MakeXYWH(650,420,330,430),deg(0,420,0,850,list(ciel)))
    if lune:cv.drawPath(cer(870,540,48),pt('#fff6da'));
    for i in range(16):a=h(i,3);y=430+((h(i,4)+t*(.05+.04*a))%1)*410;cv.drawPath(cer(660+a*310+8*sin(t+i),y,3+3*h(i,8)),pt('#ffffff',.85))
    for r in((640,408,350,20),(640,840,350,28),(640,408,20,450),(970,408,20,450),(805,408,18,450),(640,620,350,14)):pi_(cv,bo(*r,3),'#e3cba4',(-6,6,'#9a7a6c'))
    for s,x in((1,600),(-1,1030)):pi_(cv,bl([(x-60,390),(x+60,390),(x+44,640),(x+66,900),(x-66,900),(x-44,640)]),'#c8503a',(-20,10,'#7a2836'),(-5,0,'#ffb080'))
    pi_(cv,bo(60,560,400,22,4),'#7a4a34',(0,10,'#40262c'))
    for i in range(5):x=100+i*78;c=('#e0a83e','#5fb4c4','#f4e8d2','#8d4a78','#c8503a')[i];ha=70+30*h(i,1);pi_(cv,bo(x-26,560-ha,52,ha,10),c,(-14,6,mel(c,'#1a1030',.5)),(-4,-3,'#fff0c8'))
def lampe(cv,x,y,s=1):
    trait(cv,[(x,-300),(x,y-90*s)],'#1a1424',7);cv.drawPath(cer(x,y+6*s,40*s,20*s),pt('#fff3c4'));pi_(cv,bl([(x-140*s,y,1),(x-60*s,y-84*s),(x,y-104*s),(x+60*s,y-84*s),(x+140*s,y,1),(x,y+14*s)]),'#e0a83e',(-50*s,0,'#8f4a24'),(-6,-4,'#fff0b0'),12)
def table(cv,y,x0=60,x1=1020,c='#c0703c',o='#6d3426'):
    pi_(cv,bl([(x0,y,1),(x1,y,1),(x1+50,y+90,1),(x0-50,y+90,1)]),c,(0,26,mel(c,o,.6)),None,18)
    for i in range(3):trait(cv,[(x0+120*i,y+20+i*24),(x0+430+140*i,y+18+i*24)],o,3,.4)
    pi_(cv,bo(x0-50,y+88,x1-x0+100,44,4),o,(0,16,'#3a1a22'),(0,-5,'#ffc27a'))
def nap(cv,x0,x1,y):
    """nappe a carreaux qui tombe"""
    p=poly([(x0,y),(x1,y),(x1+70,y+110),(x1+70,y+420),(x0-70,y+420),(x0-70,y+110)]);cv.drawPath(p,pt('#f1e2c6'));cv.save();cv.clipPath(p,skia.ClipOp.kIntersect,True)
    for i in range(-1,int((x1-x0)/80)+2):cv.drawPath(poly([(x0+i*80,y),(x0+i*80+40,y),(x0-70+(i*80+40)*(x1-x0+140)/(x1-x0),y+110),(x0-70+(i*80)*(x1-x0+140)/(x1-x0),y+110)]),pt('#d85a45',.5));a=x0-70+(i*80)*(x1-x0+140)/(x1-x0);cv.drawRect(skia.Rect.MakeLTRB(a,y+110,a+46,y+500),pt('#d85a45',.5))
    for a,b in((0,26),(58,30),(110,40),(200,46),(290,46),(380,46)):cv.drawRect(skia.Rect.MakeLTRB(x0-90,y+a,x1+90,y+a+b),pt('#d85a45',.42))
    cv.drawRect(skia.Rect.MakeLTRB(x0-90,y+110,x1+90,y+430),deg(0,y+110,0,y+430,[('#4a1c38',.28),('#2a1030',.75)]));cv.restore()
def couple(cv,x,y,k,t):
    """petites silhouettes dans une fenetre"""
    c='#4a1f2c';b=2*sin(t*2+k)
    if k==0:cv.drawPath(cer(x-14,y-52+b,17),pt(c));cv.drawPath(cer(x+16,y-42+b,15),pt(c));cv.drawPath(bl([(x-42,y),(x-30,y-32),(x+28,y-28),(x+42,y)]),pt(c))
    elif k==1:cv.drawPath(cer(x,y-54,18),pt(c));cv.drawPath(bl([(x-34,y),(x-24,y-34),(x+24,y-34),(x+34,y)]),pt(c));trait(cv,[(x+26,y-22),(x+36,y-40),(x+20,y-56+b*.5)],c,9)
    elif k==2:cv.drawPath(cer(x-18,y-34,13),pt(c));cv.drawPath(cer(x+16,y-56+b,17),pt(c));cv.drawPath(bl([(x-34,y),(x-20,y-20),(x+14,y-36),(x+38,y)]),pt(c));trait(cv,[(x+12,y-30),(x-14,y-20)],c,8)
    else:cv.drawPath(cer(x,y-50,18),pt(c));cv.drawPath(bl([(x-34,y),(x-24,y-30),(x+24,y-30),(x+34,y)]),pt(c))
def immeuble(cv,t,on):
    cv.drawRect(GR,deg(0,-200,0,1500,['#081128','#17345a','#4a6f8c']));cv.drawPath(cer(905,60,80),pt('#fff3d0'));cv.drawPath(cer(880,40,14),pt('#ead9b0',.6));cv.drawPath(cer(930,86,20),pt('#ead9b0',.6))
    for i in range(40):cv.drawPath(cer(h(i,1)*1500-200,h(i,2)*700-200,1.5+2.5*h(i,3)),pt('#ffffff',.3+.5*abs(sin(t*2+i))))
    for i in range(9):x=-260+i*190;ha=300+260*h(i,7);cv.drawRect(skia.Rect.MakeLTRB(x,1500-ha,x+180,1900),pt('#1b3350'));[cv.drawRect(skia.Rect.MakeXYWH(x+30+j*60,1540-ha,22,30),pt('#ffcf7a',.6)) for j in range(2) if h(i,j,5)>.4]
    pi_(cv,bo(190,330,700,1500),'#6a4a58',(-120,0,'#3a2740'),(-8,0,'#c8a0a0'),30)
    for i in range(300):x,y=200+h(i,1)*670,420+h(i,2)*1300;cv.drawPath(bo(x,y,38,12,2),pt('#8a6068' if i%2 else '#4a3048',.45))
    pi_(cv,poly([(130,340),(950,340),(850,170),(230,170)]),'#33465e',(-90,0,'#1c2a42'),(-6,-6,'#a8c8dc'),16);cv.drawPath(bl([(120,340,1),(236,166,1),(400,152),(700,158),(846,166,1),(960,340,1),(800,322),(600,344),(380,322)]),pt('#e6f2f6'));pi_(cv,bo(300,60,90,150),'#5a3c4a',(-20,0,'#33223a'));cv.drawPath(bl([(290,66),(345,38),(400,66),(394,80),(296,80)]),pt('#e6f2f6'))
    k=0
    for j in range(5):
        for i in range(3):
            x,y=256+i*200,420+j*250;v=on(j*3+i,t);cv.drawPath(bo(x-14,y-14,176,206,4),pt('#d8c0a8'));r=skia.Rect.MakeXYWH(x,y,148,178);cv.drawRect(r,pt(mel('#132238','#ffc45e',v)))
            if v>.05:
                cv.save();cv.clipRect(r);cv.drawRect(r,rad(x+74,y+50,150,'#fff2b8',.9*v));
                with couche(cv,v):couple(cv,x+74,y+178,k%4,t)
                cv.restore()
            for q in((x+70,y,8,178),(x,y+76,148,8)):cv.drawRect(skia.Rect.MakeXYWH(*q),pt('#8a6a66'))
            pi_(cv,bo(x-22,y+178,192,18,3),'#e6f2f6');k+=1
def neige(cv,t,n=70,s=1,a=.9):
    for i in range(n):p=h(i,9);x=((h(i,1)+.02*sin(t*1.2+i)+t*.012*(1+p))%1)*1240-80;y=((h(i,2)+t*(.05+.10*p))%1)*2040-60;cv.drawPath(cer(x,y,(2+7*p**2)*s),pt('#ffffff',a*(1-.4*p),2*p))
def eteint(cv,c,a=1):cv.drawRect(GR,pt(c,a))
PO7=skia.Typeface.MakeFromFile(ICI+'/../polices/poppins-700.ttf')
# ================= plans : t camera (continu), q poses (12/s)
def couloir(cv,t,num='5',fl=1):
    papier(cv,'#4a6f78','#365862',y1=1200);lambris(cv,1440,'#3c4a62','#1e2940',330);carreaux(cv,1440,'#c9c0a8','#3a4a5c');porte(cv,770,1440,380,860,num);pi_(cv,bl([(590,1462),(950,1462),(990,1530),(560,1530)]),'#a8643a',(0,16,'#5a3028'));applique(cv,1010,560,fl);applique(cv,-60,560,.1)
def pleure(cv,t,q,d):
    fl=.92+.08*sin(q*31)*(h(int(q*12),1)>.6)-(.55 if 2.25<q<2.42 else 0)
    with vue(cv,540+20*t,960-14*t,1.06+.035*t,1,-.6+.25*t):
        couloir(cv,t,'5',fl)
        p=bl([(80,1520),(260,1484),(560,1480),(700,1530),(560,1610),(240,1624)]);cv.drawPath(p,pt('#9fd8e6',.55));cv.save();cv.clipPath(p,skia.ClipOp.kIntersect,True)
        with en(cv,0,3000,1,0,1,-1):
            with couche(cv,.6):dame_profil(cv,q)
        cv.restore()
        for i in range(3):u=(t*.9+i/3)%1;cv.drawPath(cer(610-i*140,1552,20+80*u,(20+80*u)*.22),pt('#e8fdff',.7*(1-u),0,4))
        dame_profil(cv,q)
        for i in range(4):u=((t*.75+i*.25)%1);goutte(cv,628-i%2*60,640+u*u*880,1.4)
        with lumiere(cv,'#31476e'):cv.drawRect(GR,rad(1010,530,900,'#ffb765',1.*fl));cv.drawRect(GR,rad(1010,530,330,'#ffe0a0',.8*fl));cv.drawRect(GR,rad(330,1100,620,'#3d7f9a',.55))
        halo(cv,1010,520,420,'#ff9a40',.42*fl)
def tourne(cv,t,q,d):
    e=dx(seg(q,.12,1.0));o=dep(seg(q,1.1,1.42),1.4);z=1+.05*t+.05*(q>1.1)
    cv.drawRect(GR,deg(0,0,0,1920,['#16324a','#0a1424']))
    with vue(cv,540,960,z,1,-2+1.5*t):
        with en(cv,560,840,1.18):dame_visage(cv,o,.12+.8*e,(.0,.1+.12*sin(q*2)),q,0,pu=.62-.34*seg(q,1.3,1.55),larme=q>.9)
    with lumiere(cv,'#3a5a80'):cv.drawRect(GR,rad(560,760,760,'#bfefff',.75+.25*(q>1.1)));cv.drawRect(GR,rad(1080,900,520,'#ff9a50',.5))
    halo(cv,540+.0,760,700,'#4ac0e0',.10+.12*(q>1.1))
def facade(cv,t,q,d):
    with vue(cv,540+10*t,960-40*t,1.02+.05*t):immeuble(cv,q,lambda k,u:.06 if k in(1,5,12) else (0. if u>.78 else 1.) if k==7 else 1.);
    with lumiere(cv,'#5f7aa8'):cv.drawRect(GR,rad(540,1000,900,'#ffc07a',.6));cv.drawRect(GR,rad(905,110,420,'#c8e0ff',.7))
    halo(cv,905,110,260,'#fff0c0',.25);neige(cv,t)
def dessous(cv,t,q,d):
    fl=.35+.55*dx(seg(t,1.3,2.4))
    with vue(cv,540,1060+16*t,1.04+.045*t):
        entree(cv,q,1,1,fl)
        with lumiere(cv,'#2b3c66'):rais(cv,1);cv.drawRect(GR,rad(540,1390,700,'#4fb0cc',.7));cv.drawRect(GR,rad(100,2000,900,'#ff9a4a',.75))
        rais(cv,.32);halo(cv,540,1390,420,'#4ac8e8',.35)
        with en(cv,330,1420+3*sin(q*5),1.25,1.2*sin(q*2)):mina_corps(cv,mg=(-64,140),md=(70,136),dos=1,L=dict(c=1,li='#9ff0ff',la=7));mina_dos(cv,dict(c=1,li='#9ff0ff',la=7))
        with en(cv,330,1420,1.25):cv.drawPath(bl([(-150,-250),(20,-270),(60,300),(-150,400)]),pt('#0a1230',.0))
def deux(cv,t,q,d):
    a=t<1.3;b=ex(seg(q,1.25,1.65));c=ex(seg(q,2.05,2.45))
    papier(cv,'#d08a3c','#b8702e',y1=2600)
    e=[ex(seg(q,0,.4)),ex(seg(q,.08,.48))]
    # deux cases inclinees
    def case(p,co,f):cv.save();cv.clipPath(poly(p),skia.ClipOp.kIntersect,True);cv.drawRect(GR,pt(co));f();cv.restore()
    y=960+(70 if b and not c else 0)*(b-c)+(-70*c)
    def m():
        cv.drawRect(GR,rad(420,330,900,'#ffce7a',.8));k=1+.07*b*(1-c)+.03*sin(t)
        for i in range(12):cv.drawPath(cer(h(i,1)*1080,h(i,2)*900,26+30*h(i,3)),pt('#fff0c0',.10))
        with en(cv,560,640+(1-e[0])*500,2.1*k,-2+2*sin(q*1.6)):mamie_corps(cv,mg=None,md=None);mamie_tete(cv,-.2,(-.1,.2),cl=1 if 1.75<q<1.9 else 0,sm=.9)
    def n():
        cv.drawRect(GR,rad(660,1200,900,'#5fc4c0',.7));k=1+.07*c+.02*sin(t*1.3)
        with en(cv,520,1580+(1-e[1])*600-20*abs(sin(q*7))*c*(1-seg(q,2.5,2.9)),2.15*k,3*sin(q*1.9)):mina_corps(cv,mg=(-88,70) if not c else (-60,40),md=(88,70));mina_tete(cv,.2,(0,-.35 if not c else .0),cl=1 if .7<q<.8 else 0,sm=.9 if c else .3,o=.35*c)
    case([(-50,-50),(1130,-50),(1130,y-60),(-50,y+60)],'#7a3a4c',m);case([(-50,y+60),(1130,y-60),(1130,2000),(-50,2000)],'#1f5a66',n);cv.drawPath(poly([(-50,y+48),(1130,y-72),(1130,y-48),(-50,y+72)]),pt('#fff0d0'))
    if b and not c:cv.drawPath(poly([(-50,y+72),(1130,y-48),(1130,2000),(-50,2000)]),pt('#0a1024',.55*b))
    if c:cv.drawPath(poly([(-50,-50),(1130,-50),(1130,y-72),(-50,y+48)]),pt('#0a1024',.6*c))
def chaiseP(cv,t,q,d):
    u=seg(q,.15,.75);p=dx(u);im=max(0,1-(q-.75)*5) if q>.75 else 0;x=mix(1000,545,p)
    with vue(cv,540+im*10*sin(q*90),1100,1.1+.03*t+.04*im):
        entree(cv,q,1,1,.9);chaise(cv,x,1420,1.25,-7 if q>.75 else 5*sin(q*30)*(1-u))
        with en(cv,x+215,1400+6*sin(q*26)*(q<.8),1.2,-13+6*(q>.8)):
            L=dict(c=-1,li='#9ff0ff',la=7);mina_corps(cv,mg=(-120,40),md=(-104,92),cd=(-20,110),L=L);mina_tete(cv,-1,(-.7,.1),L=L,sour=1,o=.12,sm=-.4)
        for i in range(5):
            if q>.75:v=seg(q,.75,1.3);cv.drawPath(cer(420+i*60+(i-2)*60*v,1720-60*v,26*(1+v)),pt('#e8d8c0',.35*(1-v),8))
        with lumiere(cv,'#3a4a78'):rais(cv,.9);cv.drawRect(GR,rad(540,1390,640,'#58b8d0',.7));cv.drawRect(GR,rad(1050,900,900,'#ffa95a',.85))
        halo(cv,540,1390,400,'#4ac8e8',.3)
def tasses(cv,t,q,d):
    with vue(cv,540,1080,1.05+.03*t):
        with vue(cv,540,960,1+.02*t,.5):cuisine(cv,q)
        n=[seg(q,a,a+.28) for a in(.95,1.35,1.75)];k=sum(v>0 for v in n);xs=(290,540,790);act=min(2,max(0,k-1)) if k else 0;R=xs[act] if q<2.15 else 640
        cx=mix(xs[max(0,act-1)],xs[act],dx(n[act])) if k else 380
        with en(cv,540,860+3*sin(q*3),1.38):
            mx=(cx-540)/1.38;my=205-60*sin(pi*n[act]) if k and q<2.1 else 150
            L=dict(c=1,li='#ffdf9a',la=5) ;mamie_corps(cv,bas=330,mg=((mx,my) if mx<0 else (-100,160)),md=((mx,my) if mx>=0 else (100,160)))
            with en(cv,0,0,1,3*sin(q*2)):mamie_tete(cv,(cx-540)/500,((cx-540)/400,.75),sm=.8,cl=1 if .5<q<.6 else 0)
        nap(cv,130,950,1210)
        for i,v in enumerate(n):
            if v>0:b=1-ex(v);tasse(cv,xs[i],1296-90*(1-v)**2,1.45*(1+.12*sin(v*pi)),*TA[i],t=t,g=i*.3,vap=v>=1)
        lampe(cv,300,330,1)
        with lumiere(cv,'#6a5a78'):cv.drawRect(GR,rad(300,420,1250,'#ffc070',.95));cv.drawRect(GR,rad(420,1100,700,'#ffdf9c',.55));cv.drawRect(GR,rad(820,620,300,'#7aa8e0',.4))
        halo(cv,300,340,420,'#ffb050',.45)
def viens(cv,t,q,d):
    with vue(cv,540,1000,1.0+.035*t):
        with couche(cv,flou=9):cuisine(cv,q);lampe(cv,120,300,1.2)
        tend=ex(seg(q,.2,.8))
        with en(cv,560,1130+5*sin(q*3),2.35,-3*tend):
            mamie_corps(cv,bas=360,mg=(-90-110*tend,150-70*tend),md=None);mamie_tete(cv,-.65,(-.55,.15),sm=.95,o=.32*abs(sin(q*9))*(q<1.6),cl=1 if 1.55<q<1.7 else 0)
        with lumiere(cv,'#80687c'):cv.drawRect(GR,rad(150,450,1400,'#ffc67c',1.));cv.drawRect(GR,rad(420,900,800,'#ffdca0',.4))
        halo(cv,120,330,520,'#ffb050',.4)
def cri(cv,t,q,d):
    k=q>1.05;s=q-1.05 if k else q;a=(26 if k else 12)*math.exp(-s*4);z=1.05+.05*t+(.22*ex(seg(s,0,.12)) if k else 0)
    with vue(cv,540+a*sin(q*97),1000+a*sin(q*71),z,1,(3 if k else -3)+a*.06*sin(q*53)):
        cv.drawRect(GR,pt('#7a1f2e' if k else '#26505c'))
        for i in range(26):
            an=i/26*2*pi+.05*sin(int(q*12)*3+i);w=.05+.05*h(i,int(q*12));cv.drawPath(poly([(540+cos(an)*330,860+sin(an)*330),(540+cos(an-w)*1900,860+sin(an-w)*1900),(540+cos(an+w)*1900,860+sin(an+w)*1900)]),pt('#c8402e' if k else '#377680',.85))
        L=dict(c=-1,li='#9ff0ff' if not k else '#ffd58a',la=6);o=(.95+.12*sin(q*40)) if k else .55+.2*sin(q*34)
        with en(cv,540,1130,2.9 if not k else 2.75):
            mina_corps(cv,mg=(-150,60) if k else (-120,140),md=(150,60) if k else (120,140),L=L);mina_tete(cv,.7 if not k else 0,(.6,-.1) if not k else (0,0),o=o,sour=1,larme=k and .5+.4*sin(q*7),L=L,joue=.9 if k else .6)
        with lumiere(cv,'#8a7a90'):cv.drawRect(GR,rad(540,860,1100,'#ffe0b8',.9))
def nuit(cv,t,q,d):
    s=t/d
    with vue(cv,540,1130,1.08+.03*t):
        entree(cv,q,1,1,1);chaise(cv,540,1470,1.35,-5)
        L=dict(c=-1,li='#a8d8ff',la=6);cl=.0 if q<1.7 else seg(q,1.7,2.1)*.55+.25*sin(q*3)
        with en(cv,560,1500+5*sin(q*1.7),1.45,4+3*sin(q*1.1)):
            mina_corps(cv,mg=(-95,-10),md=(80,10),L=L,bas=230);mina_tete(cv,-.3,(-.2,.1+.4*s),cl=max(0,cl),haut_=0,sm=-.3,L=L) if 0 else mina_tete(cv,-.3,(-.2,.1+.4*s),cl=max(0,cl),sm=-.3,L=L)
        x=mix(-500,900,dx(s));f=poly([(x,300),(x+330,260),(x+430,1100),(x+90,1140)])
        with lumiere(cv,'#2c3a66'):
            rais(cv,.9);cv.drawRect(GR,rad(540,1390,560,'#58b8d0',.75))
            for i in range(2):
                for j in range(2):A=lambda u,v:(x+170*u+45*v+i*8,300-20*u+400*v);cv.drawPath(poly([A(i,j),A(i+.9,j),A(i+.9,j+.92),A(i,j+.92)]),pt(mel('#9fc4ff','#ffc890',dx(seg(s,.72,1))),.75,5))
            cv.drawRect(GR,rad(560,1300,430,'#ffd0a0',.45))
        halo(cv,540,1390,420,'#4ac8e8',.26)
    # horloge qui file
    with en(cv,850,400,1.15):
        cv.drawPath(cer(6,10,132),pt('#05081a',.5,14));pi_(cv,cer(0,0,130),'#c98238',(-20,14,'#6d3426'),(-5,-5,'#ffe0a0'));cv.drawPath(cer(0,0,106),pt('#f7ecd2'))
        for i in range(12):a=i*pi/6;trait(cv,[(cos(a)*84,sin(a)*84),(cos(a)*96,sin(a)*96)],'#2a1a2a',7 if i%3==0 else 4)
        hh=mix(11,19,dx(s));m=hh*2*pi;a=hh/12*2*pi;trait(cv,[(0,0),(sin(a)*52,-cos(a)*52)],'#2a1a2a',12);trait(cv,[(0,0),(sin(m)*80,-cos(m)*80)],'#2a1a2a',7);cv.drawPath(cer(0,0,9),pt('#e2542b'))
def matin(cv,t,q,d):
    j=abs(sin(q*7.5))*(q>.25);y=1360-120*j
    with vue(cv,540,1100,1.06+.03*t):
        entree(cv,q,0,0);chaise(cv,250,1560,1.2,-3)
        cv.drawPath(cer(580,1790,190-50*j,28),pt('#2a1020',.4,12))
        with en(cv,580,y,1.7,4*sin(q*7.5),1,1+.04*j):mina_corps(cv,mg=(-172,-120-40*j),md=(172,-120-40*j),cg=(-128,10),cd=(128,10));mina_tete(cv,0,cl=1 if q>.3 else 0,o=.7,sm=1)
        with lumiere(cv,'#b890a0'):cv.drawRect(GR,rad(120,500,1700,'#ffd080',1.))
    for i in range(3):cv.drawPath(poly([(-200+i*170,-50),(-60+i*170,-50),(560+i*260,1950),(260+i*260,1950)]),skia.Paint(deg(0,0,500,1700,[('#ffe6a0',.34),('#ffc060',0)])))
def vide(cv,t,q,d):
    with vue(cv,540,1100-10*t,1.12+.03*t):
        papier(cv,'#4b6f80','#3a5a70',y1=1200);lambris(cv,1360,'#5d4a5a','#35283e',250);parquet(cv,1360,'#8a5a4a','#45283a')
        cadre(cv,170,420,250,300,lambda:(cv.drawRect(GR,pt('#e8c890')),cv.save(),cv.translate(270,690),cv.scale(.62,.62),mamie_corps(cv,mg=None,md=None),mamie_tete(cv,.1,sm=.9),cv.restore(),cv.save(),cv.translate(365,715),cv.scale(.45,.45),mina_corps(cv,mg=None,md=None),mina_tete(cv,-.1,sm=.9),cv.restore()))
        trait(cv,[(880,760),(880,1500)],'#2a1a28',14);pi_(cv,bl([(790,1500),(970,1500),(960,1520),(800,1520)]),'#2a1a28')
        cv.drawPath(cer(540,1640,330,40),pt('#140a1c',.6,18));F,FO='#a84a4a','#5a2338';L=(-6,-5,'#ffb890')
        pi_(cv,bl([(330,1000),(360,800),(460,730),(620,730),(720,800),(750,1000),(740,1420),(340,1420)]),F,(-60,20,FO),L,16)
        trait(cv,[(380,1250),(385,980),(420,840),(540,790),(660,840)],FO,6,.5,3)
        pi_(cv,bl([(350,1300),(730,1300),(760,1400),(740,1470),(340,1470),(320,1400)]),mel(F,'#ffffff',.08),(0,40,FO),L);pi_(cv,bo(330,1450,420,130,20),F,(0,50,FO),None)
        for s in(-1,1):x=540+s*250;pi_(cv,bl([(x-66,1160),(x-30,1110),(x+30,1110),(x+66,1160),(x+58,1580),(x-58,1580)]),F,(-34,24,FO),L);pi_(cv,bo(x-18,1575,36,60,6),'#3a2028')
        pi_(cv,bl([(560,716),(660,722),(738,800),(800,960),(862,1120),(850,1330),(790,1345),(742,1300),(700,1100),(640,930),(570,820)]),LAINE,(-34,30,LAINEO),(-6,-4,'#ffc0d0'),10)
        for i in range(5):trait(cv,[(590+i*34,850+i*88),(680+i*28,820+i*86),(745+i*24,815+i*90)],LAINEO,5,.5)
        for s in(-1,1):cv.drawPath(cer(540+s*42,1318,34,24),pt('#fff6d8',.25));cv.drawPath(cer(540+s*42,1318,34,24),pt('#2a1428',1,0,6))
        trait(cv,[(532,1314),(548,1314)],'#2a1428',6);trait(cv,[(464,1314),(440,1290)],'#2a1428',5);trait(cv,[(616,1314),(640,1290)],'#2a1428',5)
        pi_(cv,poly([(800,780),(960,780),(925,610),(835,610)]),'#d8b888',(-50,0,'#8a5a50'))
        al=.0
        with lumiere(cv,'#3a4a78'):
            cv.drawRect(GR,rad(540,1150,620,'#9fb8ea',.85))
            cv.drawPath(poly([(-100,200),(260,60),(980,1700),(250,1800)]),pt('#8fb0f0',.45,30))
    neige(cv,t*.25,24,.45,.35)
def previent(cv,t,q,d):
    cv.drawRect(GR,deg(0,0,0,1920,['#3a4a68','#1a1c34']))
    with vue(cv,540,960,1+.035*t,1,1.5-.7*t):
        with en(cv,540,820+6*sin(q*1.4),1.12,2*sin(q*.8)):dame_visage(cv,1,1.0,(-.1+.3*seg(q,1.9,2.2),.42-.42*dx(seg(q,1.9,2.2))),q,1,cl=1 if 1.78<q<1.95 else 0,pu=.66)
    with lumiere(cv,'#6a6488'):cv.drawRect(GR,rad(260,640,1100,'#ffd8a8',.85));cv.drawRect(GR,rad(980,900,700,'#7fd0e8',.5))
    halo(cv,150,560,700,'#ffb060',.16)
def fenetres(cv,t,q,d):
    with vue(cv,540,1120-90*t,1.42-.05*t):immeuble(cv,q,lambda k,u:ex(seg(u,.05+.09*((k*7)%15),.35+.09*((k*7)%15))) if k!=7 else ex(seg(u,1.45,1.8)))
    with lumiere(cv,'#7a88b0'):cv.drawRect(GR,rad(540,960,1000,'#ffd08a',.75))
    neige(cv,t+20)
def seule(cv,t,q,d):
    with vue(cv,540,1000-14*t,1.18-.03*t):
        with vue(cv,540,960,1,1):
            entree(cv,q,1,1,.9);chaise(cv,540,1395,.95,-5)
            L=dict(c=1,li='#9ff0ff',la=7)
            with en(cv,575,1330,.95,2*sin(q*1.3)):mina_corps(cv,mg=(-80,30),md=(80,30),dos=1,L=L);mina_dos(cv,L)
            with lumiere(cv,'#33446e'):rais(cv,.8);cv.drawRect(GR,rad(540,1390,620,'#58b8d0',.8));cv.drawRect(GR,rad(420,1800,1100,'#ffa850',.9))
            halo(cv,540,1390,360,'#4ac8e8',.3)
        with vue(cv,540,960,1.02+.012*t):
            nap(cv,230,1010,1580)
            with en(cv,205,1410+4*sin(q*1.5),1.45,-3+1.2*sin(q*1.2)):L=dict(c=1,li='#ffcf80',la=8);mamie_corps(cv,bas=420,mg=(-150,250),md=(190,190),dos=1,L=L);mamie_dos(cv,L)
            for i,x in enumerate((560,760,940)):tasse(cv,x,1680-(i==1)*46,1.12,*TA[(1,0,2)[i]],t=t,g=i*.3)
            lampe(cv,700,210,1.05);halo(cv,700,230,520,'#ffb050',.40);halo(cv,740,1600,420,'#ffb860',.22)
def dame_assise(cv,q):
    """face, assise, tasse dans les mains ; origine au cou"""
    L=(-6,-3,'#ffc890')
    cv.drawPath(bl([(-112,-60),(-130,-180),(-80,-262),(0,-286),(80,-262),(130,-180),(112,-60),(130,200),(-130,200)]),pt(CHEV))
    pi_(cv,bl([(-70,0),(70,0),(120,120),(150,330),(230,470),(210,700),(-210,700),(-230,470),(-150,330),(-120,120)]),ROBE,(60,20,ROBEO),L,14)
    for i in range(-3,4):trait(cv,[(i*26,220),(i*40,440),(i*50,690)],ROBEO,6,.4,2)
    f=bl([(-76,-150),(-80,-90),(-56,-24),(0,14),(56,-24),(80,-90),(76,-150),(40,-206),(-40,-206)]);pi_(cv,f,'#ecdcd4',(28,14,'#a99aae'),None,8)
    for s in(-1,1):
        cv.drawPath(cer(s*38,-88,30,26),pt('#8a7f98',.45,8));trait(cv,[(s*38-22,-92),(s*38,-78),(s*38+22,-92)],'#1a2438',6);trait(cv,[(s*60,-128),(s*38,-136),(s*18,-130)],'#1a2438',5);cv.drawPath(cer(s*48,-50,16,10),pt('#e08078',.5,6))
    trait(cv,[(-3,-60),(-6,-46),(4,-44)],'#a07a80',4);trait(cv,[(-18,-22),(0,-13),(18,-22)],'#a04a58',6)
    for s in(-1,1):
        for i in range(5):w=5*sin(q*1.3+i+s);pi_(cv,tube([(s*(4+10*i),-276+i*4),(s*(70+8*i),-180),(s*(88+9*i)+w*.4,20),(s*(86+16*i)+w,480+30*(i%2))],14,4,rm=19),CHEV,None,(-3,0,mel(CHEV,'#ffb070',.18+.3*(i%2))))
        pi_(cv,tube([(s*96,90),(s*140,250),(s*34,300)],26,17,rm=22),ROBE,(14,10,ROBEO),L);main(cv,s*40,296,18,PALE,PALEO,0 if s<0 else 180)
    tasse(cv,0,330,.85,*TA[2],vap=0)
def fin(cv,t,q,d):
    with vue(cv,540,1010-8*t,1.0+.03*t):
        papier(cv,'#4a6f78','#365862',y1=1500);applique(cv,110,640,1);applique(cv,970,640,1);porte(cv,540,1120,470,900,'5',c='#ffcf7a',o='#ff9a4a')
        cv.drawRect(skia.Rect.MakeXYWH(305,220,470,900),deg(0,220,0,1120,['#ffe9a8','#ffb45a']))
        for i in range(8):
            y=1110+i*120;w=0;pi_(cv,bo(-300,y,1700,64,4),mel('#a8683f','#4a2a38',i/9),(0,20,'#5a302e'),(0,-6,'#ffd08a'));cv.drawRect(skia.Rect.MakeLTRB(-300,y+60,1400,y+124),pt(mel('#6d3d30','#2a1828',i/9)));cv.drawRect(skia.Rect.MakeLTRB(-300,y+60,1400,y+80),pt('#1a0d18',.5,6))
        cv.drawPath(bl([(320,1110),(760,1110),(900,2000),(180,2000)]),pt('#a8323a'));[trait(cv,[(320-i*17,1150+i*120),(760+i*17,1150+i*120)],'#5a1a2a',16,.5,6) for i in range(8)]
        ap=dx(seg(q,2.0,2.9))
        cv.drawPath(cer(390,1720,240,36),pt('#12060f',.5,16));cv.drawPath(cer(790,1700,170,30),pt('#12060f',.5,16))
        with en(cv,350,960+4*sin(q*1.4),1.08,1.5+1.5*ap):dame_assise(cv,q)
        with en(cv,815-30*ap,1330+4*sin(q*1.8),1.18,-5*ap):
            for s in(-1,1):pi_(cv,tube([(s*30,190),(s*44,240),(s*40,320)],24,17),PEAU,(8,0,PEAUO),(-4,0,'#ffd58a'));pi_(cv,bl([(s*40-22,306),(s*40+22,306),(s*52+20,342),(s*36-26,344)]),'#38aaa0',(9,8,'#1d5d66'))
            mina_corps(cv,bas=180,jambes=0,mg=(-26,120),md=(26,120),cg=(-76,110),cd=(76,110));tasse(cv,0,146,.72,*TA[0],vap=0);mina_tete(cv,-.35*ap,(-.5*ap,.35-.3*ap),cl=1 if 1.8<q<1.95 or q>3.6 else 0,sm=.55)
        tasse(cv,632,1596,1.15,*TA[1],t=t)
        with lumiere(cv,'#5a5078'):cv.drawRect(GR,rad(540,700,1250,'#ffc880',1.));cv.drawRect(GR,rad(560,1400,700,'#ffd8a0',.6))
        for i in range(3):halo(cv,(110,970,540)[i],(610,610,640)[i],(300,300,700)[i],'#ffb050',(.4,.4,.34)[i])
SC=dict(pleure=pleure,tourne=tourne,facade=facade,dessous=dessous,deux=deux,chaise=chaiseP,tasses=tasses,viens=viens,cri=cri,nuit=nuit,matin=matin,vide=vide,previent=previent,fenetres=fenetres,seule=seule,fin=fin)
# ================= sous-titres
def texte(cv,nom,s,subs):
    k=max((i for i,(a,_) in enumerate(subs) if s>=a),default=-1)
    if k<0:return
    a,t=subs[k];gros=nom=='cri';f=skia.Font(PO7,118 if gros else 80);f.setSubpixel(True);y=SUR.get(nom,1560);base=COUL.get(nom,'#fff8e8');acc=0;M=[]
    for w in t.split(' '):
        if w.startswith('*'):acc=1
        u=w.replace('*','');M.append((u,MOT.get(u,OR) if acc else base,f.measureText(u)))
        if w.endswith('*'):acc=0
    e=f.measureText(' ');L=[[]]
    tot=sum(m[2]+e for m in M)-e
    if tot>900:
        r=0;c=min(range(1,len(M)),key=lambda c:abs(sum(m[2]+e for m in M[:c])-tot/2));L=[M[:c],M[c:]]
    else:L=[M]
    p=dep(min(1,(s-a)/.16),2.2);z=mix(.82,1,p);n=0
    with en(cv,540,y,z,(-3+1.5*sin(int(s*12)*9)) if gros else 0):
        for j,l in enumerate(L):
            x=-(sum(m[2]+e for m in l)-e)/2;yy_=(j-(len(L)-1)/2)*(130 if gros else 96)
            for u,c,w in l:
                b=skia.TextBlob.MakeFromString(u,f);cv.drawTextBlob(b,x,yy_+8,pt('#05060f',.75,12,26));cv.drawTextBlob(b,x,yy_+3,pt('#12101f',1,0,15));cv.drawTextBlob(b,x,yy_,pt(c));x+=w+e
FL={'tourne':.0,'matin':.75,'cri':.4}
def image(f):
    t=f/FPS;i=max(k for k in range(len(PL)) if T0[k]<=t+1e-6);n,d,sub=PL[i];s=t-T0[i];s_=skia.Surface.MakeRaster(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType));cv=s_.getCanvas();cv.clear(K('#000000'));SC[n](cv,s,math.floor(s*12+1e-6)/12,d)
    fo=1-.9*seg(t,T-.45,T-.04)
    if n=='vide':fo*=dx(seg(s,0,.7))
    a=finition(s_.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy(),f,FL.get(n,0)*math.exp(-s*9),fo)
    b=np.dstack([a,np.full((H,W),255,np.uint8)]).copy(order='C');q=skia.Surface(b,colorType=skia.kBGRA_8888_ColorType) if 0 else skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),b,W*4)
    texte(q.getCanvas(),n,s,sub);q.flushAndSubmit() if hasattr(q,'flushAndSubmit') else None;return b[...,:3]
def main_():
    cv2.setNumThreads(1);o=sys.argv[1]
    if o.endswith('.json'):json.dump(dict(fps=FPS,images=round(T*FPS),plans=[dict(nom=n,dur=d,f0=round(a*FPS),f1=round((a+d)*FPS),son=SON[n]) for (n,d,_),a in zip(PL,T0)]),open(o,'w'),indent=1)
    elif o.endswith('.mp4'):
        a,b=[int(v) for v in sys.argv[2].split(',')] if len(sys.argv)>2 else (0,round(T*FPS))
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','13','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(image(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
    else:
        t=[float(v) for v in sys.argv[2].split(',')];I=[image(round(v*FPS)) for v in t]
        if len(I)>1:
            w=int(sys.argv[3]) if len(sys.argv)>3 else 360;I=[cv2.resize(i,(w,w*16//9),interpolation=cv2.INTER_AREA) for i in I];c=min(6,len(I));I+=[I[0]*0]*(-len(I)%c);I=[np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)])]
        cv2.imwrite(o,I[0])
if __name__=='__main__':main_()
