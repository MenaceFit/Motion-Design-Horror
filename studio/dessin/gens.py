"""Mina, Mamie, la dame. Origine a la base du cou ; la tete monte vers les y negatifs. L = eclairage (cote de la lumiere, lisere)."""
from encre import *
PEAU,PEAUO='#f2c6a0','#c98a76';ROUX,ROUXO='#e2542b','#8f2a2b';PYJ,PYJO='#f3dfb4','#c49a78';NOIR='#141626'
PALE,PALEO='#dfeceb','#8fb0bf';CHEV,CHEVO='#10131f','#05060c';ROBE,ROBEO='#b9d0d3','#5d8092'
LN=dict(c=-1,li='#ffd58a',la=5)            # lumiere a gauche, ambre
def oeil(cv,x,y,rx,ry,lk=(0,0),cl=0,ir=NOIR,pu=.46,haut=.0,tr=NOIR,blanc='#fffaf0'):
    """cl 0 ouvert, 1 ferme ; haut : paupiere abaissee"""
    if cl>.85:trait(cv,[(x-rx,y+2),(x,y+ry*.34),(x+rx,y+2)],tr,rx*.2);return
    o=cer(x,y,rx,ry*(1-cl));cv.drawPath(o,pt(blanc));cv.save();cv.clipPath(o,skia.ClipOp.kIntersect,True)
    cv.drawPath(cer(x,y-ry*1.05,rx*1.2,ry*.5),pt('#b9a7b8',.55,4));r=rx*pu*1.25;px,py=x+lk[0]*(rx-r*.7),y+lk[1]*(ry-r*.7);cv.drawPath(cer(px,py,r),pt(ir));cv.drawPath(cer(px-r*.34,py-r*.38,r*.33),pt('#ffffff'));cv.drawPath(cer(px+r*.35,py+r*.4,r*.16),pt('#ffffff',.8))
    if haut:cv.drawRect(skia.Rect.MakeLTRB(x-rx-3,y-ry-3,x+rx+3,y-ry+2*ry*haut),pt(PEAUO))
    cv.restore();yh=y-ry*(1-cl)+2*ry*haut;k=ry*(1-cl);trait(cv,[(x-rx*1.02,yh+3),(x,yh-1),(x+rx*1.02,yh+3)] if haut else [(x+q*rx*1.02,y-m*k) for q,m in((-1,.12),(-.74,.68),(-.3,.96),(.3,.96),(.74,.68),(1,.12))],tr,rx*.19)
def bouche(cv,x,y,l,o,sm,dents=1,c='#6b1524'):
    """o ouverture, sm sourire (-1..1)"""
    if o<.06:trait(cv,[(x-l,y-sm*l*.38),(x,y+sm*l*.3),(x+l,y-sm*l*.38)],'#6a2a2e',l*.2);return
    p=bl([(x-l,y-sm*l*.3),(x-l*.5,y-l*.42-o*l*.35),(x+l*.5,y-l*.42-o*l*.35),(x+l,y-sm*l*.3),(x+l*.7,y+o*l*1.15),(x,y+o*l*1.5),(x-l*.7,y+o*l*1.15)]);cv.drawPath(p,pt(c));cv.save();cv.clipPath(p,skia.ClipOp.kIntersect,True)
    cv.drawPath(cer(x,y+o*l*1.55,l*.62,l*.55*o+4),pt('#d8574f'));dents and cv.drawPath(bo(x-l*.62,y-l*.6-o*l*.3,l*1.24,l*.38,l*.1),pt('#fff6e6'));cv.restore()
def main(cv,x,y,r,c=PEAU,co=PEAUO,a=0,li=None):
    with en(cv,x,y,1,a):
        for i in range(3):cv.drawPath(tube([(r*.2,(i-1)*r*.55),(r*1.25,(i-1)*r*.62)],r*.36,r*.3),pt(mel(c,co,.18*i)))
        pi_(cv,cer(0,0,r),c,(-r*.3,r*.35,co),li,4)
