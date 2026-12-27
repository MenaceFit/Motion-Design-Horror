"""Personnages en blocs, visage dessine : aplats francs, passepoils d'or, cheveux en masse sculptee. Aucun nez, aucune tache.
Heros3(nom,'coursier'|'horlogere3') ; passant3(g,pose) ; dragon(), cristal(), fleur() : la magie des autres."""
from horloge_ville import *
VT=dict(toon=1,sourc='#4a1c0c',joue=0);VAT=dict(toon=1,sourc='#2a1440',joue=0,cil=1,iris='#19a08a')
OR3=lambda:mat('#f0b52e',.24,met=1);SAT=lambda c,r=.62:mat(c,r,'toile',.9,.14,.05,sheen=.22)
def meches(b,L,C,vox=.034):b.met(sculpte(L,vox,2),C,v=0)
class Heros3(Heros2):
    def chausson(s,m,sem,bout=None):
        def f(b,q):
            b.met(boite(1.02,1.36,.20,.08,3),sem,(0,-.14,.08),v=0);b.met(sculpte([D3(boite(.94,1.0,.46,.18,4),(0,0,.30)),D3(sph(.48,20,(1.03,1.08,.72)),(0,-.38,.24))],.036,3),m,v=0)
            if bout:b.met(sculpte([D3(sph(.485,20,(1.05,.80,.66)),(0,-.60,.21))],.036,3),bout,v=0)
            for k in range(3):y=-.40+k*.13;z=.50+k*.045;b.met(tube([(-.22,y,z-.02),(0,y-.03,z+.03),(.22,y,z-.02)],.032,6),sem,v=0)
        return f
    def _coursier(s,mains):
        """le livreur : blouson cobalt passepoile d'or, echarpe safran, tignasse cuivre, une montre sans aiguilles sur le coeur"""
        T=SAT('#1746c8');T2=SAT('#0d2c86');Cr=SAT('#fff3dc');J=SAT('#ffb21e');Or=OR3();Pa=SAT('#23233a');Bl=mat('#f7f3ea',.35,coat=.3);Ro=mat('#ff5a2a',.45);C=mat('#c8481a',.50,'bois',1.5,.25,.14,spec=.4);Cu=mat('#7a3d1c',.45,coat=.2)
        b=Bati();b.met(net(2.06,1.10,1.92,.15,s.g,.008),T,(0,0,1.07),v=0);b.met(net(2.14,1.18,.30,.09,s.g+1,.004),T2,(0,0,.12),v=0)
        b.met(prisme([(-.62,2.02),(.62,2.02),(.46,.30),(-.46,.30)],.07,.02),T2,(0,-.555,0),(PI/2,0,0),v=0)                         # plastron
        for q in(-1,1):
            b.met(tube([(q*.64,-.60,2.0),(q*.47,-.60,.30)],.034,8),Or,v=0)
            for z in(1.18,.80,.42):b.met(sph(.092,16,(1,.6,1)),Or,(q*.34,-.62,z),v=0)
            b.met(boite(.50,.06,.40,.03,2),T,(q*.80,-.56,.66),v=0,c=.86);b.met(boite(.56,.08,.13,.03,2),T2,(q*.80,-.585,.86),v=0);b.met(tube([(q*.80-.28,-.63,.79),(q*.80+.28,-.63,.79)],.02,6),Or,v=0)
            b.met(boite(.66,.86,.10,.04,3),J,(q*.76,0,2.05),v=0);b.met(tube([(q*1.09,-.42+k*.094,2.04) for k in range(10)],.05,8),Or,v=0)
        b.met(tube(anneau(1.09,.61,.28,44),.035,8,False),Or,v=0)
        for z in(1.18,.80,.42):b.met(tube([(-.34,-.635,z),(0,-.65,z-.05),(.34,-.635,z)],.022,6),Or,v=0)
        for r,z,e in((1.13,1.94,.0),(1.05,2.12,.25)):b.met(tube([(.66*r*math.cos(t),.60*r*math.sin(t)-.02,z+.05*math.sin(2*t+e)) for t in np.linspace(0,2*PI,33)],.215,12,False),J,v=0)       # echarpe
        with b.pousse((-.60,-.70,1.36),(0,.16,0)):b.met(net(.50,.15,1.30,.06,s.g,.02),J,v=0);[b.met(boite(.505,.155,.07,.03,2),Cr,(0,0,z),v=0) for z in(-.38,-.50)]
        with b.pousse((.26,-.76,1.52),(.04,0,-.03)):montre_geo(b,.36,None)                                                       # la montre muette
        b.met(tube([(.26,-.72,2.0),(.24,-.76,1.98)],.03,6),Or,v=0)
        b.met(tube([(1.02,-.52,2.06),(.95,-.70,1.2),(1.1,-.62,.2)],.055,8),Cu,v=0);b.met(tube([(1.02,.54,2.06),(0,.64,1.1),(-1.0,.60,.2)],.055,8),Cu,v=0)
        with b.pousse((-1.26,.05,.02)):b.met(boite(.46,1.14,.86,.10,3),Cu,v=0);b.met(boite(.50,1.18,.42,.09,3),Cu,(0,0,.25),v=0,c=.8);b.met(boite(.06,.22,.22,.03,2),Or,(-.26,-.0,.05),v=0);b.met(boite(.10,.60,.38,.01,1),Cr,(.02,-.1,.52),(.14,0,0),v=0)
        b.fin(s.nom+'_torse',s.corps)
        def ma(b,q):b.met(net(.92,.96,.34,.08,s.g+q,.004),T2,(0,0,-.80),v=0);[b.met(tube(anneau(.47,.49,z,36),.032,8,False),Or,v=0) for z in(-.63,-.97)]
        def ja(b,q):b.met(boite(1.0,1.0,.16,.06,3),Pa,(0,0,-.80),v=0,c=1.3)
        s.membres(T,Pa,mains,ma,ja,s.chausson(Bl,Ro,Ro));b=s.tete(1.40,.20,False);R=random.Random(12);P=[D3(boite(1.46,1.10,.80,.26,4),(0,.15,1.20)),D3(sph(.62,20,(1.15,.95,.62)),(0,.02,1.62))]
        for k,(x0,x1,h,r) in enumerate(((-.58,-.70,.16,.20),(-.36,-.42,.24,.22),(-.12,-.02,.34,.24),(.14,.36,.44,.25),(.40,.80,.42,.24),(.60,1.02,.20,.21))):P.append(meche_((x0,-.40,1.44),(x0*.8+x1*.2,-.74,1.62+h),(x1,-.66,1.46+h*1.2),r))    # la vague
        for k in range(9):x=-.62+k*.155;P.append(meche_((x,-.44,1.50),(x*1.05,-.70,1.42),(x*1.12+.06,-.66,1.20+R.uniform(-.03,.05)),.115))
        for q in(-1,1):
            for k in range(6):P.append(meche_((q*.62,-.34+.17*k,1.42),(q*.84,-.36+.17*k,1.10),(q*.76,-.40+.17*k,.66+R.uniform(-.10,.08)),.17))
        for k in range(8):x=-.6+k*.17;P.append(meche_((x,.52,1.45),(x*1.12,.84,1.0),(x*1.05,.70,.36+R.uniform(-.05,.05)),.19))
        for k in range(12):a=k*2.4;x,y=.46*math.cos(a),.12+.40*math.sin(a);P.append(meche_((x*.6,y*.6,1.72),(x,y,2.02),(x*1.8+.14,y*1.6,2.02+R.uniform(-.06,.12)),.20))
        meches(b,P,C);b.fin(s.nom+'_tete',s.cou);s.face(.73,1.66,-.622);s.cas=vide(s.nom+'cas',s.cou,(.10,-.10,1.98));b=Bati();meches(b,[meche_((0,0,-.1),(.02,-.04,.34),(.42,-.10,.52),.13),meche_((.05,.05,-.1),(-.10,.05,.26),(-.40,.02,.36),.10)],C,.026);b.fin(s.nom+'_cas',s.cas);s.tq_extra=[s.cas]
    def _horlogere3(s,mains):
        """Alma : salopette soleil, deux chignons traverses par deux aiguilles, grosses lunettes d'atelier sur le front"""
        v=s.nom=='A';T=SAT('#ffa400' if not v else '#e8a83a');T2=SAT('#d98a08');Ch=SAT('#fff4e2');Vi=SAT('#7a2fb8');Or=OR3();N=mat('#2b1a3d',.4,coat=.3);Ro=mat('#e8344a',.4);C=mat('#4a2278' if not v else '#f3f0f6',.46,'bois',1.5,.25,.12,spec=.45);Ve=mat('#7fe8dc',.06,coat=1,emit=.25)
        b=Bati();b.met(net(1.96,1.04,1.96,.18,s.g,.008),Ch,(0,0,1.05),v=0);b.met(net(2.04,1.12,1.06,.13,s.g+1,.006),T,(0,0,.50),v=0);b.met(boite(1.30,.10,.92,.08,3),T,(0,-.54,1.30),v=0);b.met(tube([(-.63,-.60,1.72),(.63,-.60,1.72)],.03,6),Or,v=0)
        for q in(-1,1):b.met(tube([(q*.52,-.60,1.62),(q*.60,-.50,2.0),(q*.60,.0,2.10),(q*.58,.52,1.9),(q*.5,.56,1.0)],.10,10),T2,v=0);b.met(cyl(.12,.12,.06,20,.02),Or,(q*.50,-.60,1.60),(PI/2,0,0),v=0);b.met(boite(.52,.07,.44,.04,2),T2,(q*.62,-.57,.42),v=0)
        b.met(boite(.76,.08,.42,.04,2),T2,(0,-.60,1.16),v=0);[b.met(tube([(x,-.66,1.10),(x,-.66,1.10+h)],r,8),m,v=0) for x,h,r,m in((-.22,.46,.05,Ro),(0,.52,.035,Or),(.20,.42,.05,N))]
        for q in(-1,1):b.met(sculpte([D3(sph(.20,14,(1.2,.55,.85)),(q*.21,-.62,1.98))],.03,2),Vi,v=0)
        b.met(sph(.10,12,(1,.7,1)),Vi,(0,-.68,1.98),v=0,c=.8)
        with b.pousse((.62,-.66,1.42)):montre_geo(b,.17,(11,59),.4)
        b.fin(s.nom+'_torse',s.corps)
        def ma(b,q):b.met(boite(.90,.92,.24,.08,3),Vi,(0,0,-.84),v=0);b.met(tube(anneau(.46,.47,-.72,30),.025,6,False),Or,v=0)
        def ja(b,q):b.met(boite(1.0,1.0,.24,.07,3),T2,(0,0,-.74),v=0)
        s.membres(Ch,T,mains,ma,ja,s.chausson(Vi,Ch,Ch));b=s.tete(1.38,.22,False);R=random.Random(5);P=[D3(boite(1.46,1.12,.84,.28,4),(0,.14,1.20))]
        for q in(-1,1):
            P.append(D3(sph(.46,20,(1,.95,.95)),(q*.62,.10,1.92)))
            for k in range(4):P.append(meche_((q*.04,-.52,1.56),(q*(.36+.10*k),-.74,1.50-.02*k),(q*.74,-.62+.05*k,1.16-.12*k),.14))
            for k in range(5):P.append(meche_((q*.64,-.28+.18*k,1.40),(q*.82,-.30+.18*k,1.0),(q*.74,-.32+.18*k,.52),.17))
        for k in range(7):x=-.54+k*.18;P.append(meche_((x,.5,1.4),(x*1.1,.80,.95),(x,.66,.34),.18))
        meches(b,P,C)
        for q,h in((-1,.86),(1,-.0)):
            with b.pousse((q*.62,.06,1.92),(0,q*.72,0)):b.met(tube([(0,0,-.78),(0,0,.66)],.036,8),Or,v=0);b.met(prisme([(-.12,.62),(.12,.62),(0,1.02)],.05,.01),Or,(0,.02,0),(PI/2,0,0),v=0);b.met(tube([(.11*math.cos(a),0,.62+.11*math.sin(a)) for a in np.linspace(0,2*PI,21)],.03,6,False),Or,v=0)
        for q in(-1,1):                                                                                                              # lunettes sur le front
            with b.pousse((q*.33,-.74,1.40),(PI/2-.22,0,0)):b.met(lathe([(.20,0),(.30,0),(.31,.14),(.25,.18),(.20,.14)],30),Or,v=0);b.met(cyl(.215,.215,.05,24,.02),Ve,(0,0,.06),v=0)
        b.met(tube(anneau(.76,.68,1.36,40),.055,8,False),N,v=0)
        if v:
            for q in(-1,1):b.met(tube(courbe((q*.62,-.60,.50),(q*.56,-.635,.40),(q*.50,-.625,.36),n=4),.012,5),mat('#b06a48',.7),v=0)
        b.fin(s.nom+'_tete',s.cou);s.face(.70,1.62,-.622);s.tq_extra=[];s.cas=vide(s.nom+'cas',s.cou)
