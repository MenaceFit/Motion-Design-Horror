"""Personnages cubes detailles et monstre. Unites internes : 5,3 de haut, face vers -Y ; racine a l'echelle .34 (1,8 m)."""
from base import *
EXPR=('neutre','sourire','coin','inquiet','effroi','clos','fier')
def meche(p0,p1,p2,r,n=7):return tube(courbe(p0,p1,p2,n=n),np.interp(np.linspace(0,1,2*n+1),[0,.35,1],[r*.8,r,r*.12]),8)
def cheveux(st,g=1):
    R=random.Random(g);P=[];casque=lambda z=.6,h=.62:P.append((lambda V,N,F:(V+[0,.09,z],N,F))(*boite(1.44,1.34,h,.27,4)))
    if st=='boucles':
        casque(.44,.5)
        for i in range(46):
            a=R.uniform(0,2*PI);q=R.uniform(0,1)**.6;x,y=q*.66*math.cos(a),q*.62*math.sin(a)+.06;z=.76+.2*(1-q*q)+R.uniform(-.05,.1);h=R.uniform(.17,.27);b=R.uniform(0,6);P.append(meche((x,y,z-.1),(x*1.14+.12*math.cos(b),y*1.14+.12*math.sin(b),z+.17),(x*1.3+.23*math.cos(b+1.1),y*1.3+.23*math.sin(b+1.1),z+.02),h))
        for i in range(8):x=-.6+i*.17;P.append(meche((x,-.5,.78),(x+.05,-.74,.72),(x+.13*(1 if i%2 else -1),-.72,.46+.07*R.random()),.16))
        for s in(-1,1):
            for k in range(4):P.append(meche((s*.62,.0+.2*k,.6),(s*.78,.02+.2*k,.35),(s*.7,.05+.2*k,.02-.08*k),.16))
    elif st=='chignon':
        casque(.42,.66);P.append((lambda V,N,F:(V+[0,.42,1.02],N,F))(*sph(.36,16,(1,1,.9))))
        for i in range(9):x=-.62+i*.155;P.append(meche((x*.35,.1,.86),(x*.9,-.52,.84),(x*1.08,-.72,.5-.32*abs(x)),.17))
        for s in(-1,1):P.append(meche((s*.6,-.45,.6),(s*.78,-.5,.2),(s*.72,-.42,-.35),.13));P.append(meche((s*.62,.3,.6),(s*.8,.35,.2),(s*.66,.5,-.2),.3))
        for i in range(7):a=i*.9;P.append(tube(courbe((.3*math.cos(a),.42+.3*math.sin(a),.86),(.36*math.cos(a+.7),.42+.36*math.sin(a+.7),1.06),(.12*math.cos(a+1.5),.42+.12*math.sin(a+1.5),1.36)),[.07]*21,6))
    elif st=='couronne':
        for s in(-1,1):
            for k in range(6):P.append(meche((s*.66,-.2+.16*k,.32),(s*.82,-.2+.17*k,.18),(s*.72,-.16+.17*k,-.14),.15))
        for i in range(8):P.append(meche((-.6+i*.17,.58,.32),(-.6+i*.17,.76,.16),(-.6+i*.17,.66,-.18),.16))
    elif st=='carre':
        casque(.4,.7)
        for i in range(26):a=PI*(-.12+1.24*i/25);x,y=.7*math.cos(a),.1+.62*math.sin(a);P.append(meche((x*.8,y*.8,.75),(x*1.16,y*1.14,.2),(x*1.06,y*1.04,-.62-.05*R.random()),.17))
        for i in range(8):x=-.58+i*.165;P.append(meche((x*.6,-.2,.9),(x,-.66,.8),(x+.04,-.7,.4),.15))
    else:   # epis
        casque(.44,.52)
        for i in range(34):a=R.uniform(0,2*PI);q=R.random()**.6;x,y=q*.62*math.cos(a),q*.58*math.sin(a)+.08;P.append(meche((x,y,.7),(x*1.2,y*1.2,.95),(x*1.5+.1,y*1.45-.12,1.12+R.uniform(0,.24)),.2))
        for i in range(7):x=-.56+i*.18;P.append(meche((x,-.45,.82),(x+.03,-.74,.76),(x+.1,-.74,.42),.15))
    return sculpte(P,.034,3)
