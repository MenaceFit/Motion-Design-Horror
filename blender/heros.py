"""Personnages v2 : membres articules (coude, genou, cinematique inverse), mains a doigts, visage dessine image par image, costumes.
Unites internes 5,4 de haut, face -Y, racine a .34. Heros.pose() puis Heros.main(i,cible) / Heros.pied(i,cible) ; Heros.mine(**etat du visage)."""
from base import *
from decor import feuilles,instance
import visage,hashlib
from mathutils import Quaternion
D3=lambda g,p,r=(0,0,0):((g[0]@rot(*r).T if any(r) else g[0])+np.array(p,float),g[1]@rot(*r).T if any(r) else g[1],g[2])
def decal_vif(nom):
    """materiau a fond transparent dont l'image est redessinee avant chaque rendu"""
    im=D.images.new('vis_'+nom,visage.N,visage.N,alpha=True,float_buffer=False);im.alpha_mode='STRAIGHT';im.colorspace_settings.name='sRGB'
    m=D.materials.new('decal');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;p=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');t=n.new('ShaderNodeTexImage');t.image=im;t.extension='CLIP';l(t.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.42;p.inputs['Specular IOR Level'].default_value=.35
    l(t.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=0
    g=n.new('ShaderNodeGroup');g.node_tree=BR;l(p.outputs[0],g.inputs[0]);tr=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeMixShader');l(t.outputs[1],x.inputs[0]);l(tr.outputs[0],x.inputs[1]);l(g.outputs[0],x.inputs[2]);l(x.outputs[0],out.inputs[0]);return m,t,p
def boucles(R,n,zone,r=(.10,.17)):
    """petites boucles serrees ; zone(u,v)->point"""
    P=[]
    for i in range(n):p=np.array(zone(R));a=R.uniform(r[0],r[1]);P.append(D3(sph(a,10,(1,1,.92)),p));P.append(tube(courbe(p,p+[R.uniform(-.1,.1),R.uniform(-.1,.02),R.uniform(-.06,.12)],p+[R.uniform(-.16,.16),R.uniform(-.14,.05),R.uniform(-.1,.1)],n=4),[a*.8]*9,7))
    return P
def main_geo(q,pose,gant=False):
    """main de face -Y, doigts vers -Z ; q=-1 : main gauche ecran (pouce vers l'interieur)"""
    P=[D3(boite(.60,.36,.52,.15,3),(0,0,-.24))];r=.092 if not gant else .10
    pl={'repos':(.35,.55),'poing':(1.5,1.7),'ouvert':(.0,.05),'index':(0,0),'prise':(1.05,1.1)}[pose]
    for k in range(4):
        a,b=pl
        if pose=='index' and k!=(0 if q<0 else 3):a,b=1.5,1.7
        x=(k-1.5)*.155*(1.12 if pose=='ouvert' else 1);ec=(k-1.5)*(.16 if pose=='ouvert' else .02);l1=.25+.03*(k in(1,2));l2=.24
        p0=np.array([x,0,-.46]);d=np.array([math.sin(ec),-math.sin(a),-math.cos(a)]);p1=p0+d*l1;d2=np.array([math.sin(ec),-math.sin(a+b),-math.cos(a+b)]);P.append(tube(courbe(p0+[0,0,.12],p0,p1,p1+d2*l2,n=5),[r]*16,9))
    s=-q;a={'repos':.35,'poing':.9,'ouvert':-.05,'index':.8,'prise':.7}[pose];P.append(tube(courbe((s*.2,-.02,-.14),(s*.36,-.10-.1*a,-.26),(s*(.44-.25*a),-.16-.2*a,-.46),n=6),[.115,.115,.11,.11,.105,.105,.1,.1,.1,.1,.1,.095,.09],9));return sculpte(P,.034,3)
class Heros:
    L1,L2,C1,C2=1.0,.98,1.0,1.0
    def __init__(s,nom,style='gardien',peau='#f3c19a',taille=1,g=1,vis=None,mains=('repos',),jupe=False):
        s.nom=nom;s.k=.34*taille;s.style=style;s.etat=vis or {};s.vis=dict(s.etat);s.root=vide(nom);s.root.scale=(s.k,)*3;s.bas=vide(nom+'b',s.root,(0,0,2.02));s.corps=vide(nom+'c',s.bas);s.cou=vide(nom+'t',s.corps,(0,0,2.04))
        q=lambda n,p,l:(lambda o:(setattr(o,'rotation_mode','QUATERNION'),o)[1])(vide(nom+n,p,l))
        s.ep=[q('e%d'%i,s.corps,(w*1.36,0,1.68)) for i,w in enumerate((-1,1))];s.co=[q('k%d'%i,s.ep[i],(0,0,-s.L1)) for i in(0,1)];s.po=[q('p%d'%i,s.co[i],(0,0,-s.L2)) for i in(0,1)]
        s.ha=[q('h%d'%i,s.root,(w*.5,0,2.02)) for i,w in enumerate((-1,1))];s.ge=[q('g%d'%i,s.ha[i],(0,0,-s.C1)) for i in(0,1)];s.ch=[q('c%d'%i,s.ge[i],(0,0,-s.C2)) for i in(0,1)]
        s.P=mat(peau,.45,'grain',.8,.05,.06,sss=.10,spec=.4);s.mm=[{},{}];s.extra={};s.g=g;s.jupe=jupe;getattr(s,'_'+style)(mains)
        s.tq=[s.bas,s.corps,s.cou];s.q=[*s.ep,*s.co,*s.po,*s.ha,*s.ge,*s.ch];s.objs=[s.root,*s.tq,*s.q]
    # ---------- morceaux communs
    def tete(s,h=1.36,ar=.21,oreilles=True,peau=None):
        P=peau or s.P;b=Bati();b.met(cyl(.34,.34,.24,20,.02),P,(0,0,-.12),v=0);b.met(boite(1.36,1.22,h,ar,6),P,(0,0,.06+h/2),v=0)
        if oreilles:
            for q in(-1,1):b.met(sph(.17,14,(.5,.9,1.25)),P,(q*.70,.05,.66),v=0);b.met(sph(.09,10,(.4,.9,1.2)),P,(q*.765,-.03,.66),v=0,c=.72)
        return b
    def face(s,z=.72,w=1.66,y=-.618):m,s.im,s.pv=decal_vif(s.nom);s.pl=plan(s.nom+'_v',w,w,m,s.cou,(0,y,z))
    def membres(s,ma,mb,mains,manche=None,jam=None,pied=None,ecart=.80,gant=None,tis=True):
        """ma,mb : materiaux bras et jambes ; manche(b,q) decore l'avant-bras ; pied(b,q)"""
        g=s.g
        for i,q in enumerate((-1,1)):
            b=Bati();b.met(tissu(ecart,.84,1.20,.17,14,.028,1.3,g+7+i,[(-.35,.035,.2)]) if tis else boite(ecart,.84,1.2,.2,4),ma,(0,0,-.40),v=0);b.fin(s.nom+'_b%d'%i,s.ep[i]);b=Bati();b.met(tissu(ecart*.96,.80,1.10,.16,14,.026,1.3,g+17+i,[(.3,.035,.2)]) if tis else boite(ecart*.94,.78,1.1,.2,4),ma,(0,0,-.42),v=0)
            if manche:manche(b,q)
            b.fin(s.nom+'_a%d'%i,s.co[i])
            for p in mains:
                b=Bati();b.met(main_geo(q,p,gant is not None),gant or s.P,v=0);b.met(cyl(.25,.27,.2,18,.04),gant or s.P,(0,0,-.02),v=0);s.mm[i][p]=b.fin(s.nom+'_m%d%s'%(i,p),s.po[i])
            if s.jupe:continue
            b=Bati();b.met(tissu(.96,.96,1.22,.15,14,.024,1.3,g+11+i,[(-.35,.03,.2)]) if tis else boite(.9,.9,1.2,.2,4),mb,(0,0,-.42),v=0);b.fin(s.nom+'_c%d'%i,s.ha[i]);b=Bati();b.met(tissu(.94,.94,.98,.14,14,.022,1.3,g+13+i,[(-.2,.03,.18)]) if tis else boite(.86,.86,.98,.2,4),mb,(0,0,-.36),v=0)
            if jam:jam(b,q)
            b.fin(s.nom+'_t%d'%i,s.ge[i]);b=Bati();pied(b,q);b.fin(s.nom+'_s%d'%i,s.ch[i])
        s.tenir(0,mains[0]);s.tenir(1,mains[0])
    def chaussure(s,m,sem):
        def f(b,q):b.met(boite(1.0,1.30,.15,.06,3),sem,(0,-.12,.055),v=0);b.met(sculpte([D3(boite(.92,.96,.40,.18,4),(0,.0,.24)),D3(sph(.46,18,(1.0,1.05,.62)),(0,-.36,.17))],.045,3),m,v=0)
        return f
    # ---------- costumes
    def _gardien(s,mains):
        T=mat('#22407a',.82,'toile',.55,.35,.12,sheen=.35);T2=mat('#1b3160',.85,'toile',.7,.4,.14,sheen=.2);J=mat('#f0b429',.6,'toile',.9,.3,.15,sheen=.2);Or=mat('#f2c14a',.25,met=1);Ch=mat('#fbf7ee',.75,'toile',.7,.2);N=mat('#17151c',.28,coat=.5);Ce=mat('#5a3420',.5,'bois',1.5,.3,.2,coat=.2);C=mat('#e9b452',.55,'bois',1.6,.3,.25,spec=.4)
        b=Bati();b.met(tissu(2.04,1.06,2.06,.17,22,.032,1.1,s.g,[(-.70,.03,.24)]),T,(0,0,.98),v=0);b.met(tissu(2.14,1.16,.34,.10,18,.01),T,(0,0,.10),v=0,c=.92)
        b.met(prisme([(-.34,2.02),(0,1.40),(.34,2.02)],.05,.015),Ch,(0,-.545,0),(PI/2,0,0),v=0)
        for q in(-1,1):b.met(prisme([(q*.40,2.03),(q*.03,1.36),(q*.30,1.52),(q*.50,1.60),(q*.60,2.03)][::q],.075,.025),T,(0,-.56,0),(PI/2,0,0),v=0,c=.78)
        b.met(prisme([(-.085,1.96),(-.13,1.52),(0,1.40),(.13,1.52),(.085,1.96)],.07,.02),J,(0,-.60,0),(PI/2,0,0),v=0);b.met(boite(.24,.14,.18,.06,3),J,(0,-.66,1.95),v=0)
        for q in(-1,1):
            for z in(1.12,.80,.48):b.met(sph(.075,12,(1,.6,1)),Or,(q*.24,-.58,z),v=0)
            b.met(tissu(.46,.07,.36,.03,8,.006),T,(q*.62,-.56,.74),v=0,c=.95);b.met(tissu(.50,.08,.13,.03,8,.0),T,(q*.62,-.585,.92),v=0,c=.82);b.met(sph(.045,8),Or,(q*.62,-.63,.90),v=0)
            b.met(boite(.62,.74,.10,.045,3),J,(q*.80,0,2.03),v=0);b.met(tube([(q*1.12+.0*k,-.34+k*.075,2.02) for k in range(10)],.05,8),Or,v=0)
            for k in range(9):b.met(tube([(q*1.13,-.33+k*.083,2.02),(q*1.17,-.33+k*.083,1.84)],.026,6),J,v=0)
        b.met(boite(2.22,1.25,.20,.05,3),Ce,(0,0,.32),v=0);b.met(boite(.34,.08,.26,.03,2),Or,(0,-.635,.32),v=0);b.met(boite(.20,.09,.14,.02,2),Ce,(0,-.645,.32),v=0)
        b.met(boite(.74,.05,.27,.03,2),mat('#fffdf5',.5),(.50,-.585,1.28),v=0);b.met(boite(.74,.055,.08,.02,2),mat('#e23b34',.5),(.50,-.588,1.385),v=0);g=texte('NOUVEAU',.105,.02,'fira-sans-700');b.met(g,mat('#1b1a22',.5),(.50,-.62,1.25),v=0)
        b.met(tube([(.98+.16*math.cos(a),-.62,.10+.16*math.sin(a)) for a in np.linspace(0,2*PI,25)],.022,6,False),Or,v=0)
        for k,(x,r) in enumerate(((.86,-.25),(.98,.02),(1.09,.3))):
            with b.pousse((x,-.64,-.05),(0,r,0)):b.met(cyl(.07,.07,.03,12,.008),Or,(0,.015,-.02),(PI/2,0,0),v=0);b.met(tube([(0,0,-.05),(0,0,-.36)],.022,6),Or,v=0);b.met(boite(.09,.03,.07,.01,1),Or,(.05,0,-.32),v=0)
        b.fin(s.nom+'_torse',s.corps)
        def ma(b,q):
            b.met(tissu(.82,.86,.30,.08,12,.006),T2,(0,0,-.84),v=0)
            for z in(-.72,-.98):b.met(boite(.84,.88,.06,.03,3),J,(0,0,z),v=0)
            b.met(boite(.70,.70,.12,.04,3),Ch,(0,0,-1.02),v=0)
        def ja(b,q):b.met(tissu(.98,.98,.22,.07,12,.004),T2,(0,0,-.76),v=0,c=.9);b.met(tube([(q*.485,-.02,.06),(q*.485,-.02,-.84)],.035,6),J,v=0)
        s.membres(T,T2,mains,ma,ja,s.chaussure(N,mat('#0f0e12',.6)))
        b=s.tete();R=random.Random(4)
        def z1(R):
            a=R.uniform(-.35,PI+.35);return (.72*math.cos(a),.12+.60*math.sin(a),R.uniform(.62,1.40)-.25*(math.sin(a)>.3))
        P=boucles(R,120,z1)+boucles(R,26,lambda R:(R.uniform(-.60,.60),-.60+R.uniform(-.05,.08),R.uniform(1.24,1.42)),(.09,.14))+[D3(boite(1.40,1.10,.5,.2,3),(0,.10,1.22))];b.met(sculpte(P,.036,2),C,v=0);b.fin(s.nom+'_tete',s.cou);s.face()
        # casquette, objet a part
        s.cas=vide(s.nom+'cas',s.cou,(0,.02,1.46));b=Bati();b.met(lathe([(0,0),(.84,0),(.86,.03),(.86,.24),(.90,.30),(1.04,.46),(1.06,.52),(1.0,.58),(.6,.64),(0,.66)],44),T,(0,0,0),v=0);b.met(cyl(.875,.875,.20,44,.02),T2,(0,0,.03),v=0);b.met(tube([(.885*math.cos(a),.885*math.sin(a),.055) for a in np.linspace(PI*1.12,PI*1.88,24)],.034,8),Or,v=0);b.met(tube([(1.055*math.cos(a),1.055*math.sin(a),.50) for a in np.linspace(0,2*PI,49)],.026,6,False),J,v=0)
        V=[];F=[]
        for i,a in enumerate(np.linspace(PI*1.10,PI*1.90,25)):
            for j,r in enumerate(np.linspace(.80,1.34,7)):V.append((r*math.cos(a)*(1-.10*(j/6)),r*math.sin(a),.05-.16*(j/6)**1.5-.05*(math.cos(a)**2)*(j/6)))
        for i in range(24):
            for j in range(6):k=i*7+j;F.append((k,k+1,k+8,k+7))
        V=np.array(V);n=len(V);F=np.array(F);V=np.vstack([V,V-[0,0,.05]]);F=np.vstack([F,F[:,::-1]+n]);b.met((V,lisse(V,F),F),N,v=0)
        b.met(lathe([(0,0),(.22,0),(.24,.03),(.17,.07),(0,.09)],24),Or,(0,-.90,.36),(PI/2-.2,0,0),v=0);b.met(boite(.11,.05,.14,.02,2),mat('#e23b34',.3,coat=.5),(0,-1.0,.36),(-.2,0,0),v=0);b.fin(s.nom+'_cas',s.cas);s.tq_extra=[s.cas]
    def _dormeur(s,mains):
        """livreur en chaussettes : manteau moutarde, echarpe rouge, bonnet de nuit a pompon (s.cas, qui traine derriere le mouvement)"""
        T=mat('#f2a81d',.82,'toile',.6,.35,.12,sheen=.35);T2=mat('#d98a10',.85,'toile',.7,.35,.12,sheen=.2);E_=mat('#d8322f',.85,'maille',.7,.5,.18,sheen=.5);Cr=mat('#fdf3df',.8,'maille',.6,.4,.12,sheen=.4);Bl=mat('#2f5fae',.8,'maille',.6,.4,.12,sheen=.4);J=mat('#33507f',.85,'toile',.7,.4,.15);Bo=mat('#6a4326',.45,'bois',1.4,.2,.2,coat=.3);Cu=mat('#8a4f2a',.5,'enduit',1.,.3,.2,coat=.2);C=mat('#2b1a1c',.5,'bois',1.6,.3,.25,spec=.4)
        b=Bati();b.met(tissu(2.06,1.10,2.1,.20,22,.036,1.1,s.g,[(-.70,.035,.24)]),T,(0,0,.98),v=0);V,N,F=tissu(2.16,1.22,.72,.14,18,.02,1.1,s.g+1);k=1+.09*np.clip(-V[:,2]/.36,-1,1);V=V*np.c_[k,k,np.ones(len(V))];b.met((V,lisse(V,F),F),T,(0,0,-.12),v=0,c=.97)
        b.met(boite(.10,.06,2.0,.03,2),T2,(.10,-.57,.92),v=0)
        for z in(1.36,.92,.48):
            b.met(tube([(-.20,-.60,z),(.02,-.66,z),(.24,-.60,z)],.03,6),Cr,v=0);b.met(tube([(-.20,-.64,z),(-.04,-.66,z)],.07,8),Bo,v=0)
        for q in(-1,1):b.met(tissu(.58,.10,.50,.05,8,.01),T2,(q*.60,-.58,.22),v=0);b.met(tissu(.62,.12,.16,.05,8,.0),T,(q*.60,-.61,.44),v=0)
        for z,r,a in((1.94,.66,.0),(2.10,.60,.2)):b.met(tube([(r*1.12*math.cos(t),r*.98*math.sin(t)-.02,z+.05*math.sin(2*t+a)) for t in np.linspace(0,2*PI,33)],.20,10,False),E_,v=0)
        V,N,F=tissu(.44,.16,1.15,.06,12,.02,1.4,s.g);b.met((V,N,F),E_,(-.46,-.66,1.42),(0,.10,0),v=0);[b.met(tube([(-.62+.08*i-.05,-.68,.86),(-.63+.08*i-.05,-.70,.66)],.03,5),Cr,v=0) for i in range(5)]
        b.met(tube([(.98,-.56,1.98),(.1,-.68,1.1),(-.98,-.60,.25)],.06,8),Cu,v=0);b.met(tube([(.98,.56,1.98),(.1,.62,1.1),(-.98,.60,.25)],.06,8),Cu,v=0);b.met(boite(.42,1.15,.92,.10,3),Cu,(-1.20,.02,-.08),v=0);b.met(boite(.46,1.19,.44,.08,3),Cu,(-1.21,.02,.22),v=0,c=.82);b.met(boite(.06,.2,.2,.03,2),mat('#f2c14a',.25,met=1),(-1.45,-.02,.02),v=0);b.fin(s.nom+'_torse',s.corps)
        def ma(b,q):b.met(boite(.86,.90,.24,.09,3),Cr,(0,0,-.90),v=0)
        def pi(b,q):
            b.met(sculpte([D3(boite(.80,.84,.50,.2,4),(0,.0,.26)),D3(sph(.42,18,(.98,1.05,.60)),(0,-.36,.18))],.045,3),Cr,v=0)
            for z in(.34,.50):b.met(boite(.86,.88,.09,.04,3),E_,(0,0,z),v=0)
            b.met(sph(.30,14,(1.15,.9,.62)),E_,(0,-.60,.17),v=0)
        def ja(b,q):
            for k in range(4):b.met(boite(1.02,1.02,.15,.06,3),E_ if k%2 else Cr,(0,0,-.84+k*.135),v=0)
        s.membres(T,J,mains,ma,ja,pi);b=s.tete();R=random.Random(4);P=[]
        for k in range(15):x=-.66+k*.094;P.append(meche_((x*.8,-.42,1.42),(x*1.04,-.72,1.30),(x*1.12+R.uniform(-.05,.05),-.68,1.02+R.uniform(-.09,.05)),.13))
        for q in(-1,1):
            for k in range(7):P.append(meche_((q*.60,-.40+.15*k,1.36),(q*.80,-.42+.15*k,1.0),(q*.76,-.46+.15*k,.52+R.uniform(-.1,.1)),.14))
        for k in range(9):x=-.6+k*.15;P.append(meche_((x,.5,1.36),(x*1.1,.76,.95),(x*1.05,.66,.38),.16))
        P.append(D3(boite(1.42,1.24,.55,.2,3),(0,.06,1.24)));b.met(sculpte(P,.036,2),C,v=0)
        V=[]
        for i,(r,z) in enumerate(((.80,0),(.86,.07),(.86,.24),(.79,.30))):V.append((r,z))
        with b.pousse((0,.03,1.34),(.05,0,0)):b.met(lathe([(0,0),(.82,0),(.92,.08),(.92,.26),(.82,.34),(0,.36)],40),Cr,v=0);b.met(lathe([(.80,.30),(.80,.55),(.70,.80),(.5,.95),(0,1.0)],36),Bl,v=0)
        b.fin(s.nom+'_tete',s.cou);s.face();s.cas=vide(s.nom+'cas',s.cou,(0,.05,1.86));b=Bati();K_=courbe((0,0,0),(.05,.02,.45),(.45,.06,.86),(1.05,.10,.66),(1.32,.12,.05),n=10);rr=np.interp(np.linspace(0,1,len(K_)),[0,.25,.6,1],[.76,.62,.36,.14])
        b.met(tube(K_,rr,22,False),Bl,v=0)
        for i in(0,2,4,6):a,e=i*5+2,i*5+8;b.met(tube(K_[a:e],rr[a:e]*np.array([.99,1.03,1.04,1.04,1.03,.99])[:len(rr[a:e])],22,False),Cr,v=0)
        b.met(sculpte([D3(sph(.13,8),1.36*0+np.array([1.34,.12,-.10])+R.uniform(.12,.2)*np.array([math.cos(i*2.4)*math.sin(i*.37),math.sin(i*2.4)*math.sin(i*.37),math.cos(i*.37)])) for i in range(34)]+[D3(sph(.2,12),(1.34,.12,-.10))],.04,1),E_,v=0);b.fin(s.nom+'_cas',s.cas);s.tq_extra=[s.cas]
    def _directrice(s,mains):
        T=mat('#6b1f4e',.70,'maille',.8,.25,.14,sheen=.5);T2=mat('#4a1438',.75,'maille',.8,.3,.14,sheen=.3);O=mat('#e0a93a',.45,'toile',1.1,.3,.2,sheen=.3);Or=mat('#f2c14a',.22,met=1);Pe=mat('#fdf4e6',.18,coat=.8,sss=.1);H=mat('#17121c',.32,'bois',1.8,.2,.2,coat=.35);R_=mat('#e2374a',.5,'toile',.8,.2,sheen=.3)
        b=Bati();b.met(tissu(1.84,1.0,1.96,.20,20,.020,1.1,s.g,[]),T,(0,0,1.02),v=0);b.met(tissu(1.90,1.08,.62,.10,18,.008),O,(0,0,.56),v=0);b.met(boite(1.93,1.12,.09,.04,3),R_,(0,0,.56),v=0);b.met(sph(.10,14,(1,.6,1)),Pe,(0,-.60,.56),v=0)
        # croisement du col
        for q,d in((1,0),(-1,.02)):b.met(tube([(q*.62,-.50-d,2.02),(q*.22,-.56-d,1.52),(-q*.14,-.55-d,.90)],.075,8),mat('#f6e6d8',.7,'toile',.8,.2),v=0)
        b.met(lathe([(.50,1.86),(.52,2.0),(.47,2.14),(.50,2.30),(.55,2.36),(.50,2.36),(.44,2.2)],36),T2,v=0)
        for r,n,z,dy in((.50,30,2.06,-.10),(.58,34,1.93,-.17)):
            for k in range(n):
                a=2*PI*k/n;y=r*math.sin(a)*1.0;b.met(sph(.062,10),Pe,(r*1.05*math.cos(a),y*.98-.02+(dy if y<0 else 0)*abs(math.sin(a)),z-.10*max(0,-math.sin(a))),v=.02)
        R=random.Random(8)
        for k in range(26):                                                                     # fleurs brodees
            q=R.choice((-1,1));x,z=R.uniform(.25,.86)*q,R.choice((R.uniform(1.0,1.8),R.uniform(.02,.2)))
            for j in range(5):a=j*1.257;b.met(sph(.05,8,(1,.35,1)),O if k%3 else R_,(x+.055*math.cos(a),-.515,z+.055*math.sin(a)),v=0)
        N=sculpte([tube(courbe((0,.62,.60),(q*.55,.70,.95),(q*.80,.72,.62),(q*.40,.70,.34),(0,.62,.60)),[.16]*41,8) for q in(-1,1)]+[D3(boite(.36,.3,.4,.1,3),(0,.66,.6))],.05,3);b.met(N,O,v=0);b.fin(s.nom+'_torse',s.corps)
        b=Bati();V,N,F=tissu(1.74,1.0,2.02,.16,22,.022,1.0,s.g+3,[]);k=1+.18*np.clip(-V[:,2]/2.0+.5,0,1)**1.4;V=V*np.c_[k,k,np.ones(len(V))];b.met((V,lisse(V,F),F),T,(0,0,-.98),v=0);b.met(boite(2.06,1.20,.12,.05,3),O,(0,0,-1.88),v=0)
        for k in range(46):
            q=R.uniform(-.8,.8);z=R.uniform(-1.75,-.3)
            for j in range(5):a=j*1.257;b.met(sph(.055,8,(1,.35,1)),[O,R_,mat('#f6c9d4',.6)][k%3],(q+.06*math.cos(a),-.515-.05*(-z/2),z+.06*math.sin(a)),v=0)
        for q in(-1,1):b.met(sph(.26,14,(1,1.3,.5)),mat('#1b1218',.3,coat=.5),(q*.36,-.50,-1.93),v=0)
        b.fin(s.nom+'_jupe',s.bas)
        def ma(b,q):V,N,F=tissu(1.0,.92,.62,.10,14,.012,1.2,s.g+q);b.met((V,N,F),T,(q*.03,0,-.66),v=0);b.met(boite(1.03,.95,.10,.04,3),O,(q*.03,0,-.96),v=0);b.met(boite(.86,.78,.05,.02,2),mat('#f6e6d8',.7),(q*.03,0,-1.0),v=0)
        s.membres(T,T,mains,ma,ecart=.74);s.tete_dir()
    def seule(cls,nom,peau,vis):
        s=cls.__new__(cls);s.nom=nom;s.k=.34;s.style='tete';s.etat=vis;s.vis=dict(vis);s.g=1;s.P=mat(peau,.45,'grain',.8,.05,.06,sss=.10,spec=.4);s.root=vide(nom);s.root.scale=(s.k,)*3;s.cou=vide(nom+'t',s.root);s.tete_dir();s.tq=[s.cou];s.q=[];s.ha=[];return s
    seule=classmethod(seule)
    def tete_dir(s):
        H=mat('#17121c',.32,'bois',1.8,.2,.2,coat=.35);Or=mat('#f2c14a',.22,met=1);R_=mat('#e2374a',.4,coat=.4)
        b=s.tete(1.40,.24,False);P=[D3(boite(1.46,1.14,1.0,.3,4),(0,.14,1.14)),D3(sph(.50,20,(1.15,1.0,.92)),(0,.22,1.98)),D3(sph(.36,18,(1.1,1,.8)),(0,.22,2.42))]
        for q in(-1,1):
            P.append(meche_((q*.06,-.50,1.52),(q*.62,-.72,1.42),(q*.76,-.50,.72),.17));P.append(meche_((q*.2,-.42,1.6),(q*.72,-.58,1.4),(q*.80,-.30,.60),.20))
            for k in range(3):P.append(meche_((q*.66,-.1+.2*k,1.3),(q*.80,-.08+.2*k,.8),(q*.70,-.05+.2*k,.24),.18))
        b.met(sculpte(P,.036,3),H,v=0)
        for q,r in((-1,.5),(1,-.5)):b.met(tube([(q*.95,-.02,2.30),(-q*.55,.36,1.86)],.030,8),Or,v=0);b.met(sph(.11,14),R_,(q*.98,-.03,2.32),v=0)
        for k in range(5):
            a=k*1.257;b.met(sph(.13,12,(1,.5,1)),mat('#ff8fa8',.5),(.52+.13*math.cos(a),-.40,1.74+.13*math.sin(a)),v=.05)
        b.met(sph(.075,10),Or,(.52,-.47,1.74),v=0)
        for q in(-1,1):b.met(tube([(q*.72,-.12,.50),(q*.73,-.14,.36)],.012,5),Or,v=0);b.met(sph(.085,12),R_,(q*.73,-.14,.28),v=0)
        s.ot=b.fin(s.nom+'_tete',s.cou);s.face(.76,1.62)
    def _kappa(s,mains):
        V1=mat('#4fa35a',.38,'grain',1.6,.55,.28,coat=.35,sss=.05);V2=mat('#f0d98a',.5,'grain',1.2,.4,.18);Ca=mat('#7a5230',.45,'grain',1.0,.5,.3,coat=.3);Be=mat('#f2b233',.35,coat=.4);H=mat('#1d2a1c',.5,'bois',1.7,.3,.2);s.P=V1
        b=Bati();b.met(tissu(1.7,1.1,1.9,.34,18,.02),V1,(0,0,.98),v=0)
        for k in range(4):b.met(boite(1.30-.08*k,.16,.40,.09,3),V2,(0,-.55,1.60-.43*k),v=.05)
        P=[D3(sph(1.0,28,(1.12,.62,1.22)),(0,.56,1.0))];b.met(sculpte(P,.05,3),Ca,v=0)
        for z,n in((1.0,3),(1.62,2),(.38,2)):
            for i in range(n):b.met(D3(sph(.36,6,(1,.42,1)),(0,0,0)),Ca,((i-(n-1)/2)*.66,1.12,z),v=.2,c=1.25)
        b.met(tube([(1.10*math.cos(a),.50,1.0+1.20*math.sin(a)) for a in np.linspace(0,2*PI,41)],.10,8,False),V2,v=0);b.fin(s.nom+'_torse',s.corps)
        def pi(b,q):b.met(sculpte([D3(sph(.44,16,(1.05,1.3,.42)),(0,-.2,.12))]+[tube([(0,-.2,.1),(x,-.86,.07)],.11,8) for x in(-.36,0,.36)],.045,3),V1,v=0)
        s.membres(V1,V1,mains,None,None,pi,.66,tis=False);b=s.tete(1.22,.34,False)
        for q in(-1,1):b.met(sph(.10,10),V1,(q*.62,-.42,1.02),v=0,c=.8)
        b.met(sculpte([D3(sph(.42,20,(1.1,.95,.52)),(0,-.66,.40)),D3(sph(.38,20,(1.05,.8,.40)),(0,-.62,.24))],.036,3),Be,v=0);b.met(tube(courbe((-.44,-.70,.36),(0,-1.06,.33),(.44,-.70,.36)),.022,6),mat('#8a4a12',.6),v=0)
        for k in range(22):a=2*PI*k/22;b.met(meche_((.50*math.cos(a),.50*math.sin(a),1.24),(.80*math.cos(a),.76*math.sin(a),1.22),(.86*math.cos(a),.80*math.sin(a),.92+.05*(k%2)),.13),H,v=.1)
        b.met(lathe([(0,.02),(.40,.04),(.56,.15),(.61,.17),(.60,.21),(.52,.19),(.38,.09),(0,.07)],36),V2,(0,0,1.25),v=0);b.fin(s.nom+'_tete',s.cou);s.face(.74,1.42,-.622)
        s.eau=vide(s.nom+'eau',s.cou,(0,0,1.38));b=Bati();b.met(cyl(.53,.53,.03,36,.01),mat('#58c8ea',.04,coat=1,spec=.9,emit=.12),v=0);b.fin(s.nom+'_eau',s.eau);s.tq_extra=[s.eau]
    def _nokken(s,mains):
        P=mat('#5f9a9c',.30,'grain',1.2,.4,.2,coat=.6,sss=.1);T=mat('#23423f',.35,'toile',.7,.6,.35,coat=.5);W=mat('#1f3d24',.3,'bois',1.7,.4,.3,coat=.6);W2=mat('#4a7a2f',.35,None,coat=.5);Ch=mat('#c9d8cc',.4,'toile',.7,.4,.25,coat=.4);s.P=P
        b=Bati();b.met(tissu(1.86,1.0,2.04,.17,20,.045,1.2,s.g,[(-.5,.04,.3)]),T,(0,0,.98),v=0);b.met(prisme([(-.34,2.0),(-.18,.9),(.18,.9),(.34,2.0)],.05,.02),Ch,(0,-.52,0),(PI/2,0,0),v=0);R=random.Random(3)
        for k in range(22):x=R.uniform(-.95,.95);y=R.choice((-.56,.56));z=R.uniform(1.2,2.05);b.met(tube(courbe((x,y,z),(x+R.uniform(-.1,.1),y*1.08,z-.5),(x+R.uniform(-.2,.2),y*1.04,z-R.uniform(.8,1.3))),np.linspace(.055,.012,21),6),R.choice((W,W2)),v=.15)
        b.fin(s.nom+'_torse',s.corps);s.membres(T,T,mains,None,None,s.chaussure(P,P),.76);b=s.tete(1.40,.22,True);Q=[D3(boite(1.46,1.2,.6,.26,3),(0,.12,1.34))]
        for k in range(40):a=R.uniform(-.75,PI+.75);x,y=.74*math.cos(a),.10+.64*math.sin(a);L=R.uniform(1.3,2.1)*(1 if y>-.35 else .55);Q.append(tube(courbe((x*.8,y*.8,1.50),(x*1.08,y*1.08,1.0),(x*1.12+R.uniform(-.1,.1),y*1.14,1.45-L)),np.linspace(.12,.03,21),7))
        b.met(sculpte(Q,.04,2),W,v=0)
        for k in range(3):b.met(cyl(.20,.20,.03,18,.008),W2,(-.45+.4*k,-.1+.1*k,1.68),(.1,.1*k,0),v=.2)
        for k in range(6):a=k*PI/3;b.met(sph(.12,10,(.6,1,.5)),mat('#f8e9f2',.4),(.35+.12*math.cos(a),-.2+.12*math.sin(a),1.75),(0,0,a),v=0)
        b.fin(s.nom+'_tete',s.cou);s.face();s.tq_extra=[]
    def _draugr(s,mains):
        P=mat('#8fa6b5',.6,'grain',1.4,.6,.3);F_=mat('#5a4636',.95,'grain',2,.8,.4,sheen=.5);T=mat('#4d3b52',.8,'toile',.6,.5,.3);Fe=mat('#8a939c',.35,'grain',1.2,.4,.3,met=.9);Or=mat('#f2c14a',.25,met=1);Ba=mat('#d9e2e6',.6,'bois',1.6,.5,.3);Cu=mat('#6a3b22',.55,'bois',1.4,.5,.3);s.P=P
        b=Bati();b.met(tissu(2.2,1.24,2.1,.2,20,.035,1.1,s.g),T,(0,0,.98),v=0);b.met(boite(2.28,1.32,.26,.06,3),Cu,(0,0,.42),v=0);b.met(lathe([(0,0),(.25,0),(.27,.04),(.16,.1),(0,.11)],24),Or,(0,-.66,.42),(PI/2,0,0),v=0);R=random.Random(6);Q=[]
        for k in range(90):a=R.uniform(0,2*PI);x,y=1.18*math.cos(a),.66*math.sin(a);z=R.uniform(1.65,2.1);Q.append(meche_((x*.8,y*.8,z),(x*1.1,y*1.15,z-.02),(x*1.12,y*1.22,z-.36),.16))
        b.met(sculpte(Q,.05,2),F_,v=0);b.fin(s.nom+'_torse',s.corps)
        def ma(b,q):b.met(tissu(.86,.86,.6,.08,10,.01),Cu,(0,0,-.62),v=0);[b.met(boite(.9,.9,.07,.03,2),Or if k==1 else Fe,(0,0,-.42-.2*k),v=0) for k in range(3)]
        s.membres(T,Cu,mains,ma,None,s.chaussure(Cu,Cu),.84);b=s.tete(1.40,.2,False);Q=[D3(sph(.45,16,(1.3,.7,1)),(0,-.40,-.02))]
        for k in range(26):x=R.uniform(-.62,.62);Q.append(meche_((x,-.56,.42-.25*abs(x)),(x*1.08,-.80,.05),(x*.55+R.uniform(-.05,.05),-.66,-.62-.5*(1-abs(x)/.62)*R.random()),.13))
        for q in(-1,1):Q+=[tube(courbe((q*.34,-.76,-.1),(q*.40,-.82,-.7),(q*.36,-.76,-1.15)),np.linspace(.15,.07,21),8),meche_((0,-.70,.38),(q*.3,-.86,.42),(q*.62,-.70,.22),.13)]
        b.met(sculpte(Q,.04,2),Ba,v=0);[b.met(cyl(.12,.12,.12,14,.02),Or,(q*.38,-.80,-.84),v=0) for q in(-1,1)]
        b.met(lathe([(.80,0),(.82,.05),(.80,.32),(.68,.62),(.44,.86),(.14,.98),(.10,1.12),(0,1.18)],36),Fe,(0,.02,1.06),v=0);b.met(cyl(.84,.84,.17,36,.03),Or,(0,.02,1.04),v=0);b.met(boite(.20,.10,.52,.04,3),Or,(0,-.80,.96),v=0)
        for k in range(4):a=k*PI/2+PI/4;b.met(tube([(.82*math.cos(a),.02+.82*math.sin(a),1.2),(.70*math.cos(a),.02+.70*math.sin(a),1.68),(.45*math.cos(a),.02+.45*math.sin(a),1.93)],.05,6),Or,v=0)
        b.fin(s.nom+'_tete',s.cou);s.face(.62,1.5);s.tq_extra=[]
    # ---------- jeu
    def tenir(s,i,p):
        s.tenue=getattr(s,'tenue',[None,None]);s.tenue[i]=p
        for k,o in s.mm[i].items():o.hide_render=k!=p
    def mine(s,**k):s.vis={**s.etat,**k}
    def peint(s):
        c=tuple(sorted((a,round(b,3) if isinstance(b,float) else b) for a,b in s.vis.items()))
        if getattr(s,'_c',0)!=c:
            p=f'{TMP}/vis/{hashlib.md5(repr(c).encode()).hexdigest()}.png'      # un fichier par expression : Cycles reconnait une image a son nom de fichier
            if not os.path.exists(p):
                os.makedirs(TMP+'/vis',exist_ok=True);a=(np.clip(visage.dessine(**s.vis)[::-1],0,1)*255+.5).astype('u1');q=f'{p}.{os.getpid()}.png';visage.skia.Image.fromarray(a.copy(),visage.skia.ColorType.kRGBA_8888_ColorType,visage.skia.AlphaType.kUnpremul_AlphaType).save(q,visage.skia.kPNG);os.replace(q,p)
            s.im.image=D.images.load(p,check_existing=True);s._c=c
    def pose(s,p=(0,0,0),rz=0,t=0,pen=0,cote=0,tors=0,haut=0,tete=(0,0,0),k=1,sq=1,resp=1):
        """pen : buste en avant ; haut : rebond vertical ; tete (haut+/bas-, tourne, incline) ; sq : ecrasement/etirement"""
        s.root.location=p;s.root.rotation_euler=(0,0,rz);s.root.scale=(s.k*k/math.sqrt(sq),s.k*k/math.sqrt(sq),s.k*k*sq);s.bas.location=(0,0,2.02+haut);s.bas.rotation_euler=(0,cote*.3,0);s.corps.rotation_euler=(pen,cote,tors);s.corps.scale=(1,1,1+.010*math.sin(t*2.3)*resp);s.cou.rotation_euler=(-tete[0]-pen*.5+.015*math.sin(t*1.3)*resp,tete[2]+.012*math.sin(t*1.7),tete[1]+.02*math.sin(t*.9)*resp)
        for i,w in enumerate((-1,1)):
            s.main(i,(w*(1.47+.02*math.sin(t*2.3)),-.16,-.21));
            if not s.jupe:s.pied(i,(w*.5,0,0))
        for o in getattr(s,'tq_extra',[]):o.rotation_euler=(0,0,0)
    @staticmethod
    def _ci(o,A,B,L1,L2,pole):
        """cinematique inverse a deux os : A racine, B cible, pole = direction du coude ; rend deux rotations"""
        A,B,pole=Vector(A),Vector(B),Vector(pole);d=B-A;L=min(max(d.length,.35),(L1+L2)*.999);u=d.normalized();pp=(pole-u*pole.dot(u));pp=pp.normalized() if pp.length>1e-4 else Vector((0,1,0));c=(L1*L1+L*L-L2*L2)/(2*L1*L);h=math.sqrt(max(0,1-c*c));K_=A+u*(L1*c)+pp*(L1*h);B2=A+u*L;n=u.cross(pp).normalized()
        def base(d):z=-d.normalized();x=n;y=z.cross(x).normalized();x=y.cross(z);return Matrix((x,y,z)).transposed()
        M1,M2=base(K_-A),base(B2-K_);return M1.to_quaternion(),(M1.inverted()@M2).to_quaternion(),M2
    def main(s,i,c,pole=None,rot_=None):
        w=(-1,1)[i];q1,q2,M=s._ci(s,(w*1.36,0,1.68),c,s.L1,s.L2,pole or (w*.25,.9,-.2));s._sg(s.ep[i],q1);s._sg(s.co[i],q2);s._sg(s.po[i],(M.inverted()@Euler(rot_).to_matrix()).to_quaternion() if rot_ else Quaternion((1,0,0,0)))
    def pied(s,i,c,plat=True,tilt=0):
        """c : pied dans le repere de la racine"""
        w=(-1,1)[i];h=(w*.5,s.bas.location[1],s.bas.location[2]);s.ha[i].location=h;q1,q2,M=s._ci(s,h,(c[0],c[1],c[2]+.02),s.C1,s.C2,(w*.05,-1,0));s._sg(s.ha[i],q1);s._sg(s.ge[i],q2);s._sg(s.ch[i],(M.inverted()@Euler((tilt,0,0)).to_matrix()).to_quaternion())
    @staticmethod
    def _sg(o,q):
        if o.rotation_quaternion.dot(q)<0:q=-q
        o.rotation_quaternion=q
    def marche(s,ph,amp=.62,lev=.34,bras=True,course=0):
        """phase en radians ; course 0..1"""
        A=amp*(1+.7*course);s.bas.location=(0,0,2.02-.06-.10*course+(.09+.14*course)*abs(math.cos(ph)))
        for i,w in enumerate((-1,1)):
            a=ph+(PI if i else 0);y=-A*math.sin(a);z=max(0,math.cos(a))*(lev+.5*course);s.pied(i,(w*.42,y,z),tilt=(-.5*max(0,-math.sin(a))*(1 if z>.02 else .4)+.45*course*max(0,math.cos(a))))
            if bras:sw=-math.sin(a);s.main(i,(w*(1.42-.35*course),-.35*course+.85*A*sw*-1 -.10,.05+.75*course+.22*abs(sw)),(w*.3,.9,-.2))
        s.corps.rotation_euler[2]+=.10*math.sin(ph);s.corps.rotation_euler[1]+=.035*math.sin(ph)
def meche_(p0,p1,p2,r,n=6):return tube(courbe(p0,p1,p2,n=n),np.interp(np.linspace(0,1,2*n+1),[0,.35,1],[r*.8,r,r*.16]),8)
def cles(hs,f,plus=()):
    for h in hs:
        for o in[h.root,*h.tq,*getattr(h,'tq_extra',[])]:o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f);o.keyframe_insert('scale',frame=f)
        for o in h.q:o.keyframe_insert('rotation_quaternion',frame=f)
        for o in h.ha:o.keyframe_insert('location',frame=f)
    cle(plus,f)