PEAU3=['#f0b183','#a8683e','#6e4028','#f5c9a4','#d18f60']
TEN=[('#e0342c','#fff3dc','#27304f'),('#0f8f86','#ffd24a','#4a2a1c'),('#8a35c0','#ffcf4a','#23203a'),('#f2a01a','#c42a2a','#2a4a7a'),('#ef5a8c','#fff3dc','#5a2a5a'),('#2f9a48','#fff3dc','#6a3a20'),('#2a7fd8','#ffd24a','#1f2438'),('#f5ead2','#e0342c','#1f5a70')]
CHE=['#1c1218','#7a2d14','#f0c040','#ece8f0','#3a1c10','#c8401c']
def passant3(g,pose='marche',lueur=1.2):
    """habitant d'une piece : une couleur vive, un chapeau, une montre qui luit"""
    P=mat(PEAU3[g%5],.45,'grain',.8,.05,.04,sss=.1);a_,b_,c_=TEN[g%8];T=SAT(a_);T2=SAT(b_);U=SAT(c_);Or=OR3();N=mat('#241820',.3,coat=.4);C=mat(CHE[g%6],.5,'bois',1.5,.25,.12,spec=.4);b=Bati();lon=g%4 in(0,2);fl=pose=='flotte'
    b.met(net(2.0,1.08,1.95,.16,g,.008),T,(0,0,3.02),v=0);b.met(net(2.10,1.18,1.62 if lon else .56,.12,g+1,.01,bas=.20 if lon else .05),T,(0,0,1.50 if lon else 2.02),v=0,c=.94)
    if g%8==7:[b.met(boite(2.03,1.11,.17,.05,2),T2,(0,0,z),v=0) for z in(2.3,2.7,3.1,3.5)]
    else:
        b.met(prisme([(-.30,3.98),(.30,3.98),(.20,2.1),(-.20,2.1)],.06,.02),T2,(0,-.545,0),(PI/2,0,0),v=0);[b.met(tube([(q*.31,-.59,3.96),(q*.21,-.59,2.1)],.026,6),Or,v=0) for q in(-1,1)]
    b.met(tube(anneau(1.03,.57,2.10,40),.05,8,False),T2,v=0);b.met(tube(anneau(.62,.56,3.98,36),.13,10,False),T2,v=0)
    a0={'marche':.52,'salue':.12,'flotte':.35}.get(pose,.10)
    for i,q in enumerate((-1,1)):
        a=q*a0*(1 if g%2 else -1);k=0 if a<0 else -.55*abs(a)
        with b.pousse((q*.5,0,2.08),(a,0,q*(-.06))):
            b.met(boite(.90,.92,1.15,.17,4),U,(0,0,-.42),v=0)
            with b.pousse((0,0,-.95),(k-(.5 if fl else 0),0,0)):b.met(boite(.86,.88,1.05,.16,4),U,(0,0,-.30),v=0);b.met(sculpte([D3(boite(.90,.95,.42,.16,4),(0,0,-.90)),D3(sph(.44,16,(1,1.05,.62)),(0,-.36,-.95))],.05,3),N,v=0)
    H={'marche':[(-1.62,-.55 if g%2 else .45,1.95),(1.62,.45 if g%2 else -.55,1.95)],'mange':[(-1.62,-.1,1.95),(.34,-1.42,3.98)],'salue':[(-1.62,-.1,1.95),(1.75,-.45,5.35)],'porte':[(-.62,-1.55,2.75),(.62,-1.55,2.75)],'flotte':[(-2.25,-.75,3.9),(2.25,-.75,4.4)],'cause':[(-1.0,-1.35,3.1),(1.62,-.1,1.95)]}[pose]
    for q,h in zip((-1,1),H):
        e=np.array(h,float);s_=np.array([q*1.30,0,3.70]);m=(s_+e)/2+np.array([q*.35,.42,-.18]);P_=courbe(s_,m,e,n=8);d=P_[-1]-P_[-3];d/=np.linalg.norm(d);b.met(tube(P_,[.42]*len(P_),16),T,v=0);b.met(tube([e-d*.10,e+d*.06],[.44,.42],16),T2,v=0);b.met(main_vers(q,'prise' if pose in('mange','porte') and not(pose=='mange' and q<0) else 'repos' if pose in('marche','mange') else 'ouvert',e+d*.10,d),P,v=0)
    b.met(cyl(.32,.32,.3,18,.02),P,(0,0,3.95),v=0);b.met(boite(1.36,1.22,1.36,.20,5),P,(0,0,4.80),v=0)
    Q=[D3(boite(1.46,1.0,.95,.24,3),(0,.20,5.10)),D3(boite(1.44,1.2,.44,.2,3),(0,.05,5.42))]+[meche_((x,-.5,5.52),(x*1.1,-.74,5.42),(x*1.12,-.68,5.22),.13) for x in np.linspace(-.62,.62,7)];ch=g%5
    if ch==1:Q+=[D3(sph(.50,18),(0,.22,6.0))]
    if ch==3:Q+=[tube(courbe((q*.70,.1,5.3),(q*.92,.1,4.6),(q*.82,.05,3.7)),np.linspace(.26,.15,21),9) for q in(-1,1)]
    if ch==2:Q+=[D3(sph(.42,18,(1.35,.55,.9)),(0,-.52,4.18)),*[meche_((q*.05,-.68,4.52),(q*.40,-.82,4.46),(q*.70,-.64,4.66),.13) for q in(-1,1)]]
    b.met(sculpte(Q,.045,2),C,v=0);A=SAT(['#e0342c','#0f8f86','#23203a','#ffb21e'][g%4])
    if ch==0:b.met(lathe([(0,0),(.82,0),(.92,.14),(.86,.40),(.5,.58),(0,.62)],36),A,(0,.05,5.46),v=0);b.met(sculpte([D3(sph(.7,18,(1.05,.75,.12)),(0,-.55,5.54))],.05,2),N,v=0);b.met(sph(.11,12),Or,(0,-.80,5.72),v=0)
    if ch==2:b.met(lathe([(0,.04),(1.12,0),(1.18,.06),(1.05,.12),(.74,.12),(.78,1.0),(.70,1.08),(0,1.08)],40),A,(0,.04,5.52),v=0);b.met(cyl(.765,.755,.20,40,.02),T2,(0,.04,5.64),v=0)
    if ch==4:b.met(lathe([(0,.05),(1.40,-.10),(1.48,-.02),(1.2,.06),(.76,.14),(.72,.50),(.45,.68),(0,.70)],44),mat('#f0c878',.8,'toile',2,.4),(0,.05,5.52),v=0);b.met(cyl(.755,.74,.17,40,.02),T2,(0,.05,5.66),v=0)
    with b.pousse((0,-.72,3.02),(.05,0,0)):montre_geo(b,.36,(12,0) if fl else (11,59),lueur)
    for q in(-1,1):b.met(tube([(q*.04,-.72,3.46),(q*.30,-.68,3.74),(q*.52,-.40,4.0)],.028,6),Or,v=0)
    if pose=='mange' and g!=2:b.met(croissant(1.15),mat('#d8892e',.45,'grain',2,.4,.3,coat=.3),(.05,-1.55,4.30),(0,0,.2),v=0)
    if pose=='porte':b.box(1.5,1.1,.9,mat('#c98a48',.6,'bois',1.4,.4),(0,-1.62,3.2),v=0);[b.met(sph(.2,14),mat('#ff7a1a',.4,coat=.4),(x,-1.62+y,3.72),v=.1) for x in(-.5,-.15,.2,.52) for y in(-.3,0,.3)]
    o=b.fin('pa%d%s'%(g,pose));e={'mange':dict(ouv=1.0,bouche='ouvert',bo=.5,so=.2),'salue':dict(ouv=1.1,bouche='ouvert',bo=.4,so=.4),'flotte':dict(ouv=1.25,pup=.7,bouche='ouvert',bo=.7,so=.7),'cause':dict(ouv=.8,bouche='ouvert',bo=.3,rx=.4)}.get(pose,[dict(ouv=.8,bouche='plat'),dict(ouv=1,bouche='sourire',so=.2),dict(ouv=.5,bouche='coin',rx=.5)][g%3])
    p=f'{TMP}/p3{g}{pose}.png';fem=ch in(1,3);a=(np.clip(visage.dessine(toon=1,joue=0,sourc=CHE[g%6] if g%6 not in(2,3) else '#6a4a20',cil=int(fem),bouche_='',**{k:v for k,v in e.items()})[::-1],0,1)*255+.5).astype('u1') if 0 else (np.clip(visage.dessine(toon=1,joue=0,sourc=CHE[g%6] if g%6 not in(2,3) else '#6a4a20',cil=int(fem),**e)[::-1],0,1)*255+.5).astype('u1')
    visage.skia.Image.fromarray(a.copy(),visage.skia.ColorType.kRGBA_8888_ColorType,visage.skia.AlphaType.kUnpremul_AlphaType).save(p,visage.skia.kPNG);f=plan('paf',1.66,1.66,decal(p),None,(0,0,0));f.rotation_euler=(0,0,0);me=f.data;V=np.array([v.co for v in me.vertices])@rot(PI/2).T+[0,-.622,4.84];me.vertices.foreach_set('co',V.astype('f4').ravel());me.update();o.hide_render=f.hide_render=True;return o.data,me