def points(b,P,m,l=.055,e=.016,pas=.11):
    P=np.array(P,float)
    for a,c in zip(P[:-1],P[1:]):
        d=c-a;L=np.linalg.norm(d);n=max(1,int(L/pas));u=d/L
        for i in range(n):q=a+d*((i+.5)/n);b.met(tube([q-u*l/2,q+u*l/2],[e,e],5),m,v=0)
class Perso:
    def __init__(s,nom,peau='#f2b990',ch='#c9501a',coif='boucles',sc='roux',style='hoodie',haut='#f5b81f',bas='#2f5f9e',ch2='#e2382f',accent='#ffffff',taille=1,g=1,chapeau=None,moust=None,sac=None,lun=False,expr=('neutre',)):
        s.nom=nom;s.root=vide(nom);s.k=.34*taille;s.root.scale=(s.k,)*3;s.corps=vide(nom+'c',s.root,(0,0,2));s.cou=vide(nom+'t',s.corps,(0,0,2.06));s.br=[vide(nom+'b%d'%i,s.corps,(q*1.53,0,1.74)) for i,q in enumerate((-1,1))];s.ja=[vide(nom+'j%d'%i,s.root,(q*.505,0,2.02)) for i,q in enumerate((-1,1))]
        P=mat(peau,.42,'grain',.8,.05,.06,sss=.12,spec=.45);T=mat(haut,.85,'toile' if style!='costume' else 'maille',.55,.35,.12,sheen=.25);J=mat(bas,.85,'toile',.7,.45,.22,sheen=.15);A=mat(accent,.6);fil=mat('#f7e2b0' if style!='costume' else '#11101a',.7);met=mat('#d8d3c8',.25,met=1);sem=mat('#f6f1e6',.55,'grain',1,.1,.1);chs=mat(ch2,.5,'toile',.8,.2,.1);noir=mat('#17141c',.4)
        # --- torse
        b=Bati();b.met(tissu(2.0,1.02,2.0,.13,20,.032,1.1,g,[(-.72,.034,.24)]),T,(0,0,1.0),v=0)
        if style=='hoodie':
            b.met(tissu(2.05,1.07,.3,.1,30,.0),T,(0,0,.14),v=0,c=.88)
            for i in range(34):
                x=-.94+i*1.88/33
                for q in(-1,1):b.met(tube([(x,q*.545,.02),(x,q*.55,.27)],[.022]*2,5),T,v=0,c=.84)
            po=prisme([(-.72,0),(.72,0),(.72,.18),(.5,.62),(-.5,.62),(-.72,.18)],.07,.03);b.met(po,T,(0,-.51,.42),(PI/2,0,0),v=0,c=1.03);points(b,[(-.67,-.595,.47),(-.67,-.595,.58),(-.47,-.595,.98),(.47,-.595,.98),(.67,-.595,.58),(.67,-.595,.47)],fil)
            cap=sculpte([tube(courbe((-.62,-.42,1.98),(-.86,.1,2.08),(-.62,.62,2.06),(0,.8,2.0),(.62,.62,2.06),(.86,.1,2.08),(.62,-.42,1.98)),.2,10),(lambda V,N,F:(V+[0,.66,1.74],N,F))(*sph(.62,16,(1.05,.42,.72))),tube([(-.62,-.42,1.98),(0,-.55,1.8),(.62,-.42,1.98)],.13,8)],.045,6,.018,2.5);b.met(cap,T,v=0,c=.97)
            for q in(-1,1):b.met(tube(courbe((q*.24,-.6,1.82),(q*.27,-.66,1.5),(q*.25,-.62,1.2 if q>0 else 1.08)),.032,8),A,v=0);b.met(cyl(.04,.04,.12,10,.01),met,(q*.25,-.62,1.08 if q>0 else .96),v=0)
        elif style=='tablier':
            Ta=mat('#fbf3e4',.8,'toile',.6,.35,.1,sheen=.2);b.met(tissu(1.34,.09,1.0,.04,12,.018,1.6,g+3),Ta,(0,-.55,1.22),v=0);b.met(tissu(2.08,1.1,.16,.05,10,.01),Ta,(0,0,.62),v=0,c=.95)
            for q in(-1,1):b.met(tissu(.2,1.1,.09,.04,6,.004),Ta,(q*.55,0,2.0),v=0);b.met(tissu(.2,.08,.5,.03,6,.004),Ta,(q*.55,-.54,1.8),v=0)
            b.met(tissu(.62,.07,.42,.03,8,.008),Ta,(0,-.62,1.2),v=0,c=.94);points(b,[(-.27,-.665,1.03),(.27,-.665,1.03),(.27,-.665,1.36)],mat('#d9a86a',.7));b.met(tissu(1.0,.95,.16,.07,8,.008),mat('#d8433f',.8,'toile',.7,.3),(0,-.08,2.05),v=0);b.met(prisme([(-.2,-.34),(.2,-.34),(.0,.0)],.06,.02),mat('#d8433f',.8,'toile',.7,.3),(.12,-.56,2.0),(PI/2,0,.2),v=0)
            coe=[(.0,-.13),(.15,.03),(.13,.12),(.06,.14),(0,.08),(-.06,.14),(-.13,.12),(-.15,.03)];b.met(prisme(coe,.03,.01),mat('#d8433f',.7),(0,-.655,1.2),(PI/2,0,0),v=0)
        elif style=='costume':
            b.met(prisme([(-.4,2.0),(0,.72),(.4,2.0)][::-1][::-1],.05,.015),mat('#fbf8f1',.7,'toile',.7,.15),(0,-.535,0),(PI/2,0,0),v=0)
            for q in(-1,1):
                L=[(q*.42,2.0),(q*.04,.72),(q*.36,1.28),(q*.62,1.34),(q*.58,1.52),(q*.68,1.66),(q*.62,2.0)];b.met(prisme(L if q>0 else L[::-1],.07,.025),T,(0,-.55,0),(PI/2,0,0),v=0,c=.8);b.met(tissu(.5,.06,.09,.02,4,.0),T,(q*.6,-.53,.5),v=0,c=.8)
            b.met(prisme([(-.1,1.86),(-.15,1.02),(0,.84),(.15,1.02),(.1,1.86)],.07,.025),A,(0,-.59,0),(PI/2,0,0),v=0);b.met(boite(.27,.15,.22,.06,2),A,(0,-.65,1.86),v=0)
            for z in(.3,.58):b.met(cyl(.065,.065,.05,14,.015),noir if ch2!='#111' else met,(.0,-.52,z),(PI/2,0,0),v=0)
            b.met(prisme([(-.17,0),(.17,0),(.15,.14),(.03,.08),(-.06,.17),(-.15,.1)],.05,.01),A,(.62,-.57,1.36),(PI/2,0,0),v=0)
        elif style=='robe':
            b.met(tissu(1.2,.98,.14,.06,8,.01),A,(0,0,2.03),v=0)
            for i in range(4):b.met(sph(.055,8),A,(0,-.54,.5+.38*i),v=0)
            b.met(tissu(2.06,1.08,.18,.05,8,.006),A,(0,0,.42),v=0)
        if sac:
            Q=mat(sac,.75,'toile',.7,.35,.15,sheen=.2);b.met(tissu(1.5,.74,1.62,.24,14,.018,1.2,g+4),Q,(0,.98,1.08),v=0);b.met(tissu(1.16,.26,.78,.12,10,.014,1.2,g+6),Q,(0,1.42,.72),v=0,c=.92);b.met(tube(courbe((-.62,1.28,1.46),(-.3,1.38,1.66),(.3,1.38,1.66),(.62,1.28,1.46)),.028,6),met,v=0);points(b,[(-.48,1.56,1.0),(.48,1.56,1.0)],fil);b.met(tube(courbe((-.2,.86,1.86),(-.16,.92,2.12),(.16,.92,2.12),(.2,.86,1.86)),.055,8),noir,v=0);b.met(cyl(.035,.035,.18,8,.01),met,(.44,1.56,.78),v=0);b.met(sph(.1,12),mat('#ffd23f',.4),(.44,1.57,.7),v=0)
            for q in(-1,1):b.met(tube(courbe((q*.6,.62,1.92),(q*.63,.1,2.07),(q*.64,-.5,1.95),(q*.66,-.585,1.2),(q*.8,-.45,.55),(q*.86,.2,.42)),.085,8),Q,v=0,c=.85);b.met(boite(.26,.07,.14,.02),noir,(q*.655,-.66,1.32),v=0)
        b.fin(nom+'_torse',s.corps)
        # --- bras, jambes
        for i,q in enumerate((-1,1)):
            b=Bati();cou=style in('robe','tablier');b.met(tissu(.98,.98,2.0 if not cou else 1.0,.13,16,.03,1.2,g+7+i,[(-.3,.045,.26)] if not cou else [(-.3,.014,.2)]),T,(0,0,-.72 if not cou else -.22),v=0)
            if cou:b.met(boite(.9,.9,1.24,.14,4),P,(0,0,-1.12),v=0);b.met(tissu(1.02,1.02,.14,.05,8,.004),A if style=='robe' else T,(0,0,-.68),v=0,c=.93)
            elif style=='hoodie':
                b.met(tissu(.93,.93,.24,.09,8,0),T,(0,0,-1.68),v=0,c=.86)
                for k in range(15):
                    x=-.4+k*.8/14
                    for w in(-1,1):b.met(tube([(x,w*.47,-1.78),(x,w*.475,-1.58)],[.02]*2,5),T,v=0,c=.82);b.met(tube([(w*.47,x,-1.78),(w*.475,x,-1.58)],[.02]*2,5),T,v=0,c=.82)
            else:b.met(boite(.94,.94,.14,.04,2),mat('#fbf8f1',.7),(0,0,-1.7),v=0);[b.met(sph(.05,8),met,(q*.5,.1+.14*k,-1.5),v=0) for k in range(3)]
            b.met(boite(.86,.86,.36,.15,4),P,(0,0,-1.86),v=0);b.met(tube(courbe((-q*.38,-.12,-1.8),(-q*.47,-.2,-1.92),(-q*.42,-.24,-2.02)),[.1]*21,8),P,v=0);b.fin(nom+'_bras%d'%i,s.br[i])
            b=Bati();b.met(tissu(.98,.98,1.72,.12,16,.028,1.3,g+11+i,[(-.6,.045,.2),(.05,.02,.16)]),J,(0,0,-.84),v=0)
            if style in('hoodie','tablier'):b.met(tissu(1.05,1.05,.26,.06,10,.008),J,(0,0,-1.54),v=0,c=1.35);points(b,[(q*.5,-.2,-.1),(q*.5,-.2,-1.36)],mat('#e39b3c',.7),.05,.012)
            if style=='robe':b.met(tissu(1.1,1.16,1.0,.14,12,.03,1.4,g+i),T,(0,0,-.46),v=0)
            b.met(boite(1.04,1.24,.17,.07,3),sem,(0,-.06,-1.93),v=0);b.met(tissu(.98,1.14,.34,.13,8,.004),chs,(0,-.05,-1.74),v=0);b.met(boite(.8,.34,.22,.1,3),sem if style=='hoodie' else chs,(0,-.5,-1.76),v=0)
            for k in range(3):b.met(tube(courbe((-.2,-.36+.15*k,-1.585),(0,-.33+.15*k,-1.545),(.2,-.36+.15*k,-1.585)),.032,6),sem if style!='costume' else noir,v=0)
            b.fin(nom+'_jambe%d'%i,s.ja[i])
        # --- tete
        b=Bati();b.met(cyl(.36,.36,.22,20,.02),P,(0,0,-.12),v=0);b.met(boite(1.34,1.26,1.26,.27,6),P,(0,0,.66),v=0)
        for q in(-1,1):b.met(sph(.16,14,(.5,1,1.25)),P,(q*.68,.05,.6),v=0)
        H=mat(ch,.5,'bois',1.6,.3,.3,coat=.06,spec=.45);b.met(cheveux(coif,g),H,(0,0,.62),v=0)
        if chapeau=='toque':
            To=mat('#fffaf0',.85,'toile',.5,.25,.06,sheen=.3);b.met(tissu(1.5,1.44,.4,.14,10,.006),To,(0,.02,1.34),v=0);b.met(sculpte([(lambda V,N,F:(V+[.46*math.cos(a),.02+.44*math.sin(a),1.86+.05*(k%2)],N,F))(*sph(.42,16)) for k,a in enumerate(np.arange(7)*2*PI/7)]+[(lambda V,N,F:(V+[0,0,1.98],N,F))(*sph(.55,16))],.05,4,.02,2),To,v=0)
        if chapeau=='haut':Hh=mat('#17131f',.45,'toile',.8,.15,.1,sheen=.6);b.met(lathe([(0,0),(1.02,.0),(1.08,.05),(1.02,.1),(.74,.09),(.68,.2),(.66,.9),(.74,1.3),(.72,1.36),(0,1.37)],40),Hh,(0,.03,1.16),v=0);b.met(cyl(.695,.68,.24,40,.02),A,(0,.03,1.27),v=0)
        if moust:Mo=mat(moust,.5,'bois',1.5,.2,.2);b.met(sculpte([meche((0,-.68,.36),(q*.2,-.78,.36),(q*.5,-.7,.46),.12) for q in(-1,1)],.03,3),Mo,v=0)
        if lun:
            for q in(-1,1):b.met(tube([(q*.255+.21*math.cos(a),-.67,.67+.2*math.sin(a)) for a in np.linspace(0,2*PI,25)],.028,8,False),noir,v=0);b.met(tube([(q*.46,-.67,.7),(q*.68,-.55,.7),(q*.7,.0,.68)],.026,6),noir,v=0)
            b.met(tube([(-.06,-.67,.7),(0,-.69,.73),(.06,-.67,.7)],.026,6),noir,v=0)
        b.fin(nom+'_tete',s.cou);s.f={}
        for e in dict.fromkeys(expr):s.f[e]=plan(nom+'_'+e,1.38,1.38,decal(f'{TMP}/v_{sc}_{e}.png'),s.cou,(0,-.636,.62))
        s.objs=[s.root,s.corps,s.cou,*s.br,*s.ja]
    def pose(s,p=(0,0,0),rz=0,t=0,marche=0,amp=.55,br=((0,0),(0,0)),tete=(0,0,0),pen=0,resp=1,jambes=None,k=1):
        """br : (levee avant, ecart lateral) gauche ecran, droite ecran ; tete : (haut/bas, rotation, inclinaison)"""
        w=math.sin(marche);y=abs(math.cos(marche))*.1*(1 if marche else 0);s.root.location=(p[0],p[1],p[2]);s.root.rotation_euler=(0,0,rz);s.root.scale=(s.k*k,)*3;q=1+.008*math.sin(t*2.1)*resp;s.corps.location=(0,0,2+y);s.corps.scale=(1,1,q);s.corps.rotation_euler=(pen+.03*(1 if marche else 0),.03*w,.05*w)
        for i,g in enumerate((-1,1)):
            a,e=br[i];s.br[i].rotation_euler=(-a+(amp*.85*w*g if marche else .02*math.sin(t*1.7+i)),-g*(e+.03),0);s.ja[i].rotation_euler=((-amp*w*g if marche else 0)+(jambes[i] if jambes else 0),0,0);s.ja[i].location=(g*.505,0,2.02+(y if marche else 0))
        s.cou.rotation_euler=(-tete[0]+.02*math.sin(t*1.3)*resp,tete[2],tete[1]+.03*math.sin(t*.9)*resp)
    def mine(s,e,f):
        for n,o in s.f.items():o.hide_render=n!=e;o.keyframe_insert('hide_render',frame=f)