def mina_tete(cv,tour=0,lk=(0,0),cl=0,o=0,sm=0,sour=0,larme=0,L=LN,joue=.55,t=0):
    c=L['c'];O=lambda k:(-c*k,k*.55);li=(c*L['la'],-3,L['li']);d=tour*22
    pi_(cv,bl([(-122,-60),(-134,-135),(-88,-222),(0,-246),(88,-222),(134,-135),(122,-60),(130,0),(96,34),(52,20),(-52,20),(-96,34),(-130,0)]),ROUX,(*O(46),ROUXO),li,9)
    f=bl([(-90,-120),(-88,-55),(-52,-8),(0,6),(52,-8),(88,-55),(90,-120),(60,-180),(-60,-180)]);pi_(cv,f,PEAU,(*O(26),PEAUO),None,8)
    cv.save();cv.clipPath(f,skia.ClipOp.kIntersect,True);cv.drawPath(cer(0,-172,110,52),pt(PEAUO,.6,8))
    for s in(-1,1):cv.drawPath(cer(s*56+d,-45,22,15),pt('#e8604c',joue,8))
    cv.restore()
    for s in(-1,1):oeil(cv,s*39+d,-82,27*(1-.16*max(0,s*tour)),33,lk,cl)
    for s in(-1,1):trait(cv,[(s*64+d,-130+8*max(0,-sour)-6*sour*0),(s*40+d,-139+4*sour),(s*18+d,-134+16*sour)],ROUXO,8)
    trait(cv,[(d*1.4-5,-50),(d*1.4+2,-45),(d*1.4+8,-50)],'#b8695a',5);bouche(cv,d*1.15,-24,22+8*o,o,sm)
    for i in range(5):
        x=(-46,-30,-38,34,46)[i]*.9+d;y=(-60,-56,-50,-58,-52)[i];cv.drawPath(cer(x,y,2.6),pt('#b8604a',.7))
    fr=bl([(-104,-88,1),(-112,-150),(-70,-222),(0,-238),(70,-222),(112,-150),(104,-88,1),(80,-128,1),(62,-112,1),(34,-134,1),(10,-114,1),(-18,-136,1),(-44,-113,1),(-70,-132,1)]);pi_(cv,fr,ROUX,(*O(30),ROUXO),li,8)
    for q in((-60,-190,-52,-140),(-20,-212,-16,-146),(26,-212,30,-144),(66,-188,66,-128)):trait(cv,[(q[0],q[1]),((q[0]+q[2])/2-3,(q[1]+q[3])/2),(q[2],q[3])],ROUXO,4,.7)
    cv.drawPath(bl([(-74,-196),(-30,-222),(26,-224),(30,-214),(-28,-208),(-68,-182)]),pt('#ff9a5a',.75,2))
    with en(cv,66,-206,1,28):cv.drawPath(bl([(0,0),(-34,-20),(-34,20)]),pt('#2f8f8a'));cv.drawPath(bl([(0,0),(34,-20),(34,20)]),pt('#38aaa0'));cv.drawPath(cer(0,0,9),pt('#1f6663'))
    if larme:
        for s in(-1,1):goutte(cv,s*46+d,-44+larme*34,1.05)
def mina_dos(cv,L=LN):
    c=L['c'];li=(c*L['la'],-3,L['li']);pi_(cv,bl([(-122,-60),(-134,-135),(-88,-222),(0,-246),(88,-222),(134,-135),(122,-60),(130,0),(92,36,1),(52,14),(20,34,1),(-14,14),(-50,34,1),(-86,14),(-130,4)]),ROUX,(-c*46,24,ROUXO),li,9)
    for i in range(-3,4):trait(cv,[(i*14,-236),(i*32,-120),(i*31,4)],ROUXO,4,.55)
def mina_corps(cv,bas=250,L=LN,mg=(-70,130),md=(70,130),cg=None,cd=None,dos=0,jambes=1,r=0):
    c=L['c'];li=(c*L['la'],-2,L['li']);O=(-c*24,14,PYJO)
    if jambes:
        for s in(-1,1):pi_(cv,tube([(s*30,bas-30),(s*32,bas+62)],19,16),PEAU,(-c*9,0,PEAUO),li);pi_(cv,bl([(s*32-20,bas+52),(s*32+20,bas+52),(s*(34)+s*22+20,bas+86),(s*32-24,bas+88)]),'#38aaa0',(-c*9,8,'#1d5d66'))
    b=bl([(-46,2),(46,2),(66,60),(92,bas-10),(80,bas+14),(0,bas+22),(-80,bas+14),(-92,bas-10),(-66,60)]);pi_(cv,b,PYJ,O,li,9)
    cv.save();cv.clipPath(b,skia.ClipOp.kIntersect,True)
    for i in range(9):
        for j in range(-3,4):cv.drawPath(cer(j*36+(i%2)*18,26+i*34,5.5),pt('#e2542b',.75))
    cv.restore()
    if not dos:
        for s in(-1,1):cv.drawPath(bl([(0,8),(s*44,2),(s*36,40),(s*8,34)]),pt('#fff0cc'))
    for s,m,co in((-1,mg,cg),(1,md,cd)):
        if m is None:continue
        co=co or ((s*62+m[0])/2+s*24,(34+m[1])/2+14);pi_(cv,tube([(s*46,30),co,m],25,20,rm=25),PYJ,(-c*12,10,PYJO),li,6);main(cv,m[0],m[1],19,a=math.degrees(math.atan2(m[1]-co[1],m[0]-co[0])))