# ---------- la magie
class Dragon:
    """serpent de braise : tete, machoire et anneaux libres, poses sur un chemin P(d) (d : metres derriere la tete)"""
    N_=40;PAS=.62
    def __init__(s):
        E=mat('#ff4a12',.34,'grain',1.3,.35,.30,coat=.5,emit=.30);E2=mat('#ffc62e',.30,'grain',1.2,.2,.12,coat=.5,emit=.75);No=mat('#5a0f1e',.4,coat=.4,emit=.05);Di=mat('#fff6e0',.25,coat=.6);Gu=mat('#a01a30',.35,coat=.6,emit=.10);Oe=mat('#fff8e0',.2,coat=1,emit=.9);Pu=mat('#120508',.2,coat=1);b=Bati();s.S=[]
        b.met(sculpte([D3(sph(.62,22,(1,.80,1)),(0,0,0))],.06,2),E,v=0);b.met(boite(.84,.60,.20,.08,3),E2,(0,0,-.52),v=0);b.met(prisme([(-.30,.46),(.34,.46),(.44,1.22)],.10,.03),E2,(0,.05,0),(PI/2,0,PI/2),v=0)
        for q in(-1,1):b.met(D3(sph(.26,8,(.35,1.25,.9)),(0,0,0)),No,(q*.56,.1,.10),(0,0,q*.35),v=0)
        me=range_(b,'drs');s.S=[inst(me,LOIN3,0,1.) for _ in range(s.N_)]
        s.t=vide('drt');s.m=vide('drm',s.t,(0,.30,-.28));b=Bati()
        b.met(sculpte([D3(sph(.95,24,(1,1.05,.80)),(0,.10,.22)),D3(boite(1.05,1.75,.46,.20,4),(0,-1.10,.05)),D3(sph(.36,18,(1.3,.9,.72)),(0,-1.85,.12)),*[D3(sph(.20,14,(1,1.1,.8)),(q*.24,-2.02,.30)) for q in(-1,1)],*[D3(sph(.46,18,(1,1.1,1)),(q*.50,-.38,.78)) for q in(-1,1)]],.05,3),E,v=0)
        for q in(-1,1):
            b.met(D3(sph(.40,24),(q*.53,-.60,.90)),Oe,v=0);b.met(D3(sph(.17,18,(.72,.5,1.45)),(q*.50,-.925,.92)),Pu,v=0);b.met(D3(sph(.055,10),(q*.50-.07,-1.02,1.05)),Di,v=0);b.met(meche_((q*.10,-1.04,1.02),(q*.55,-1.02,1.38),(q*1.10,-.42,1.42),.20),E2,v=0)
            b.met(tube(courbe((q*.45,.30,.72),(q*.62,.95,1.45),(q*1.15,1.75,1.70),n=10),np.linspace(.20,.03,21),12),E2,v=0);b.met(tube(courbe((q*.60,.55,.95),(q*1.0,.75,1.35),(q*1.30,.70,1.75),n=6),np.linspace(.11,.02,13),10),E2,v=0)
            b.met(sph(.075,12,(1,.6,.7)),No,(q*.24,-2.20,.34),v=0);b.met(tube(courbe((q*.42,-2.0,.12),(q*1.35,-2.35,.35),(q*2.1,-1.4,.05),n=12),np.linspace(.07,.015,25),8),E2,v=0)
            for k in range(6):y=-2.05+k*.27;b.met(cyl(.01,.095,.36 if k else .52,10,.0),Di,(q*(.40+.02*k),y,-.46 if k else -.62),v=0)
            for k in range(5):b.met(meche_((q*.72,.15+.16*k,.40-.20*k),(q*1.25,.62+.10*k,.55-.24*k),(q*1.55,1.30,.62-.38*k),.17),No if k%2 else E2,v=0)
        Go=mat('#3a0614',.5,coat=.3,emit=.02);b.met(sph(.55,18,(.80,1.75,.22)),Go,(0,-.80,-.235),v=0);b.met(sph(.60,18,(.95,.7,.42)),Go,(0,.02,-.30),v=0);[b.met(tube([(-.36+.05*k,-1.75+.32*k,-.33),(0,-1.80+.32*k,-.38),(.36-.05*k,-1.75+.32*k,-.33)],.022,8),Gu,v=0) for k in range(4)];b.fin('drtm',s.t);b=Bati();b.met(sculpte([D3(boite(.92,1.75,.34,.16,4),(0,-1.10,-.18)),D3(sph(.36,16,(1.2,.8,.6)),(0,-1.86,-.14))],.05,3),E,v=0);b.met(boite(.70,1.6,.16,.07,3),E2,(0,-1.05,-.36),v=0);b.met(sph(.42,16,(.75,1.9,.28)),mat('#ff5a7a',.3,coat=.6,emit=.4),(0,-1.0,.02),v=0)
        for q in(-1,1):
            for k in range(5):y=-1.95+k*.30;b.met(cyl(.09,.01,.32 if k else .46,10,.0),Di,(q*.36,y,-.02),v=0)
        for k in range(5):b.met(meche_((-.24+.12*k,-1.95,-.30),(-.3+.15*k,-2.05,-.72),(-.34+.17*k,-1.75,-1.15),.09),No if k%2 else E2,v=0)
        b.fin('drmm',s.m);s.obj=[s.t,s.m,*s.S]
    def pose(s,P,gueule=.4,k=1.,n=None,roul=0.,nez=0.):
        n=n or s.N_;p=np.array(P(0),float);d=np.array(P(-.4),float)-p if np.linalg.norm(np.array(P(-.4),float)-p)>1e-4 else p-np.array(P(.6),float);d/=np.linalg.norm(d);s.t.location=tuple(p);q=Vector(tuple(-d)).to_track_quat('Y','Z').to_euler();s.t.rotation_euler=(q[0],q[1]+roul,q[2]);s.t.scale=(k,)*3;s.m.location=(0,.30,-.28);s.m.scale=(1,)*3;s.m.rotation_euler=(gueule,0,0);nez and s.t.rotation_euler.rotate_axis('X',nez)
        for i,o in enumerate(s.S):
            if i>=n:o.location=LOIN3;continue
            a=(.75+i*s.PAS)*k;p=np.array(P(a),float);d=np.array(P(a-.2),float)-np.array(P(a+.2),float);d/=max(1e-6,np.linalg.norm(d));o.location=tuple(p);o.rotation_euler=Vector(tuple(-d)).to_track_quat('Y','Z').to_euler();z=k*(1.06*min(1,.80+.05*i)*(1-.78*max(0,(i-n*.40)/(n*.60))**1.2));o.scale=(z,z*1.05,z)
    def loin(s):s.t.location=LOIN3;[setattr(o,'location',LOIN3) for o in s.S]