class Monstre:
    """silhouette noire de 7 m : cotes saillantes, bras jusqu'au sol, sourire de perles"""
    def __init__(s,nom='mo',ombre=False):
        N=mat('#0b0a10',.46,'grain',1.1,.6,.3,coat=.08,spec=.55);s.root=vide(nom);s.cou=vide(nom+'t',s.root,(0,0,5.55));s.br=[];b=Bati();P=[]
        dec=lambda g,p:(g[0]+np.array(p),g[1],g[2])
        P+=[dec(sph(.72,20,(1.1,.62,.95)),(0,0,4.75)),dec(sph(.42,16,(1,.7,1.3)),(0,.05,3.7)),dec(sph(.5,16,(1.1,.7,.7)),(0,0,2.95)),tube(courbe((0,.1,2.9),(0,.22,3.8),(0,.12,4.8),(0,-.05,5.6)),.2,10)]
        for i in range(6):
            z=4.95-i*.24;w=.86-.05*i
            for q in(-1,1):P.append(tube(courbe((q*.08,.42,z+.12),(q*w,.18,z),(q*w*.8,-.42,z-.12),(q*.1,-.5,z-.1)),.055,8))
        for q in(-1,1):P+=[dec(sph(.3,14),(q*.95,0,5.15)),tube([(0,-.1,5.3),(q*.9,0,5.2)],.13,8),dec(sph(.27,14),(q*.38,0,2.75)),tube(courbe((q*.38,0,2.7),(q*.5,-.12,1.9),(q*.46,-.02,1.35)),[.2]*21,10),dec(sph(.21,14),(q*.46,-.03,1.35)),tube(courbe((q*.46,0,1.35),(q*.48,.1,.7),(q*.46,.0,.12)),np.linspace(.16,.1,21),10),dec(sph(.25,12,(.8,1.5,.45)),(q*.46,-.16,.1))]
        b.met(sculpte(P,.05,3,.02,2.5),N,v=0);s.c=b.fin(nom+'_c',s.root)
        for i,q in enumerate((-1,1)):
            a=vide(nom+'b%d'%i,s.root,(q*1.0,0,5.15));b=Bati();b.met(sculpte([tube(courbe((0,0,0),(q*.1,.05,-.95),(0,0,-1.9)),np.interp(np.linspace(0,1,21),[0,.3,1],[.2,.24,.13]),10),dec(sph(.2,12),(0,0,-1.95))],.045,3,.015,3),N,v=0);b.fin(nom+'_h%d'%i,a);v=vide(nom+'v%d'%i,a,(0,0,-1.95));b=Bati();G=[tube(courbe((0,0,0),(q*.04,-.06,-1.1),(0,0,-2.15)),np.interp(np.linspace(0,1,21),[0,.25,1],[.15,.19,.09]),10),dec(sph(.2,12,(1.1,.6,1.1)),(0,0,-2.25))]
            for k in range(5):
                x=(k-2)*.13;G.append(tube(courbe((x*.8,0,-2.35),(x*2.0,-.14,-2.72),(x*2.3,-.03,-3.1+.07*abs(k-2)),(x*2.1,.1,-3.42+.13*abs(k-2))),np.linspace(.072,.012,31),7))
            b.met(sculpte(G,.03,2),N,v=0);b.fin(nom+'_a%d'%i,v);s.br.append((a,v))
        b=Bati();T=[dec(sph(.86,28,(1,.92,1.02)),(0,0,.62)),dec(sph(.62,20,(1.12,.9,.6)),(0,-.1,.18))]+[tube(courbe((q*.12,-.76,1.02),(q*.36,-.86,1.12),(q*.66,-.6,.98)),.09,8) for q in(-1,1)];b.met(sculpte(T,.045,3,.02,3),N,v=0)
        if not ombre:
            Oe=lum('#fff6ea',7,True);Ro=mat('#5a0a0c',.35);So=mat('#020203',.6);De=mat('#f7f0dc',.18,coat=.6,sss=.1)
            for q in(-1,1):b.met(sph(.27,22,(1,.42,1.02)),So,(q*.34,-.74,.72),v=0);b.met(sph(.2,20,(1,.5,1.04)),Ro,(q*.34,-.8,.72),v=0);b.met(sph(.182,20,(1,.6,1.04)),Oe,(q*.34,-.83,.72),v=0)
            for r,(dz,n) in enumerate(((0,19),(-.115,17))):
                for i in range(n):a=(i/(n-1)-.5)*2.25;x=.86*math.sin(a);y=-.87*math.cos(a)-.02;z=.12+dz+.36*(abs(a)/1.12)**2.1;b.met(sph(.058,12,(.95,.8,1.18)),De,(x,y,z),(0,0,a),v=.05)
        b.fin(nom+'_t',s.cou);s.objs=[s.root,s.cou]+[o for p in s.br for o in p]
    def pose(s,p,rz,k,t=0,tete=(0,0,0),br=((0,0),(0,0)),coude=0):
        s.root.location=p;s.root.rotation_euler=(0,0,rz);s.root.scale=(k,)*3;s.cou.rotation_euler=(-tete[0],tete[2],tete[1])
        for i,g in enumerate((-1,1)):s.br[i][0].rotation_euler=(-br[i][0],-g*br[i][1],0);s.br[i][1].rotation_euler=(-coude,g*.12*math.sin(t*.8+i),0)