LAINE,LAINEO='#8d4a78','#4a2450';BLA,BLAO='#f4ead9','#b7a3b0'
def mamie_tete(cv,tour=0,lk=(0,0),cl=0,o=0,sm=.6,L=LN):
    c=L['c'];li=(c*L['la'],-3,L['li']);O=lambda k:(-c*k,k*.5);d=tour*20
    pi_(cv,cer(10,-246,48,42),BLA,(*O(20),BLAO),li)
    for i in range(3):trait(cv,[(-24+i*8,-262+i*16),(10,-276+i*20),(42-i*4,-256+i*14)],BLAO,4,.8)
    pi_(cv,bl([(-112,-80),(-116,-150),(-64,-216),(0,-226),(64,-216),(116,-150),(112,-80),(80,-40),(-80,-40)]),BLA,(*O(30),BLAO),li)
    f=bl([(-88,-130),(-94,-60),(-62,-10),(0,10),(62,-10),(94,-60),(88,-130),(46,-168),(-46,-168)]);pi_(cv,f,'#efbf9f',(*O(28),'#bd7f78'),None,8)
    for s in(-1,1):cv.drawPath(cer(s*58+d,-46,24,16),pt('#e0594f',.45,8))
    for s in(-1,1):
        oeil(cv,s*39+d,-84,21,23,lk,cl);trait(cv,[(s*60+d,-44),(s*48+d,-28)],'#b9776a',4,.8);trait(cv,[(s*68+d,-96),(s*78+d,-100)],'#b9776a',4,.7);trait(cv,[(s*62+d,-128),(s*42+d,-136),(s*22+d,-130)],BLA,10)
        cv.drawPath(cer(s*41+d,-82,34,33),pt('#fff6d8',.13));cv.drawPath(cer(s*41+d,-82,34,33),pt('#3b2236',1,0,6));cv.drawPath(tube([(s*41+d-18,-96),(s*41+d-8,-106)],3,3),pt('#ffffff',.8))
    trait(cv,[(d-8,-88),(d,-93),(d+8,-88)],'#3b2236',6);cv.drawPath(cer(d*1.4,-54,14,11),pt('#e39a80'));cv.drawPath(cer(d*1.4-4,-58,4),pt('#ffe0c4',.9))
    trait(cv,[(d-34,-30),(d-30,-20)],'#b9776a',4,.8);trait(cv,[(d+34,-30),(d+30,-20)],'#b9776a',4,.8);bouche(cv,d*1.1,-20,22,o,sm)
    fr=bl([(-100,-104,1),(-108,-160),(-56,-216),(4,-224),(60,-214),(108,-160),(100,-104,1),(70,-146),(16,-172,1),(-40,-158)]);pi_(cv,fr,BLA,(*O(22),BLAO),li)
    for q in((-70,-190,-84,-130),(-30,-210,-50,-160),(40,-208,56,-156),(74,-186,86,-130)):trait(cv,[(q[0],q[1]),(q[2],q[3])],BLAO,4,.7)
def mamie_dos(cv,L=LN):
    c=L['c'];li=(c*L['la'],-3,L['li']);pi_(cv,bl([(-112,-80),(-116,-150),(-64,-216),(0,-226),(64,-216),(116,-150),(112,-80),(74,-12),(0,2),(-74,-12)]),BLA,(-c*34,18,BLAO),li);pi_(cv,cer(0,-190,62,54),BLA,(-c*26,20,BLAO),li)
    for i in range(4):trait(cv,[(-44+i*6,-206+i*13),(0,-226+i*22),(44-i*6,-206+i*13)],BLAO,5,.8)
    for i in range(-3,4):trait(cv,[(i*28,-120),(i*20,-30)],BLAO,4,.6)