LOIN3=(0,0,-300)
def cristal_geo(b,c='#28d8ff',g=0):
    R=random.Random(g);m=mat(c,.10,'grain',.8,.10,.25,coat=1,emit=.42,spec=.9);bl=mat('#e8fbff',.12,coat=1,emit=1.0)
    for k in range(5):
        h=1. if k==0 else R.uniform(.35,.7);r=.17 if k==0 else R.uniform(.08,.13);a=R.uniform(0,6.28);t=0 if k==0 else .45;A=[i*PI/3+a for i in range(6)];V=[];F=[]
        with b.pousse((0,0,-.05),(t*math.cos(a),t*math.sin(a),0)):
            P0=[(r*.8*math.cos(q),r*.8*math.sin(q),0) for q in A];P1=[(r*math.cos(q),r*math.sin(q),h*.72) for q in A];tp=(r*.2,0,h);Q=[];N_=[];G=[]
            for i in range(6):
                j=(i+1)%6
                for f in([P0[i],P0[j],P1[j],P1[i]],[P1[i],P1[j],tp,tp]):f=np.array(f,float);n=np.cross(f[1]-f[0],f[2]-f[0]);n/=np.linalg.norm(n);G.append([len(Q)+x for x in range(4)]);Q+=list(f);N_+=[n]*4
            b.met((np.array(Q),np.array(N_),G),m if k%3 else bl if k==3 else m,v=.12)