if __name__=='__main__':                 # planche des personnages : python heros.py sortie.png
    V=dict(gardien=dict(taches=1,sourc='#b97a2c',bouche='sourire',so=.2),directrice=dict(cil=1,sourc='#1b1420',levre='#c4213c',iris='#4a2a3a',fard='#b05a8a',ouv=.8,bouche='sourire'),kappa=dict(bouche='rien',joue=.0,ouv=1.1,sourc='#1d2a1c'),nokken=dict(iris='#b8f0c8',blanc='#e8f6e0',ouv=.8,sa=-.3,sourc='#1f3d24',joue=0,poch=.5,bouche='triste'),draugr=dict(iris='#5fe0ff',sourc='#d9e2e6',joue=0,ouv=.7,sa=.7,bouche='rien',poch=.7))
    b=Bati();b.box(40,40,.1,mat('#e8c9b0',.8,'enduit'),(0,0,-.05));b.box(40,.2,12,mat('#e08a6c',.8,'enduit'),(0,3,6));b.fin('sol');H=[]
    for i,(n,v) in enumerate(V.items()):h=Heros(n,n,'#f6d9c4' if n=='directrice' else '#f3c19a',vis=v,mains=('ouvert','repos'),jupe=n=='directrice',taille=.72 if n=='kappa' else 1.1 if n=='draugr' else 1);h.pose(((i-2)*1.72,0,0),(2-i)*.10,i);h.main(1,(1.75,-1.0,1.6));h.tenir(0,'repos');h.peint();H.append(h)
    lumiere(dict(ciel=['#ffe6cf','#d9d4f0','#8fb4e8','#5b8fd8'],sol=((-.5,-.7,.7),'#ffe2b8',4.2,2),halo=('#fff',0,0),brume=('#fff',90,0,0),amb=.8,expo=.1));moteur(1600,900,24,False);cadre((0,-9.5,1.6),(0,0,1.0),24,f=16);S.render.filepath=sys.argv[1];bpy.ops.render.render(write_still=True)