def mamie_corps(cv,bas=300,mg=(-110,150),md=(110,150),L=LN,dos=0):
    c=L['c'];li=(c*L['la'],-3,L['li']);b=bl([(-60,-4),(60,-4),(122,56),(140,bas-20),(120,bas+30),(-120,bas+30),(-140,bas-20),(-122,56)]);pi_(cv,b,LAINE,(-c*34,16,LAINEO),li,10)
    cv.save();cv.clipPath(b,skia.ClipOp.kIntersect,True)
    for i in range(12):trait(cv,[(-160,20+i*30),(0,44+i*30),(160,20+i*30)],LAINEO,5,.45)
    cv.restore()
    if not dos:cv.drawPath(bl([(-46,-4),(46,-4),(14,60),(0,84,1),(-14,60)]),pt('#e9d8c4'));[cv.drawPath(cer(0,110+i*52,8),pt('#f0c25a')) for i in range(4)]
    for s,m in((-1,mg),(1,md)):
        if m is None:continue
        q=((s*130+m[0])/2+s*26,(60+m[1])/2+26);pi_(cv,tube([(s*96,54),q,m],36,24,rm=34),LAINE,(-c*16,12,LAINEO),li);main(cv,m[0],m[1],23,'#efbf9f','#bd7f78',math.degrees(math.atan2(m[1]-q[1],m[0]-q[0])))
# --- la dame
def meches(cv,P,sg,t,c=CHEV,li='#5fa8bd',amp=10):
    """rideau : liste de (x0,y0,x1,y1,rayon)"""
    for i,(a,b,u,v,r) in enumerate(P):
        w=amp*sin(t*1.5+i*1.1+sg);q=tube([(a,b),(mix(a,u,.3)+w*.3,mix(b,v,.35)),(mix(a,u,.8)+w*.8,mix(b,v,.7)),(u+w,v)],r*.75,2,rm=r);pi_(cv,q,CHEV,None,(-4,-1,mel(CHEV,li,.25+.35*h(i,sg))) if i%2 else None)
def dame_visage(cv,ouv=1,ecart=1,lk=(0,0),t=0,doux_=0,cl=0,pu=.5,larme=1,o=0):
    """tres gros plan, origine au centre du visage, demi-largeur 300. ecart : rideau de cheveux ; doux_ 0 monstre .. 1 humaine"""
    cv.drawPath(bl([(-520,-300),(-300,-640),(0,-720),(300,-640),(520,-300),(560,500),(520,1400),(-520,1400),(-560,500)]),pt(CHEV))
    f=bl([(-280,-300),(-296,0),(-250,230),(-130,392),(0,440),(130,392),(250,230),(296,0),(280,-300),(150,-470),(-150,-470)]);pi_(cv,f,mel(PALE,'#f3ddd0',.45*doux_),(80,60,mel(PALEO,'#a98f9f',.6*doux_)),(-10,-4,'#ffffff'),24)
    cv.save();cv.clipPath(f,skia.ClipOp.kIntersect,True);cv.drawPath(cer(0,-420,360,150),pt('#4a6a80',.75,30))
    for s in(-1,1):
        cv.drawPath(cer(s*128,-70,112,104),pt(mel('#2d4960','#8a7f98',doux_),.80-.3*doux_,24))
        if doux_:cv.drawPath(cer(s*175,110,62,40),pt('#e08078',.5*doux_,22))
    cv.restore()
    for s in(-1,1):
        k=1 if doux_ or s>0 else ouv*.0
        x=s*128;ry=(88-10*doux_)*ouv*(1-cl)
        if ry<9:trait(cv,[(x-84,-66),(x-40,-34),(x+40,-34),(x+84,-66)],'#1a2438',12);[trait(cv,[(x+q*40,-36),(x+q*50+q*6,-10)],'#1a2438',7) for q in(-1,0,1)]
        else:
            e=cer(x,-70,86,ry);cv.drawPath(e,pt('#f4fbfa'));cv.save();cv.clipPath(e,skia.ClipOp.kIntersect,True);cv.drawPath(cer(x,-70,88,90),pt('#a9546a',.28,0,16));ix,iy=x+lk[0]*30,-70+lk[1]*24;r=54
            cv.drawPath(cer(ix,iy,r),pt('#1d5a75'));cv.drawPath(cer(ix,iy,r-6),rad(ix,iy+14,r,'#a8f6ff',1));
            for i in range(22):a=i/22*2*pi;trait(cv,[(ix+cos(a)*r*.5,iy+sin(a)*r*.5),(ix+cos(a)*r*.9,iy+sin(a)*r*.9)],'#1d6a86',3,.6)
            cv.drawPath(cer(ix,iy,r*pu),pt('#04060c'));cv.drawPath(cer(ix-20,iy-22,14),pt('#ffffff'));cv.drawPath(cer(ix+20,iy+22,6),pt('#ffffff',.8));cv.drawPath(cer(x,-70-ry,110,34),pt('#203448',.6,10));cv.restore()
            trait(cv,[(x+q*89,-70-m*ry) for q,m in((-1,.05),(-.74,.68),(-.3,.97),(.3,.97),(.74,.68),(1,.05))],'#10182a',15)
            trait(cv,[(x+s*84,-84),(x+s*110,-106)],'#10182a',9)
        trait(cv,[(x+s*88,-190),(x+s*10,-222),(x-s*62,-240)],'#1a2235',13)
        if larme:
            w=t*.55+s*.2;cv.drawPath(tube([(x+s*4,16),(x+s*16,150),(x+s*2,330)],13,8),pt('#c9f4fb',.55,2))
            for i in range(2):u=(w+i*.5)%1;goutte(cv,x+s*(4+12*sin(u*pi)),24+u*300,1.9)
    trait(cv,[(-10,40),(-22,96),(-4,112),(18,106)],mel('#6d8ea0','#a07a80',doux_),8);
    if o:cv.drawPath(bl([(-66,232),(0,214),(66,232),(50,270+90*o),(0,290+110*o),(-50,270+90*o)]),pt('#0a0d18'))
    else:trait(cv,[(-56,250),(0,238),(56,250)],mel('#35566b','#a04a58',doux_),13);cv.drawPath(cer(0,266,30,9),pt(mel('#6d93a3','#d87a80',doux_),.7,5))
    e=ecart
    for s in(-1,1):
        for i in range(8,-1,-1):
            u=i/8;w=14*sin(t*1.5+i*1.1+s);x1,x2,x3=(mix(mix(8,300,u),mix(q0,520,u),e) for q0 in(96,280,350))
            pi_(cv,tube([(s*(6+26*i),-700+i*i*4),(s*x1+w*.2,-390),(s*x2+w*.5,-80),(s*x3+w,420),(s*(x3+30)+w*1.5,1150+60*(i%3))],40,20,rm=54),CHEV,None,(-4,-1,mel(CHEV,'#5fa8bd',.25+.4*h(i,s))) if i%2 else None)
