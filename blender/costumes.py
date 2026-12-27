"""Costumes v2, cousus : liseres, points visibles, boutons, tissus a motif. Heros2(nom,'livreur'|'horlogere',vis=...)."""
from heros import *
from matieres import *
def anneau(rx,ry,z,k=48,p=4.,a0=0,a1=2*PI):
    """contour rectangulaire arrondi (superellipse) : suit la coupe d'un torse en bloc"""
    return [(rx*np.sign(math.cos(a))*abs(math.cos(a))**(2/p),ry*np.sign(math.sin(a))*abs(math.sin(a))**(2/p),z) for a in np.linspace(a0,a1,k)]
def net(sx,sy,sz,r=.13,g=0,amp=.012,plis=None,bas=0.,haut=0.):
    """volume de tissu tenu : aretes nettes, creux legers ; bas/haut : evasement"""
    V,N,F=tissu(sx,sy,sz,r,22,amp,1.6,g,plis);z=V[:,2]/sz;k=1+bas*np.clip(-z*2,0,1)**1.5+haut*np.clip(z*2,0,1)**1.5;V=V*np.c_[k,k,np.ones(len(V))];return V,lisse(V,F),F
CHEV={}                                                                                          # couleur de cheveux par personnage (Alma jeune)
class Heros2(Heros):
    pn='#e6a083'
    def nez(s,b,r=.092,z=.60):b.met(sph(r,18,(1.05,.95,.88)),mat(s.pn,.44,'grain',.8,.05,.05,sss=.18,spec=.42),(0,-.625,z),v=0)
    def cheveux(s,b,P,C,vox=.026):b.met(sculpte(P,vox,2),C,v=0)
    def mains_pieds(s,mb,sem,lac):
        def f(b,q):
            b.met(boite(.95,1.27,.13,.06,3,0),sem,(0,-.15,.05),v=0);b.met(boite(.962,1.282,.028,.012,1),mat('#b89a6a',.8),(0,-.15,.112),v=0);b.met(sculpte([D3(boite(.90,.98,.44,.16,4),(0,-.02,.28)),D3(sph(.46,20,(1.02,1.06,.70)),(0,-.36,.22)),D3(boite(.92,1.20,.16,.08,4),(0,-.15,.16))],.030,3),mb,v=0)
            for k in range(4):y=-.44+k*.10;z=.445+k*.035;b.met(tube([(-.19,y,z-.02),(0,y-.03,z+.03),(.19,y,z-.02)],.024,6),lac,v=0)
            couture(b,[(.40*math.cos(a),-.40+.36*math.sin(a),.33) for a in np.linspace(PI*1.02,PI*1.98,18)],lac,.08,.05,.009,(0,-.5,1))
        return f
    # ---------- le livreur : meme bonnet, meme echarpe, duffle-coat cousu main
    def _livreur(s,mains):
        T=motif(chevron,'#cf9a3a','#8a5a1c',e=1.15,sheen=.25,b=.45);T2=motif(cotele,'#6d3f1f','#3d2110',e=.8,sheen=.3,b=.7);E_=motif(tricot,'#b8322b','#5a1210',e=.62,b=.9,dist=.05,sheen=.35);Cr=motif(tricot,'#efe2c6','#a8916a',e=.62,b=.9,dist=.05,sheen=.3);Bl=motif(tricot,'#36598f','#172a4c',e=.62,b=.9,dist=.05,sheen=.3);Do=motif(rayures,'#efe6d2','#3b5f8a',e=1.3,b=.3)
        J=motif(jean,'#2c4466','#9fb4c8',e=1.7,b=.4);Cu=motif(cuir,'#7a4522','#c08a55',e=1.1,r=.44,b=.22,coat=.2);Bo=mat('#8a5a30',.42,'bois',2.2,.3,.25,coat=.35);La=mat('#d9a441',.30,'grain',2,.12,.15,met=1);Fi=mat('#f0dfb8',.75);Fr=mat('#e8b04a',.7);Co=mat('#d8c49a',.85,'toile',2,.4,.15);C=mat('#33201c',.46,'bois',2.4,.45,.35,spec=.45);N=motif(cuir,'#4a2a18','#8a5a38',e=1.2,r=.42,b=.3,coat=.3);V1=motif(vichy,'#efe4d0','#4a7f78',e=1.6,b=.3)
        b=Bati();b.met(net(2.04,1.08,1.62,.14,s.g,.014,[(-.55,.018,.22)]),T,(0,0,1.22),v=0);b.met(net(2.10,1.14,.98,.10,s.g+1,.016,bas=.085),T,(0,0,.02),v=0,c=.97)
        # empiecement d'epaules, pan croise, liseres
        b.met(net(2.10,1.14,.46,.12,s.g+2,.008),T,(0,0,1.83),v=0,c=.90);lisere(b,[(-1.0,-.578,1.60),(-.4,-.585,1.56),(0,-.585,1.52),(.4,-.585,1.56),(1.0,-.578,1.60)],T2,.030);couture(b,[(-1.0,-.578,1.54),(-.4,-.585,1.50),(0,-.585,1.46),(.4,-.585,1.50),(1.0,-.578,1.54)],Fr)
        b.met(boite(.34,.05,2.06,.02,2),T,(.06,-.572,.82),v=0,c=.93);lisere(b,[(.235,-.600,1.52),(.235,-.600,.42),(.235,-.612,-.20),(.235,-.632,-.44)],T2,.024)
        for x in(.18,-.09):couture(b,[(x,-.602,1.42),(x,-.602,.40),(x,-.614,-.18),(x,-.632,-.42)],Fr)
        lisere(b,anneau(1.118,.612,-.445),T2,.036);couture(b,anneau(1.112,.606,-.34,80),Fr,.09,.058,.012,(0,-1,0))
        # brandebourgs : cuir, corde, buchette tournee
        for z in(1.22,.80,.38):
            for q in(-1,1):b.met(prisme([(0,-.085),(.20,-.055),(.24,0),(.20,.055),(0,.085)],.035,.010),Cu,(.07+q*.17,-.612,z),(PI/2,0,0 if q>0 else PI),v=.03);couture(b,[(.07+q*(.20+.17*t),-.640,z+.050-.02*t) for t in np.linspace(0,1,5)],Fi,.05,.03,.007);couture(b,[(.07+q*(.20+.17*t),-.640,z-.050+.02*t) for t in np.linspace(0,1,5)],Fi,.05,.03,.007)
            corde(b,[(-.10,-.640,z),(.04,-.675,z+.045),(.20,-.672,z+.040)],Co,.022,.10);corde(b,[(-.10,-.640,z),(.04,-.675,z-.045),(.20,-.672,z-.040)],Co,.022,.10);b.met(tube([(.03,-.700,z-.14),(.045,-.704,z-.07),(.05,-.706,z),(.045,-.704,z+.07),(.03,-.700,z+.14)],[.030,.046,.036,.046,.030],12),Bo,v=.05)
        # poches a rabat, la droite rapiecee
        for q in(-1,1):
            b.met(net(.60,.07,.52,.04,s.g+4+q,.008),T,(q*.62,-.598,.02),v=0,c=.96);P=[(q*.62-.27,-.640,.22),(q*.62-.27,-.640,-.20),(q*.62+.27,-.640,-.20),(q*.62+.27,-.640,.22)];couture(b,P,Fr);b.met(prisme([(-.32,.10),(-.32,-.05),(0,-.13),(.32,-.05),(.32,.10)],.05,.014),T,(q*.62,-.640,.26),(PI/2,0,0),v=0,c=.88);lisere(b,[(q*.62-.31,-.672,.21),(q*.62,-.672,.135),(q*.62+.31,-.672,.21)],T2,.019);bouton(b,(q*.62,-.670,.215),La,.062)
        piece(b,-.60,-.642,-.06,.34,.25,V1,Fi,.10)
        # echarpe en deux tours, pan noue, franges tressees
        for z,r,a in((1.98,.655,.0),(2.13,.605,.7)):P=[(r*1.13*math.cos(t),r*.98*math.sin(t)-.02,z+.05*math.sin(2*t+a)) for t in np.linspace(0,2*PI,49)];b.met(tube(P,.185,14,False),E_,v=0,c=1.04 if a else .92)
        b.met(sph(.21,18,(1.05,.8,.9)),E_,(-.42,-.72,1.93),v=0);VV,_,F=net(.46,.15,1.10,.06,s.g+9,.018,bas=.06);VV=VV+np.c_[0*VV[:,2],-.03*np.sin(VV[:,2]*5),0*VV[:,2]];b.met((VV,lisse(VV,F),F),E_,(-.50,-.71,1.36),(0,.09,0),v=0)
        for z in(1.00,1.12):b.met(boite(.485,.165,.055,.025,2),Cr,(-.532+.09*(z-1.0),-.712,z),(0,.09,0),v=0)
        for i in range(7):x=-.735+.066*i;b.met(tube([(x,-.71,.83),(x-.004,-.725,.74),(x-.01+.006*(i%3),-.715,.64)],[.030,.022,.034],7),Cr if i%2 else E_,v=.06)
        # sangle, boucle, sacoche et courrier
        P=[(.94,-.50,2.02),(.62,-.625,1.62),(.0,-.690,1.02),(-.62,-.655,.42),(-1.02,-.60,.14)];Q,Tt=chemin(courbe(*P,n=8),.05);W_=np.array([.62,0,-.78]);V=[];F=[]
        for i,p in enumerate(Q):V+=[p-W_*.0+np.array([-.052,0,.062]),p+np.array([-.044,-.024,.052]),p+np.array([.044,-.024,-.052]),p+np.array([.052,0,-.062])]
        for i in range(len(Q)-1):F+=[(i*4+j,i*4+j+1,i*4+j+5,i*4+j+4) for j in range(3)]
        V=np.array(V);F=np.array(F);N_=lisse(V,F);F,N_=(F,N_) if (N_*[0,-1,0]).sum()>0 else (F[:,::-1],-N_);b.met((V,N_,F),Cu,v=0)
        for e in(1,-1):couture(b,Q+np.array([-.036*e,-.028,.042*e]),Fi,.075,.048,.008)
        boucle(b,(.36,-.690,1.355),La,.20,.20,-.86);b.met(tube([(.94,.52,2.02),(0,.64,1.1),(-1.0,.60,.2)],.055,8),Cu,v=0)
        with b.pousse((-1.27,.0,-.02)):
            b.met(net(.44,1.12,.88,.09,s.g+6,.008),Cu,v=0);b.met(net(.49,1.17,.50,.07,s.g+7,.006),Cu,(-.012,0,.23),v=0,c=.86);couture(b,[(-.262,-.50,.02),(-.262,.50,.02)],Fi,.09,.055,.011,(-1,0,0));couture(b,[(-.19,-.595,.40),(-.19,-.595,.03),(.17,-.595,.03),(.17,-.595,.40)],Fi,.075,.046,.009);b.met(boite(.05,.17,.24,.02,2),La,(-.262,0,.02),v=0);b.met(boite(.12,.05,.16,.018,2),La,(0,-.600,.05),v=0)
            for i,(y,h,a) in enumerate(((-.36,.30,.16),(-.12,.38,-.09),(.16,.27,.12),(.36,.34,-.05))):b.met(boite(.03,.36,.44,.008,1),mat(['#f7efdc','#e9d3a8','#f4e4d8','#dfe7ea'][i],.8,'toile',1.5,.15,.06),(-.05+.06*(i%3),y,.30+h*.5),(a,.08*(i-1.5),0),v=.03)
            b.met(boite(.012,.09,.11,.004,1),mat('#c23b30',.6),(-.075,-.45,.60),(.16,0,0),v=0)
        # insigne emaille : une enveloppe
        b.met(cyl(.125,.125,.03,28,.010),La,(.62,-.605,1.34),(PI/2,0,0),v=0);b.met(cyl(.105,.105,.012,28,.004),mat('#2f7f7a',.2,coat=1),(.62,-.634,1.34),(PI/2,0,0),v=0);b.met(boite(.13,.012,.09,.006,1),mat('#fbf4e2',.3,coat=.6),(.62,-.650,1.34),v=0);b.met(tube([(.558,-.660,1.382),(.62,-.660,1.334),(.682,-.660,1.382)],.007,6),La,v=0)
        # capuche
        b.met(sculpte([tube([(.95*math.cos(a),.30+.42*math.sin(a),1.98-.10*math.sin(a)) for a in np.linspace(-.2,PI+.2,20)],.24,12),D3(sph(.52,18,(1.2,.55,.9)),(0,.66,1.72))],.05,4),T,v=0,c=.86);b.fin(s.nom+'_torse',s.corps)
        def ma(b,q):
            b.met(net(.84,.88,.22,.07,s.g+20+q,.006),Do,(0,0,-.915),v=0);b.met(net(.865,.905,.17,.06,s.g+22+q,.006),T,(0,0,-.72),v=0,c=.88);lisere(b,anneau(.425,.445,-.805),T2,.026);couture(b,anneau(.432,.452,-.70,60),Fr,.085,.055,.011)
            with b.pousse((q*.05,-.448,-.60)):b.met(boite(.40,.035,.12,.012,2),T,v=0,c=.84);bouton(b,(-.13,-.015,0),La,.045)
        def ja(b,q):
            b.met(net(1.0,1.0,.24,.07,s.g+24+q,.010),J,(0,0,-.68),v=0,c=1.5);couture(b,anneau(.502,.502,-.60,60),Fr,.085,.055,.011);couture(b,[(q*.40,-.484,.08),(q*.40,-.484,-.52)],Fr)
            for k in range(3):b.met(boite(.86,.86,.095,.04,3),E_ if k%2 else Cr,(0,0,-.90+k*.075),v=0)
        s.membres(T,J,mains,ma,ja,s.mains_pieds(N,mat('#2a1a12',.7),Co),.76)
        if not hasattr(s,'_p'):s._p=1;b=Bati();piece(b,0,-.485,-.12,.40,.36,V1,Fi,-.12);b.fin(s.nom+'_genou',s.ge[1])
        for i,q in enumerate((-1,1)):b=Bati();piece(b,0,0,0,.36,.40,T2,Fi,0);o=b.fin(s.nom+'_coude%d'%i,s.co[i]);o.location=(q*.415,0,-.10);o.rotation_euler=(0,0,q*PI/2)
        # tete
        b=s.tete();s.nez(b);R=random.Random(4);P=[]
        for k in range(17):x=-.68+k*.085;P.append(meche_((x*.8,-.40,1.44),(x*1.03,-.735,1.27),(x*1.10+R.uniform(-.07,.07),-.70,.99+R.uniform(-.10,.06)),.105))
        for q in(-1,1):
            for k in range(9):P.append(meche_((q*.60,-.44+.125*k,1.36),(q*.81,-.45+.125*k,1.0),(q*.76,-.48+.125*k,.50+R.uniform(-.13,.10)),.115))
        for k in range(12):x=-.62+k*.113;P.append(meche_((x,.5,1.36),(x*1.1,.78,.95),(x*1.05,.68,.32+R.uniform(-.08,.08)),.13))
        P.append(D3(boite(1.42,1.24,.55,.2,3),(0,.06,1.24)));s.cheveux(b,P,C)
        for k in range(16):x=R.uniform(-.66,.66);b.met(meche_((x*.9,-.60,1.34),(x*1.04,-.80,1.20),(x*1.12+R.uniform(-.09,.09),-.755,1.0+R.uniform(-.12,.05)),.032),C,v=.2)
        # bonnet : revers a cotes, etiquette, pompon de laine
        with b.pousse((0,.03,1.34),(.05,0,0)):
            b.met(lathe([(0,0),(.82,0),(.93,.06),(.95,.17),(.92,.30),(.82,.36),(0,.38)],56),Cr,v=0)
            for k in range(64):a=2*PI*k/64;c_,s_=math.cos(a),math.sin(a);b.met(tube([(.90*c_,.90*s_,.03),(.965*c_,.965*s_,.17),(.90*c_,.90*s_,.32)],.032,6),Cr,v=.05)
            b.met(lathe([(.80,.30),(.81,.55),(.71,.80),(.5,.95),(0,1.0)],48),Bl,v=0);b.met(boite(.20,.03,.13,.01,1),mat('#f3e3bd',.8,'toile',2,.3),(.38,-.905,.18),(0,0,.40),v=0);couture(b,[(.31,-.95,.215),(.45,-.885,.215)],E_,.04,.026,.006)
        b.fin(s.nom+'_tete',s.cou);s.face();s.cas=vide(s.nom+'cas',s.cou,(0,.05,1.86));b=Bati();K_=courbe((0,0,0),(.05,.02,.45),(.45,.06,.86),(1.05,.10,.66),(1.32,.12,.05),n=10);rr=np.interp(np.linspace(0,1,len(K_)),[0,.25,.6,1],[.76,.62,.36,.14]);b.met(tube(K_,rr,40,False),Bl,v=0)
        for i in(0,2,4,6):a,e=i*5+2,i*5+8;b.met(tube(K_[a:e],rr[a:e]*np.array([.99,1.025,1.035,1.035,1.025,.99])[:len(rr[a:e])],40,False),Cr,v=0)
        L=mat('#c23b30',.9,None,sheen=.6)
        for i in range(420):
            u=R.uniform(-1,1);a=R.uniform(0,2*PI);w=math.sqrt(1-u*u);d=np.array([w*math.cos(a),w*math.sin(a),u]);c=np.array([1.34,.12,-.12]);b.met(tube([c+d*.06,c+d*.17+np.array([R.uniform(-.02,.02),R.uniform(-.02,.02),0]),c+d*R.uniform(.23,.275)],[.013,.013,.008],5),L,v=.22)
        b.fin(s.nom+'_cas',s.cas);s.tq_extra=[s.cas]
    # ---------- l'horlogere : chignon d'argent, lunettes rondes, gilet a chevrons, tablier de cuir
    def _horlogere(s,mains):
        Gi=motif(chevron,'#2f5a55','#1b3a3a',e=.9,sheen=.25,b=.35);Ch=motif(rayures,'#f1e7d3','#b0604a',e=1.05,b=.3,sheen=.1);Cu=motif(cuir,'#6b3c20','#b98552',e=1.0,r=.46,b=.24,coat=.18);Pa=motif(cotele,'#5a4a3c','#2e241c',e=.9,b=.7,sheen=.3);La=mat('#d9a441',.28,'grain',2,.12,.15,met=1);Ac=mat('#aeb6ba',.28,'grain',2,.1,.1,met=1);Fi=mat('#e9d3a0',.75);Fr=mat('#d99a3a',.7);C=mat(CHEV.get(s.nom,'#d4d2d6'),.42,'bois',2.6,.45,.28,spec=.5,sheen=.2);N=motif(cuir,'#2c1c18','#6b4632',e=1.2,r=.38,b=.3,coat=.4);Bs=mat('#8a5a30',.42,'bois',2.2,.3,.25,coat=.35);Ro=mat('#a8392f',.35,coat=.6)
        b=Bati();b.met(net(1.96,1.06,2.06,.15,s.g,.014,[(-.6,.016,.2)]),Ch,(0,0,.98),v=0);b.met(net(2.0,1.10,1.60,.12,s.g+1,.010),Gi,(0,0,.80),v=0)
        b.met(prisme([(-.30,2.03),(0,1.18),(.30,2.03)],.06,.012),Ch,(0,-.548,0),(PI/2,0,0),v=0)
        for q in(-1,1):b.met(prisme([(q*.36,2.04),(q*.015,1.12),(q*.20,1.30),(q*.44,1.50),(q*.58,1.58),(q*.62,2.04)][::q],.07,.018),Gi,(0,-.565,0),(PI/2,0,0),v=0,c=.86);lisere(b,[(q*.60,-.610,1.60),(q*.44,-.610,1.50),(q*.20,-.610,1.30),(q*.02,-.610,1.12)],La,.017);b.met(prisme([(q*.02,2.06),(q*.34,2.10),(q*.36,1.88),(q*.16,1.74)][::q],.05,.012),Ch,(0,-.600,0),(PI/2,0,0),v=0,c=1.06)
        # noeud
        for q in(-1,1):b.met(prisme([(0,-.05),(q*.22,-.12),(q*.24,.10),(0,.05)][::q],.07,.02),Ro,(0,-.655,1.80),(PI/2,0,0),v=0)
        b.met(boite(.10,.10,.11,.03,2),Ro,(0,-.665,1.80),v=0)
        for z in(.98,.80):bouton(b,(0,-.590,z),La,.060,Fi)
        # tablier : bavette, passants, outils
        b.met(net(1.50,.07,.86,.04,s.g+3,.010),Cu,(0,-.590,.34),v=0);b.met(net(2.12,1.20,.74,.08,s.g+4,.014,bas=.05),Cu,(0,0,-.13),v=0,c=.96);couture(b,[(-.71,-.632,-.06),(-.71,-.632,.72),(.71,-.632,.72),(.71,-.632,-.06)],Fi,.09,.056,.012);b.met(boite(2.17,1.25,.15,.03,2),Cu,(0,0,.06),v=0,c=.70);boucle(b,(0,-.650,.06),La,.26,.22)
        for q in(-1,1):b.met(tube([(q*.66,-.632,.68),(q*.70,-.612,1.2),(q*.62,-.565,1.80),(q*.54,-.36,2.05)],.050,8),Cu,v=0);b.met(cyl(.055,.055,.03,16,.01),La,(q*.66,-.625,.66),(PI/2,0,0),v=0)
        with b.pousse((.0,-.645,.40)):
            b.met(net(.98,.08,.34,.03,s.g+5,.006),Cu,v=0,c=.86);couture(b,[(-.46,-.050,.14),(-.46,-.050,-.14),(.46,-.050,-.14),(.46,-.050,.14)],Fi,.075,.045,.010)
            for x in(-.24,.0,.24):couture(b,[(x,-.050,.14),(x,-.050,-.14)],Fi,.07,.042,.009)
            for x,k in((-.36,0),(-.12,1),(.12,2),(.36,3)):
                if k in(0,2):b.met(lathe([(0,0),(.045,0),(.052,.06),(.040,.16),(.050,.26),(.030,.31),(0,.32)],16),Ro if k==0 else Bs,(x,-.02,.10),v=0);b.met(cyl(.034,.034,.03,14,.006),La,(x,-.02,.40),v=0)
                elif k==1:[b.met(tube([(x+q*.02,-.02,.05),(x+q*.045,-.02,.26),(x+q*.004,-.02,.46)],.012,6),Ac,v=0) for q in(-1,1)]
                else:b.met(tube([(x,-.02,.05),(x,-.02,.36)],.018,8),Ac,v=0);b.met(tube([(x+.05*math.cos(a),-.02,.41+.05*math.sin(a)) for a in np.linspace(-1.0,4.1,18)],.018,8),Ac,v=0)
        # montre a gousset et chaine
        P=courbe((.02,-.62,.90),(.22,-.66,.74),(.46,-.66,.78),(.60,-.64,1.0),n=8);Q,Tt=chemin(P,.040)
        for i,p in enumerate(Q):
            with b.pousse(p,(PI/2 if i%2 else 0,-math.atan2(Tt[i][2],Tt[i][0]),0)):b.met(tube([(.028*math.cos(a),.016*math.sin(a),0) for a in np.linspace(0,2*PI,11)],.0065,5,False),La,v=.05)
        with b.pousse((.62,-.640,1.13),(PI/2,0,0)):
            b.met(lathe([(0,0),(.17,0),(.19,.02),(.185,.055),(.165,.062),(.155,.050),(0,.050)],40),La,v=0);b.met(cyl(.152,.152,.006,36,.001),mat('#fbf3de',.35,coat=.6),(0,0,.050),v=0)
            for i in range(12):a=i*PI/6;b.met(boite(.008,.030 if i%3 else .042,.004,.001,1),mat('#1a1416',.5),(.122*math.sin(a),.122*math.cos(a),.060),(0,0,-a),v=0)
            for L,a in((.075,-.9),(.105,.55)):b.met(tube([(0,0,.064),(L*math.sin(a),L*math.cos(a),.064)],.007,5),mat('#1a1416',.4),v=0)
            b.met(sph(.034,10),La,(0,.205,.03),v=0)
        b.fin(s.nom+'_torse',s.corps)
        def ma(b,q):
            for z,k in((-.30,1.10),(-.42,1.07)):b.met(net(.78*k,.82*k,.17,.07,s.g+int(-z*40)+q,.012),Ch,(0,0,z),v=0,c=1.03)
            b.met(tube(anneau(.405,.425,-.18,40),.030,8,False),Ro,v=0);b.met(boite(.66,.70,.62,.16,4),s.P,(0,0,-.72),v=0)
            if q>0:b.met(boite(.70,.74,.13,.05,3),Cu,(0,0,-.90),v=0);b.met(cyl(.16,.16,.06,28,.015),La,(0,-.37,-.90),(PI/2,0,0),v=0);b.met(cyl(.13,.13,.01,28,.002),mat('#fbf3de',.35),(0,-.428,-.90),(PI/2,0,0),v=0);b.met(tube([(0,-.442,-.83),(0,-.442,-.90),(.05,-.442,-.93)],.009,5),mat('#1a1416',.4),v=0)
        def ja(b,q):b.met(net(.99,.99,.18,.06,s.g+24+q,.008),Pa,(0,0,-.74),v=0,c=1.15);couture(b,anneau(.50,.50,-.66,60),Fr,.085,.055,.011)
        s.membres(Ch,Pa,mains,ma,ja,s.mains_pieds(N,mat('#1c1210',.7),mat('#c98a3a',.8)),.76)
        # tete : chignon pique de deux aiguilles d'horloge
        b=s.tete();s.nez(b,.11);R=random.Random(9);P=[D3(boite(1.44,1.22,.62,.26,4),(0,.10,1.26)),D3(sph(.46,24,(1.1,1.0,.92)),(.05,.20,1.98))]
        for q in(-1,1):
            for k in range(7):P.append(meche_((q*(.02+.035*k),-.54+.05*k,1.60),(q*(.50+.03*k),-.72+.08*k,1.40-.02*k),(q*.78,-.42+.10*k,.86-.05*k),.115))
            for k in range(6):P.append(meche_((q*.64,-.10+.12*k,1.36),(q*.81,-.08+.12*k,.92),(q*.72,-.02+.12*k,.30+R.uniform(-.06,.06)),.13))
        for k in range(16):a=k*2*PI/16;P.append(tube([(.05+.46*math.cos(a+t*1.7)*math.sin(.3+t*2.2),.20+.43*math.sin(a+t*1.7)*math.sin(.3+t*2.2),1.98+.42*math.cos(.3+t*2.2)) for t in np.linspace(0,1,12)],.060,8))
        s.cheveux(b,P,C)
        for q in(-1,1):b.met(tube(courbe((q*.62,-.60,1.1),(q*.74,-.70,.84),(q*.66,-.70,.62),(q*.71,-.70,.50),n=8),np.linspace(.026,.008,25),6),C,v=0)
        for q,L in((-1,.86),(1,.70)):
            d=np.array([q*.80,-.22,.55]);d/=np.linalg.norm(d);p=np.array([.05,.10,2.02]);b.met(tube([p-d*.62,p+d*L],.018,8),Ac if q<0 else La,v=0);e=p+d*L;b.met(tube([e+(.075*math.cos(a)*np.array([1,0,0])+.075*math.sin(a)*np.array([0,0,1])) for a in np.linspace(0,2*PI,17)],.016,6,False),Ac if q<0 else La,v=0);b.met(prisme([(-.045,0),(0,.16),(.045,0)],.02,.004),Ac if q<0 else La,e+d*.07,(PI/2,math.atan2(d[0],d[2]),0),v=0)
        # lunettes rondes remontees sur le nez
        for q in(-1,1):b.met(tube([(q*.232+.215*math.cos(a),-.700,.765+.215*math.sin(a)) for a in np.linspace(0,2*PI,41)],.020,8,False),La,v=0);b.met(tube([(q*.447,-.700,.80),(q*.66,-.62,.82),(q*.74,.05,.80)],.016,6),La,v=0)
        b.met(tube([(-.03,-.705,.79),(0,-.725,.815),(.03,-.705,.79)],.018,6),La,v=0)
        for q in(-1,1):b.met(sph(.05,12),Ro,(q*.76,-.02,.40),v=0)
        b.fin(s.nom+'_tete',s.cou);s.face();s.tq_extra=[]