def fleur_geo(b,c,c2='#ffd23a',n=9):
    """fleur geante, face -Y, rayon 1"""
    m=mat(c,.5,'grain',1,.15,.15,sheen=.3,sss=.1,emit=.12);m2=mat(c2,.6,'grain',5,.6,.3,emit=.2);ve=mat('#2f9a48',.5,coat=.2)
    for r0,k0,z in((1.,0,0),(.70,.5,-.12)):
        for i in range(n):
            a=(i+k0)*2*PI/n
            with b.pousse((0,z,0),(0,a,0)):b.met(sculpte([D3(sph(.30,14,(.86,.22,1.45)),(0,-.10,.56*r0))],.04,2) if i==0 else D3(sph(.30,14,(.86,.22,1.45)),(0,-.10,.56*r0)),m,v=.12,c=1 if z==0 else 1.12)
    b.met(sph(.27,18,(1,.7,1)),m2,(0,-.20,0),v=0);b.met(tube(courbe((0,.0,0),(.1,.5,-.4),(.0,.9,-1.8),n=8),.07,8),ve,v=0)
class Magie:
    """ce que les autres savent faire : dragon, lune en laisse, cristaux, fleurs geantes, maisons volantes, grande montre dans le noir"""
    def __init__(s,W_,M):
        s.dr=Dragon();R=random.Random(4);C=[];Fl=[]
        for g in range(5):b=Bati();cristal_geo(b,'#28d8ff' if g%2 else '#2a9cff',g);C.append(range_(b,'cr%d'%g))
        for g,c in enumerate(('#ff3f8e','#ff7a2a','#b04af0','#ffcf2a')):b=Bati();fleur_geo(b,c,'#7a2a14' if g==3 else '#ffd23a');Fl.append(range_(b,'fl%d'%g))
        s.cr=[inst(C[i%5],LOIN3,0,1.) for i in range(110)];s.fl=[inst(Fl[i%4],LOIN3,0,1.) for i in range(46)];s.ma=[inst(W_['F'][(i*3)%8],LOIN3,0,1.) for i in range(13)]
        b=Bati();Te=mat('#7a4a2c',.9,'enduit',.8,.6,.4);He=mat('#4fae3a',.8,'enduit',1,.4,.3);b.met(sculpte([D3(boite(5.9,5.3,.9,.4,3),(0,2.6,-.5)),*[D3(sph(1.5,12,(1.2,1.1,1.)),(R.uniform(-1.9,1.9),2.6+R.uniform(-1.5,1.5),-1.3-R.uniform(0,.9))) for _ in range(9)],D3(sph(1.2,12,(1,1,1.7)),(.2,2.7,-2.9))],.16,3),Te,v=0);b.met(boite(6.1,5.5,.18,.08,2),He,(0,2.6,-.06),v=0);mt=range_(b,'motte')
        for o in s.ma:q=inst(mt,(0,0,0),0,1.);q.parent=o
        b=Bati();Lu=mat('#ffd768',.8,'grain',1.6,.5,.45,emit=.62);b.met(sph(1,72),Lu,v=0)
        for i in range(34):
            z=R.uniform(-1,1);a=R.uniform(0,6.28);q=math.sqrt(1-z*z);n=np.array([q*math.cos(a),q*math.sin(a),z]);r=R.uniform(.05,.21)
            with b.pousse(tuple(n*.985),tuple(Vector(tuple(n)).to_track_quat('Z','Y').to_euler())):b.met(lathe([(0,.006),(r*.8,.010)],26),mat('#b87820',.9,'grain',.5,.2,.1,emit=.30),v=0);b.met(lathe([(r*.78,.008),(r*.9,.026),(r,.024),(r*1.14,.0)],26),mat('#ffe89a',.9,'grain',.5,.2,.1,emit=.8),v=0)
        s.lu=vide('lune');b.fin('lune_m',s.lu);s.co=vide('corde');b=Bati();corde(b,[(0,0,0),(0,0,1)],mat('#e8c890',.8,'toile',3,.4),.035,.05);b.fin('corde_m',s.co)
        s.vo=[inst(q,LOIN3,0,.34) for q in M[1,'salue']];s.fa=[inst(q,LOIN3,0,.34) for q in M[7,'marche']];s.gi=[inst(q,LOIN3,0,.34) for q in M[3,'flotte']]
        s.mw=vide('mw');b=Bati();montre_geo(b,1.,None,.75,ch=False)
        with b.pousse((0,0,0),(PI/2,0,0)):
            for i,q in enumerate(('XII','III','VI','IX')):
                a=i*PI/2
                with b.pousse((.46*math.sin(a),.46*math.cos(a),.12),(-PI/2,0,0)):romain(b,q,.13,mat('#2a1a10',.4),.012)
        b.fin('mw_m',s.mw);s.h=[]
        for n,L,w in(('mh',.46,.055),('mm_',.70,.036)):o=vide(n,s.mw,(0,-.15-.02*(n=='mm_'),0));b=Bati();b.met(prisme([(-w*.6,-.13),(w*.6,-.13),(w*1.35,L*.62),(0,L),(-w*1.35,L*.62)],.014,.003),mat('#14203f',.2,met=.6,coat=.6),(0,0,0),(PI/2,0,0),v=0);b.met(sph(.06,14,(1,.5,1)),OR3(),v=0);b.fin(n+'m',o);s.h.append(o)
        b=Bati();b.met(tube([(math.cos(a),0,math.sin(a)) for a in np.linspace(0,2*PI,121)],.010,8,False),lum('#ffc23a',9),v=0);s.on=vide('onde');b.fin('onde_m',s.on)
        s.obj=[*s.dr.obj,*s.cr,*s.fl,*s.ma,s.lu,s.co,*s.vo,*s.fa,*s.gi,s.mw,*s.h,s.on]
    def corde(s,a,b,k=1.):a,b=np.array(a,float),np.array(b,float);d=b-a;s.co.location=tuple(a);s.co.rotation_euler=Vector(tuple(d)).to_track_quat('Z','Y').to_euler();s.co.scale=(k,k,float(np.linalg.norm(d)))
    def heures(s,h,m,an=None):s.h[0].location=(0,-.15,0);s.h[1].location=(0,-.17,0);s.h[0].rotation_euler=(0,h*PI/6,0);s.h[1].rotation_euler=(0,m*PI/30,0)
    def eclot(s,L,c,R_,front,n,h=(1.,3.),r0=.8,y=0,gr=0,rit=.45,sec=None,av=0):
        """jaillissement en rond : front = rayon deja atteint"""
        for i,o in enumerate(L[:n]):
            R=random.Random(i*5+gr);r=r0+(R_-r0)*math.sqrt((i+.5)/n);a=i*2.39996+gr;a=-PI/2+((a%(2*PI))-PI)*(1-av);p=np.array([c[0]+r*math.cos(a),c[1]+r*math.sin(a),0.]);u=(front-r)/2.2;k=back(u/rit) if u>0 else 0
            if sec and sec(p):k=0
            z=R.uniform(*h);o.location=tuple(p);o.rotation_euler=(-.30*math.sin(a)*(L is s.cr),.30*math.cos(a)*(L is s.cr),R.uniform(-.5,.5));o.scale=(max(.001,k*z*(.85 if L is s.cr else 1)),)*2+(max(.001,k*z),)
    def fleurs(s,n,front,c=(0,4),R_=13,sec=None,t=0,h=(1.2,8.)):
        """tiges qui montent, fleurs qui s'ouvrent face camera"""
        for i,o in enumerate(s.fl[:n]):
            R=random.Random(i*7+2);r=1.6+(R_-1.6)*math.sqrt((i+.5)/n);a=i*2.39996+.7;p=[c[0]+r*math.cos(a),c[1]+r*math.sin(a)];u=(front-r*.5)/2.;k=back(min(1,max(0,u))) if u>0 else 0
            if sec and sec(p):k=0
            z=R.uniform(*h);q=R.uniform(.75,1.7)*(1+.08*z);o.location=(p[0],p[1],max(-1,-1+(z+1)*outC(max(0,u))));o.rotation_euler=(-.25+R.uniform(-.2,.2),R.uniform(-1,1)+.12*math.sin(t*3+i),R.uniform(-.5,.5));o.scale=(max(.001,k*q),)*3
    def maisons(s,t,n=13,mo=1.):
        """les maisons ont quitte le sol"""
        for i,o in enumerate(s.ma[:n]):
            x,y,z=((-7,10,9),(7.5,16,15),(-3.5,28,24),(9,34,9),(-10,24,17),(1.5,20,12),(12,8,20),(-13,14,26),(4,40,30),(-6,44,14),(0,60,24),(9,55,40),(-11,52,38))[i];a=i*1.3;o.location=(x,y,mix(0,z,mo)+.7*math.sin(t*1.3+a));o.rotation_euler=(.16*math.sin(t*.9+a)*mo,.20*math.sin(t*.7+a*2)*mo,(.55*math.sin(a*3)+.10*math.sin(t*.8+i))*mo);o.scale=(.92,)*3
    def loin(s,L):[setattr(o,'location',LOIN3) for o in L]