def dame_profil(cv,t,main_=(700,820),pench=0,L='#ffc46a'):
    """debout, courbee en arc vers la droite, le front contre la porte. repere ecran, pieds vers (270,1500)"""
    r=5*sin(t*1.3);b=[(150,1500),(168,1180),(150,900),(176,660),(262,500+r),(400,420+r),(500,430+r),(520,520+r),(440,610),(395,760),(410,960),(452,1210),(540,1500)]
    p=bl(b);pi_(cv,p,ROBE,(-70,20,ROBEO),(9,-5,L),16);cv.save();cv.clipPath(p,skia.ClipOp.kIntersect,True)
    for i in range(7):trait(cv,[(250+i*26,640),(225+i*28,1050),(165+i*58,1520)],ROBEO,9,.55,3)
    cv.drawRect(skia.Rect.MakeLTRB(0,1200,900,1560),deg(0,1200,0,1520,[('#1b3a50',0),('#1b3a50',.85)]));cv.restore()
    for k,(mx,my) in enumerate(((main_[0]-26,main_[1]+150),main_)):
        co=(490+20*k,860+30*(1-k));a=tube([(400,600+r),co,(mx,my)],27,13,rm=17);pi_(cv,a,PALE,(-10,14,PALEO),(4,-4,L))
        for j in range(4):cv.drawPath(tube([(mx-4,my+(j-1.5)*7),(mx+40,my-38+j*17),(mx+60+8*(j%2),my-78+j*30)],8,3.5),pt(mel(PALE,PALEO,.12*j)))
    pi_(cv,bl([(500,400+r),(600,420+r),(646,500+r),(672,560+r),(644,586+r),(640,628+r),(600,668+r),(540,640+r),(500,540+r)]),PALE,(-26,-10,PALEO),(6,-2,L))
    P=[(402+i*15,372+abs(i-5)*7+r,352+i*19-(26 if i<4 else 0),1500+(i*37)%70,34-abs(i-5)) for i in range(11)]
    cv.drawPath(bl([(380,440+r),(440,352+r),(540,336+r),(606,372+r),(590,440+r),(560,560+r),(420,620+r)]),pt(CHEV));meches(cv,P,2,t,amp=12)
    trait(cv,[(520,340+r),(566,348+r),(604,378+r)],L,6,.9)
    trait(cv,[(596,512+r),(614,524+r),(632,514+r)],'#1a2438',7);trait(cv,[(592,478+r),(612,466+r),(632,470+r)],'#1a2438',6);trait(cv,[(604,622+r),(620,612+r),(632,618+r)],'#35566b',6);cv.drawPath(cer(606,560+r,14,10),pt('#d88a94',.5,5))