def ombre_seule(root):
    for o in root.children_recursive:
        if o.type=='MESH':o.visible_camera=o.visible_diffuse=o.visible_glossy=o.visible_transmission=False;o.visible_shadow=o.data.materials[0].name[:5]!='decal'

class Double:
    """clone invisible qui ne projette qu'une ombre, place derriere le personnage par rapport au soleil"""
    def __init__(s,q):
        s.q=q;d={};L=[q.root,*q.root.children_recursive]
        for o in L:
            if o.type=='MESH' and '_torse' not in o.name and '_bras' not in o.name and '_jambe' not in o.name and '_tete' not in o.name:continue
            n=D.objects.new(o.name+'O',o.data);COL.objects.link(n);n.parent=d.get(o.parent);d[o]=n
        s.root=d[q.root];s.paires=[(o,d[o]) for o in q.objs];s.objs=[d[o] for o in q.objs];ombre_seule(s.root)
    def suit(s,k,sol,rec=.32,sz=0):
        for o,n in s.paires:n.location=o.location;n.rotation_euler=o.rotation_euler;n.scale=o.scale
        a=Vector((-sol[0],-sol[1],0)).normalized();s.root.scale=[v*k for v in s.root.scale];s.root.location=s.q.root.location+a*rec*max(0,k-.6);s.root.location.z=sz if k>1.3 else s.q.root.location.z