if __name__=='__main__':                                                                              # python toon.py sortie.png
    CHEV['J']='#7a3a1c';mm=('repos','ouvert','index','prise');b=Bati();b.box(60,60,.1,mat('#b9b0c8',.8,'enduit'),(0,0,-.05));b.box(60,.2,24,mat('#3a86c8',.9),(0,9,12));b.fin('sol')
    G=Heros3('G','coursier','#e8a06c',vis=VT,mains=mm);J=Heros3('J','horlogere3','#c9824f',vis=VAT,mains=mm,taille=.94);A=Heros3('A','horlogere3','#c08050',vis={**VAT,'sourc':'#d8d2e0'},mains=mm,taille=.94)
    for h,x,e in((G,-1.5,dict(ouv=.55,bouche='coin',sod=.6)),(J,.1,dict(bouche='ouvert',bo=.5)),(A,1.6,dict(ouv=.8,bouche='sourire',sa=-.4))):h.pose((x,0,0),.12*-x,1);h.mine(**e);h.peint()
    G.main(1,(1.5,-.8,1.5));G.tenir(1,'poing' if 0 else 'ouvert')
    for i,g in enumerate(range(8)):me=passant3(g,['marche','cause','salue','marche','flotte','porte','cause','marche'][g]);[inst(m,(-3.85+i*1.1,3.2,0),0,.34) for m in me]
    lumiere(dict(ciel=['#ffe8c8','#a8d8f0','#4a98d8','#2468b8'],sol=((-.5,-.7,.7),'#fff0d0',4.6,1.4),halo=('#fff',0,0),brume=('#fff',90,0,0),amb=.75,expo=.1));moteur(1600,1000,20,False);cadre((0,-8.6,1.7),(0,0,1.12),30,f=11);S.render.filepath=sys.argv[1];bpy.ops.render.render(write_still=True)
    if len(sys.argv)>2:
        [setattr(o,'hide_render',True) for o in D.objects if o.type=='MESH' and o.parent];D_=Dragon();D_.pose(lambda d:(-.6+2.4*math.sin(d*.42)*min(1,d*.3),d*.75-1.5,2.0+1.3*math.sin(d*.33)*min(1,d*.3)),.55)
        for i in range(9):b=Bati();cristal_geo(b,g=i);o=b.fin('c%d'%i);o.location=(-4+i*.35,3-.2*i,0);o.scale=(1.6,)*3
        for i,c in enumerate(('#ff3f8e','#ff7a2a','#b04af0')):b=Bati();fleur_geo(b,c);o=b.fin('f%d'%i);o.location=(3.0+.9*i,1.5+i*.6,1.2+1.2*i)
        cadre((.3,-9.5,1.9),(0,0,2.1),44,f=11);S.render.filepath=sys.argv[2];bpy.ops.render.render(write_still=True)
