"""Decor et creatures de « Sans aiguilles » : la place, l'horloge colossale, sa corniche, la Trotteuse, l'aiguille-epee.
Place autour de (0,0,0) ; cadran dans le plan y=YF, centre ZC, corniche a ZL. Tout regarde vers -Y."""
from colosse import *
from costumes import *
from planches import VL,VH,vieil_email
from decor import paves,facade,lanterne,lampadaire,guirlande
YF,ZC,RD=130.,140.,26.;ZL=ZC-RD-.35;RI=18.
L_=lambda x,y,z:np.array([x,YF+y,ZL+z],float)
LA=lambda:mat('#c9963c',.30,'grain',2,.15,.2,met=1);LAG=lambda:mat('#b8862f',.38,'grain',.25,.3,.3,met=1);BLEU=lambda:mat('#23409a',.22,'grain',1.2,.06,.15,met=1,coat=.5);NOI=lambda:mat('#1f1a1c',.45)
GR={}
class groupe:
    """tout objet cree dans le bloc appartient au groupe : visible seulement dans les plans qui le demandent"""
    def __init__(s,n):s.n=n
    def __enter__(s):s.a=set(D.objects)
    def __exit__(s,*a):GR.setdefault(s.n,[]).extend(o for o in D.objects if o not in s.a and not o.hide_render)
def range_(b,n):o=b.fin(n);o.hide_render=True;return o.data
def engrenage(r,ep,n,rm=.55,ray=5):
    """roue dentee a rayons, axe Z, une seule piece"""
    h=.16*r if n<30 else 2.6*PI*r/n/2.2;P=[]
    for i in range(n):a=i*2*PI/n;d=PI/n;P+=[((r-h)*math.cos(a-d*.9),(r-h)*math.sin(a-d*.9)),((r-h)*math.cos(a-d*.5),(r-h)*math.sin(a-d*.5)),(r*math.cos(a-d*.28),r*math.sin(a-d*.28)),(r*math.cos(a+d*.28),r*math.sin(a+d*.28)),((r-h)*math.cos(a+d*.5),(r-h)*math.sin(a+d*.5))]
    P=np.array(P);k=len(P);V=[];N=[];F=[]
    I=P/np.linalg.norm(P,axis=1)[:,None]*r*rm
    for z,nz in((ep/2,1),(-ep/2,-1)):V+=[np.c_[P,np.full(k,z)],np.c_[I,np.full(k,z)]];N+=[np.tile([0,0,nz],(2*k,1))]
    for Q,s in((P,1),(I,-1)):u=(Q/np.linalg.norm(Q,axis=1)[:,None])*s;V+=[np.c_[Q,np.full(k,ep/2)],np.c_[Q,np.full(k,-ep/2)]];N+=[np.c_[u,0*u[:,0]]]*2
    i=np.arange(k);j=(i+1)%k;F=[np.stack([i,j,k+j,k+i],1),np.stack([2*k+i,3*k+i,3*k+j,2*k+j],1),np.stack([4*k+i,5*k+i,5*k+j,4*k+j],1),np.stack([6*k+i,6*k+j,7*k+j,7*k+i],1)];G=[(np.vstack(V),np.vstack(N).astype(float),np.vstack(F))]
    G.append(cyl(r*.2,r*.2,ep*1.5,28,.02));G[-1]=D3(G[-1],(0,0,-ep*.75));G+=[D3(boite(r*(rm-.1),r*.13,ep*.8,.02,1),(r*(rm+.1)/2*math.cos(a),r*(rm+.1)/2*math.sin(a),0),(0,0,a)) for a in np.arange(ray)*2*PI/ray];return G
def montre_geo(b,r=1.,h=None,lueur=0,ch=True):
    """montre a gousset, face -Y, centre a l'origine. h : (heure,minute) ou None = pas d'aiguilles"""
    La=LA()
    with b.pousse((0,0,0),(PI/2,0,0),r):
        b.met(lathe([(0,-.16),(.75,-.15),(.98,-.06),(1.03,.03),(1.0,.12),(.93,.15),(.86,.11),(0,.10)],56),La,v=0);b.met(cyl(.865,.865,.015,52,.003),lum('#ffdf92',lueur) if lueur else mat('#fbf3de',.25,coat=.8,emit=.06),(0,0,.10),v=0)
        for i in range(60):a=i*PI/30;g=i%5==0;b.met(boite(.036 if g else .012,.12 if g else .05,.006,.002,1),NOI(),(.76*math.sin(a),.76*math.cos(a),.118),(0,0,-a),v=0)
        for i in range(12):
            a=i*PI/6;b.met(D3(boite(.02,.10,.006,.002,1),(0,0,0)),NOI(),(.60*math.sin(a)-.03*math.cos(a),.60*math.cos(a)+.03*math.sin(a),.118),(0,0,-a),v=0);b.met(boite(.02,.10,.006,.002,1),NOI(),(.60*math.sin(a)+.03*math.cos(a),.60*math.cos(a)-.03*math.sin(a),.118),(0,0,-a),v=0)
        b.met(tube([(.865*math.cos(a),.865*math.sin(a),.115) for a in np.linspace(0,2*PI,49)],.016,6,False),La,v=0);b.met(sph(.055,12,(1,1,.6)),La,(0,0,.13),v=0)
        if h:
            for L,w,a in((.42,.055,(h[0]+h[1]/60)*PI/6),(.64,.035,h[1]*PI/30)):b.met(prisme([(-w*.7,-.12),(w*.7,-.12),(w*1.2,L*.62),(0,L),(-w*1.2,L*.62)],.014,.003),NOI(),(0,0,.125),(0,0,-a),v=0)
        b.met(cyl(.10,.10,.16,20,.02),La,(0,.98,0),(-PI/2,0,0),v=0);b.met(cyl(.15,.15,.12,24,.02),La,(0,1.12,0),(-PI/2,0,0),v=0)
        if ch:b.met(tube([(.20*math.cos(a),1.34+.20*math.sin(a),0) for a in np.linspace(-PI/2,1.5*PI,25)],.035,8,False),La,v=0)
def main_vers(q,pose,p,d):e=Vector((-d[0],-d[1],-d[2])).to_track_quat('Z','Y').to_euler();return D3(main_geo(q,pose),p,tuple(e))
def croissant(k=1.):
    G=[];A=np.linspace(-1.15,1.15,9);[G.append(D3(sph(1,14,(.115,.17*(1-.55*abs(a/1.15)**1.6),.15*(1-.55*abs(a/1.15)**1.6))),(.30*math.sin(a),0,.30-.30*math.cos(a)),(0,-a,0))) for a in A];V,N,F=sculpte(G,.018,2);return V*k,N,F
def passant(g,pose='marche',lueur=1.2):
    """habitant d'une piece : manteau cousu, montre au cou qui luit. pose : marche, mange, salue, porte, flotte, cause"""
    R=random.Random(g*13+5);PE=['#f3c19a','#c98a5e','#8a5638','#f0cfb0','#dca27c'][g%5];P=mat(PE,.45,'grain',.8,.05,.06,sss=.1);c=['#b8503c','#3f6f8f','#6b7f4a','#c99a3e','#7a5a86','#d8c7a4','#2f5a55','#a8495a'][g%8];c2=['#3b3a4a','#5a4636','#6b4a3a','#2c4466'][g%4]
    T=[motif(chevron,c,'#2a2024',e=1.0,sheen=.25,b=.4),motif(cotele,c,'#2e241c',e=.8,sheen=.3,b=.6),motif(rayures,c,'#efe2c6',e=1.0,b=.3)][g%3];U=motif(cotele,c2,'#17131a',e=.9,b=.6);Cr=mat('#efe2c6',.8,'toile',1,.3);N=motif(cuir,'#3a2418','#7a4a30',e=1.2,r=.42,b=.25,coat=.3);C=mat(['#3a2018','#1c1618','#a8622c','#cfcad0','#6a3a1c','#d8b05a'][g%6],.48,'bois',2,.4,.3,spec=.45);b=Bati();lon=g%3==0;fl=pose=='flotte'
    b.met(net(2.0,1.08,1.95,.16,g,.02,[(-.6,.02,.22)]),T,(0,0,3.02),v=0);b.met(net(2.08,1.18,1.5 if lon else .62,.12,g+1,.02,bas=.18 if lon else .07),T,(0,0,1.55 if lon else 1.98),v=0,c=.95);b.met(boite(.12,.06,1.7,.02,2),T,(.05,-.56,3.0),v=0,c=.75)
    for z in(3.5,3.05,2.6):bouton(b,(.05,-.60,z),LA(),.075)
    for q in(-1,1):b.met(prisme([(q*.05,3.95),(q*.50,3.98),(q*.62,3.55),(q*.10,3.10)][::q],.07,.02),T,(0,-.545,0),(PI/2,0,0),v=0,c=.72)
    b.met(tube(anneau(.62,.56,3.98,36),.13,10,False),Cr if g%2 else mat(['#c2452f','#4a7f78','#e0b04a','#5a4a8a'][g%4],.85,'maille',.8,.4),v=0)
    a0={'marche':.52,'salue':.12,'flotte':.35}.get(pose,.10)
    for i,q in enumerate((-1,1)):
        a=q*a0*(1 if g%2 else -1);k=0 if a<0 else -.55*abs(a)
        with b.pousse((q*.5,0,2.08),(a,0,q*(-.06))):
            b.met(tissu(.90,.92,1.15,.15,10,.025,1.2,g+q),U,(0,0,-.42),v=0)
            with b.pousse((0,0,-.95),(k-(.5 if fl else 0),0,0)):b.met(tissu(.86,.88,1.05,.14,10,.02,1.2,g+q+4),U,(0,0,-.30),v=0);b.met(sculpte([D3(boite(.86,.95,.42,.16,4),(0,0,-.90)),D3(sph(.42,16,(1,1.05,.62)),(0,-.36,-.95))],.05,3),N,v=0);b.met(boite(.92,1.25,.12,.05,2),mat('#1c1412',.7),(0,-.12,-1.10),v=0)
    H={'marche':[(-1.62,-.55 if g%2 else .45,1.95),(1.62,.45 if g%2 else -.55,1.95)],'mange':[(-1.62,-.1,1.95),(.34,-1.42,3.98)],'salue':[(-1.62,-.1,1.95),(1.75,-.45,5.35)],'porte':[(-.62,-1.55,2.75),(.62,-1.55,2.75)],'flotte':[(-2.25,-.55,3.7),(2.25,-.55,4.2)],'cause':[(-1.0,-1.35,3.1),(1.62,-.1,1.95)]}[pose]
    for q,h in zip((-1,1),H):
        e=np.array(h,float);s_=np.array([q*1.30,0,3.70]);m=(s_+e)/2+np.array([q*.35,.42,-.18]);P_=courbe(s_,m,e,n=8);d=P_[-1]-P_[-3];d/=np.linalg.norm(d);b.met(tube(P_,[.40]*len(P_),14),T,v=0);b.met(tube([e-d*.10,e+d*.06],[.42,.40],14),Cr,v=0);b.met(main_vers(q,'prise' if pose in('mange','porte') and not(pose=='mange' and q<0) else 'repos' if pose in('marche','mange') else 'ouvert',e+d*.10,d),P,v=0)
    b.met(cyl(.32,.32,.3,18,.02),P,(0,0,3.95),v=0);b.met(boite(1.36,1.22,1.36,.21,5),P,(0,0,4.80),v=0);b.met(sph(.10,14,(1.05,.95,.88)),P,(0,-.63,4.72),v=0,c=.93);[b.met(sph(.17,12,(.5,.9,1.25)),P,(q*.70,.05,4.78),v=0) for q in(-1,1)]
    Q=[D3(boite(1.44,1.0,.95,.2,3),(0,.20,5.05)),D3(boite(1.42,1.2,.42,.18,3),(0,.04,5.38))]+[meche_((x,-.5,5.45),(x*1.1,-.72,5.35),(x*1.12,-.68,5.12),.12) for x in np.linspace(-.62,.62,8)];ch=g%5
    if ch==1:Q+=[D3(sph(.42,16),(0,.25,5.95))]
    if ch==3:Q+=[tube(courbe((q*.68,.1,5.3),(q*.86,.1,4.6),(q*.80,.05,3.75)),np.linspace(.22,.12,21),8) for q in(-1,1)]
    if ch==2:Q+=[meche_((q*.05,-.66,4.48),(q*.36,-.78,4.44),(q*.62,-.66,4.62),.10) for q in(-1,1)]
    b.met(sculpte(Q,.045,2),C,v=0);A=mat(['#2c3a4a','#7a2f2a','#4a5a3a','#d8c08a'][g%4],.8,'toile',.9,.3,sheen=.3)
    if ch==0:b.met(lathe([(0,0),(.80,0),(.86,.10),(.80,.34),(.5,.52),(0,.58)],36),A,(0,.05,5.42),v=0);b.met(sculpte([D3(sph(.7,18,(1.05,.75,.10)),(0,-.55,5.50))],.05,2),A,v=0)
    if ch==2:b.met(lathe([(0,.04),(1.05,0),(1.12,.05),(1.0,.10),(.74,.10),(.72,.45),(.55,.66),(0,.70)],40),A,(0,.04,5.45),v=0);b.met(cyl(.745,.745,.14,40,.02),mat('#1c1412',.6),(0,.04,5.54),v=0)
    if ch==4:b.met(lathe([(0,.05),(1.35,-.06),(1.42,0),(1.2,.06),(.74,.12),(.70,.45),(.45,.60),(0,.62)],44),A,(0,.05,5.46),v=0);[b.met(sph(.11,10),mat(['#e8453c','#fff0d0','#f0b04a'][i%3],.6),(.62+.1*math.cos(i*2.1),-.42+.1*math.sin(i*2.1),5.68),v=.1) for i in range(5)]
    with b.pousse((0,-.70,3.02),(.05,0,0)):montre_geo(b,.30,(12,0) if fl else (11,59),lueur)
    for q in(-1,1):b.met(tube([(q*.04,-.70,3.42),(q*.30,-.66,3.72),(q*.52,-.40,4.0)],.022,6),LA(),v=0)
    if pose=='mange' and g!=2:b.met(croissant(1.15),mat('#c9803a',.5,'grain',2,.5,.35,coat=.2),(.05,-1.55,4.30),(0,0,.2),v=0)
    if pose=='porte':b.box(1.5,1.1,.9,motif(bois_peint,'#a8794a','#8c6238','#7a5a3a',.4,e=.7,b=.7,dist=.03,r=.62),(0,-1.62,3.2),v=0);[b.met(sph(.2,14),mat('#c8432e',.4,coat=.4),(x,-1.62+y,3.72),v=.1) for x in(-.5,-.15,.2,.52) for y in(-.3,0,.3)]
    o=b.fin('pa%d%s'%(g,pose));e={'mange':dict(ouv=.9,bouche='ouvert',bo=.5,so=.2),'salue':dict(ouv=1.1,bouche='sourire',so=.4),'flotte':dict(ouv=1.3,pup=.6,bouche='o',bo=.7,so=.8),'cause':dict(ouv=.7,bouche='ouvert',bo=.3,rx=.4)}.get(pose,[dict(ouv=.7,bouche='plat'),dict(ouv=.9,bouche='sourire',so=.2),dict(ouv=.5,bouche='coin',rx=.5)][g%3])
    p=f'{TMP}/pa{g}{pose}.png';a=(np.clip(visage.dessine(fin=1,iris=['#4f8f8a','#6b4327','#5a7f4a'][g%3],sourc=['#3a2018','#1c1618','#7a4420'][g%3],joue=.35,taches=0,**e)[::-1],0,1)*255+.5).astype('u1');visage.skia.Image.fromarray(a.copy(),visage.skia.ColorType.kRGBA_8888_ColorType,visage.skia.AlphaType.kUnpremul_AlphaType).save(p,visage.skia.kPNG);f=plan('paf',1.66,1.66,decal(p),None,(0,0,0));f.rotation_euler=(0,0,0)
    me=f.data;V=np.array([v.co for v in me.vertices])@rot(PI/2).T+[0,-.622,4.84];me.vertices.foreach_set('co',V.astype('f4').ravel());me.update();o.hide_render=f.hide_render=True;return o.data,me
def pigeon(g,w):
    """fige en plein vol ; w : battement (-1 aile basse .. 1 aile haute)"""
    b=Bati();G=mat(['#8d98a8','#c9ccd4','#6f7a8c'][g%3],.6,'grain',2,.3,.3,sheen=.2);S_=mat('#4a5464',.6);V_=mat('#4f8f7a',.3,coat=.5);b.met(sculpte([D3(sph(.15,16,(.85,1.7,.9)),(0,0,0)),D3(sph(.095,14),(0,-.27,.12)),D3(sph(.10,14,(1,1.2,1.2)),(0,-.19,.05))],.018,3),G,v=0);b.met(tube(anneau(.085,.09,0,24),.030,6,False),V_,(0,-.235,.055),(.5,0,0),v=0);b.met(tube([(0,-.35,.115),(0,-.43,.095)],[.028,.008],6),mat('#d8a07a',.5),v=0)
    for q in(-1,1):
        b.met(sph(.018,8),mat('#f0702a',.3,coat=1),(q*.075,-.30,.14),v=0)
        for k in range(7):
            u=k/6;a=w*(.75+.35*u);L=.62-.20*abs(u-.65);p0=np.array([q*.08,-.10+.17*u,.05]);d=np.array([q*math.cos(a)*(1-.35*u),.10+.55*u,math.sin(a)]);d/=np.linalg.norm(d);n=np.cross(d,[0,1,0.]);e=Vector(tuple(d)).to_track_quat('Y','Z').to_euler();b.met(D3(D3(boite(.13,L,.016,.007,1),(0,L/2,0)),(0,0,0),tuple(e)),S_ if k>4 else G,tuple(p0),v=.12)
    for k in range(-2,3):b.met(boite(.075,.30,.014,.006,1),S_ if k%2 else G,(k*.045,.36,-.01),(0,0,-k*.16),v=.1)
    for q in(-1,1):b.met(tube([(q*.05,.05,-.12),(q*.05,.10,-.20)],.012,5),mat('#d86a5a',.5),v=0)
    return b
def aiguille_geo(b,L=2.5,w=.12):
    """aiguille Breguet en acier bleui, le long de +Z, moyeu a l'origine"""
    B_=BLEU();La=LA();b.met(tube([(.13*math.cos(a),0,.13*math.sin(a)) for a in np.linspace(0,2*PI,33)],.045,10,False),La,(0,0,-.16),v=0);b.met(tube([(0,0,-.04),(0,0,.42)],[.045,.050],12),B_,v=0);corde(b,[(0,0,.0),(0,0,.40)],mat('#7a2f2a',.8,'toile',3,.4),.058,.10);b.met(D3(boite(.42,.07,.07,.03,3),(0,0,.44)),La,v=0);[b.met(sph(.055,12),La,(q*.22,0,.44),v=0) for q in(-1,1)]
    r=w*1.35;zm=L*.70
    def lame(z0,z1,w0,w1):
        V=[];F=[]
        for z,h in((z0,w0),(z1,w1)):V+=[(-h,0,z),(0,-h*.32,z),(h,0,z),(0,h*.32,z)]
        F=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)];V=np.array(V,float);Q=[];N=[];G=[]
        for f in F:n=np.cross(V[f[1]]-V[f[0]],V[f[3]]-V[f[0]]);n/=np.linalg.norm(n);G.append([len(Q)+i for i in range(4)]);Q+=[V[i] for i in f];N+=[n]*4
        return np.array(Q),np.array(N),G
    b.met(lame(.46,zm-r*.95,w*.95,w*.62),B_,v=0);b.met(tube([(r*math.cos(a),0,zm+r*math.sin(a)) for a in np.linspace(0,2*PI,41)],w*.34,10,False),B_,v=0);b.met(lame(zm+r*.95,L,w*.72,.004),B_,v=0);b.met(lame(.46,zm-r*.95,w*.985,w*.655),lum('#ffd27a',.9),(0,.006,0),v=0) if 0 else None
def arc_geo(R=2.4,a=2.5,e=.42,n=48):
    """croissant de lumiere d'un coup d'epee, plan XZ"""
    T=np.linspace(-a/2,a/2,n);w=e*np.sin((T/a+.5)*PI)**.8*(1-.35*(T/a+.5));V=[];F=[]
    for t,q in zip(T,w):V+=[(R*math.sin(t),0,R*math.cos(t)),((R-q)*math.sin(t),0,(R-q)*math.cos(t))]
    F=[[2*i,2*i+2,2*i+3,2*i+1] for i in range(n-1)];V=np.array(V);return np.vstack([V,V]),np.vstack([np.tile([0,-1.,0],(2*n,1)),np.tile([0,1.,0],(2*n,1))]),F+[[x+2*n for x in f[::-1]] for f in F]
class Trotteuse:
    """montre geante devenue bete : boitier-gueule, oeil rouge au moyeu, six pattes en aiguilles, montres volees au bout de chaines"""
    A,B_=2.0,3.1
    def __init__(s):
        s.r=vide('tro');s.c=vide('tro_c',s.r);La=LA();Fe=mat('#6d6a72',.35,'grain',1.5,.4,.3,met=1);Em=motif(vieil_email,e=.45,r=.28,b=.2,coat=.6);N=NOI();Ro=mat('#5a0f12',.5,emit=.25);b=Bati();R=1.45;D_=lambda a0,a1,r:[(0,0)]+[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(a0,a1,40)]
        with b.pousse((0,0,0),(PI/2,0,0)):
            b.met(lathe([(0,-.62),(.75,-.60),(1.25,-.42),(R,-.10),(R*1.02,.0)],64),La,v=0);[b.met(g,LAG(),(0,0,-.30),v=0) for g in engrenage(R*1.13,.16,44,.86,0)[:1]]
            # demi-boitier du haut
            b.met(tube([(R*math.cos(a),R*math.sin(a),.06) for a in np.linspace(-.12,PI+.12,44)],.13,12),La,v=0);b.met(prisme([(x*.985*R/R,y) for x,y in D_(0.02,PI-.02,R*.93)],.10,.02),Em,(0,0,.02),v=0);b.met(cyl(R*.9,R*.9,.02,48,.005),mat('#120608',.9),(0,0,-.02),v=0);b.met(cyl(.75,.75,.02,40,.005),Ro,(0,-.35,.0),v=0)
            for i in range(-15,16):a=PI/2-i*PI/30;g=i%5==0;b.met(boite(.05 if g else .014,.17 if g else .07,.012,.003,1),N,(1.20*math.cos(a),1.20*math.sin(a),.125),(0,0,a-PI/2),v=0)
            for x,y,dx,dy in((.2,.2,.55,.75),(.45,.52,.95,.38),(-.3,.3,-.62,.98),(-.42,.52,-.9,.42)):b.met(tube(courbe((x,y,.126),((x+dx)/2+.05,(y+dy)/2-.04,.126),(dx,dy,.126),n=5),.010,5),N,v=0)
            for i in range(9):x=-1.08+i*.27;b.met(prisme([(-.115,0),(.115,0),(0,-.46-.16*(i%2))],.10,.03),La,(x,.02,.04),v=.05)
            b.met(cyl(.17,.17,.30,24,.03),La,(0,R*1.0,-.05),(-PI/2,0,0),v=0);b.met(cyl(.26,.26,.24,28,.03),La,(0,R*1.17,-.05),(-PI/2,0,0),v=0);b.met(tube([(.40*math.cos(a),R*1.17+.42+.40*math.sin(a),-.05) for a in np.linspace(-PI/2,1.5*PI,33)],.075,10,False),La,v=0)
            for q,L,a in((-1,.95,1.02),(1,.80,-1.02)):b.met(prisme([(-.05,.2),(.05,.2),(.085,L*.7),(0,L),(-.085,L*.7)],.03,.008),BLEU(),(0,.30,.16),(0,0,a),v=0)      # sourcils : deux aiguilles froncees
            b.met(lathe([(.30,.0),(.42,.02),(.44,.12),(.36,.20),(.31,.18)],40),La,(0,.34,.10),v=0)
        b.fin('tro_haut',s.c);s.oe=vide('tro_o',s.c,(0,-.24,.34));b=Bati();b.met(sph(.31,32),mat('#c40c14',.08,coat=1,emit=.55),v=0);b.met(sph(.13,18,(1,.5,1)),mat('#170204',.1,coat=1),(0,-.27,0),v=0);b.met(sph(.045,10),lum('#fff',6),(-.10,-.27,.13),v=0);b.fin('tro_oeil',s.oe)
        s.ma=vide('tro_m',s.c,(0,.05,-.02));b=Bati()
        with b.pousse((0,-.05,.02),(PI/2,0,0)):
            b.met(tube([(R*math.cos(a),R*math.sin(a),.06) for a in np.linspace(PI+.10,2*PI-.10,40)],.13,12),La,v=0);b.met(prisme(D_(PI+.03,2*PI-.03,R*.93),.10,.02),Em,(0,0,.02),v=0,c=.96)
            for i in range(-14,15):a=-PI/2+i*PI/30;g=i%5==0;b.met(boite(.05 if g else .014,.17 if g else .07,.012,.003,1),N,(1.20*math.cos(a),1.20*math.sin(a),.125),(0,0,a-PI/2),v=0)
            for i in range(8):x=-.94+i*.27;b.met(prisme([(.115,0),(-.115,0),(0,.42+.14*(i%2))],.10,.03),La,(x,-.03,.05),v=.05)
        b.fin('tro_mach',s.ma);s.ch=[]
        for k,(x,L) in enumerate(((-.95,.9),(-.45,1.35),(.10,1.0),(.62,1.5),(1.05,.8))):
            o=vide('tro_ch%d'%k,s.c,(x,.10,-1.05+.25*abs(x)));b=Bati();P=[(0,0,-z) for z in np.arange(0,L,.09)]
            for i,p in enumerate(P):
                with b.pousse(p,(0,0,PI/2*(i%2))):b.met(tube([(.035*math.cos(a),0,.055*math.sin(a)) for a in np.linspace(0,2*PI,11)],.012,5,False),La,v=0)
            with b.pousse((0,0,-L-.30)):montre_geo(b,.21,((k*3)%12,k*11),1.6)
            b.fin('tro_mo%d'%k,o);s.ch.append(o)
        s.H=[];s.G=[];q=lambda n,p,l:(lambda o:(setattr(o,'rotation_mode','QUATERNION'),o)[1])(vide(n,p,l));s.anc=[(w*1.05,y,z) for w in(-1,1) for y,z in((-.15,.55),(.18,.05),(.35,-.5))]
        for k,a in enumerate(s.anc):
            h=q('tro_h%d'%k,s.c,a);g=q('tro_g%d'%k,h,(0,0,-s.A));b=Bati();b.met(sph(.20,16),La,v=0);b.met(tube([(0,0,0),(0,0,-s.A)],[.10,.075],12),Fe,v=0);b.met(tube([(.10,0,-.2),(.10,0,-s.A+.3)],.035,8),La,v=0);[b.met(tube([(.13*math.cos(t),.13*math.sin(t),-.45-t*.045) for t in np.linspace(0,8*PI,70)],.018,5,False),Fe,v=0)];b.fin('tro_cu%d'%k,h)
            b=Bati();[b.met(gg,La,(0,0,0),(PI/2,0,0),v=0) for gg in engrenage(.33,.12,14,.5,4)];L=s.B_
            with b.pousse((0,0,0),(PI,0,0)):
                b.met(tube([(0,0,0),(0,0,.5)],.06,8),BLEU(),v=0);w=.15;zm=1.05;b.met(tube([(.19*math.cos(t),0,zm+.19*math.sin(t)) for t in np.linspace(0,2*PI,33)],.055,8,False),BLEU(),v=0);V=[]
                for z0,z1,w0,w1 in((.35,zm-.2,.07,.11),(zm+.2,1.75,.10,w),(1.75,L,w,.004)):
                    V=np.array([(-w0,0,z0),(0,-w0*.4,z0),(w0,0,z0),(0,w0*.4,z0),(-w1,0,z1),(0,-w1*.4,z1),(w1,0,z1),(0,w1*.4,z1)]);F=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)];Q=[];N_=[];G=[]
                    for f in F:n=np.cross(V[f[1]]-V[f[0]],V[f[3]]-V[f[0]]);n/=np.linalg.norm(n);G.append([len(Q)+i for i in range(4)]);Q+=[V[i] for i in f];N_+=[n]*4
                    b.met((np.array(Q),np.array(N_),G),BLEU(),v=0)
            b.fin('tro_la%d'%k,g);s.H.append(h);s.G.append(g)
        s.obj=[s.r,s.c,s.oe,s.ma,*s.ch];s.q=[*s.H,*s.G]
    def pose(s,p,rz=0.,pen=0.,rou=0.,gueule=0.,t=0.,pieds=None,oeil=(0,0),k=1.,bal=1.):
        """p : centre du corps (monde) ; pieds : six points monde ; pen>0 : se penche en avant"""
        s.r.location=tuple(p);s.r.rotation_euler=(0,0,rz);s.r.scale=(k,)*3;s.c.rotation_euler=(pen,rou,0);s.ma.rotation_euler=(-.35*gueule,.05*math.sin(t*9)*gueule,0);s.ma.location=(0,.05,-.02-.62*gueule);s.oe.rotation_euler=(oeil[1],0,oeil[0]);M=rot(0,0,rz)@rot(pen,rou,0)
        for i,o in enumerate(s.ch):o.rotation_euler=(-pen+bal*.18*math.sin(t*3.1+i*1.7),-rou+bal*.22*math.sin(t*2.6+i*2.3),0)
        for i,(h,g) in enumerate(zip(s.H,s.G)):
            f=np.array(pieds[i],float);c=M.T@(f-np.array(p,float))/k;w=-1 if i<3 else 1;pl=M.T@np.array(rot(0,0,rz)@np.array([w*.55,.0,1.2]));q1,q2,_=Heros._ci(None,s.anc[i],c,s.A,s.B_,tuple(pl));Heros._sg(h,q1);Heros._sg(g,q2)
# ---------- le monde
def romain(b,t,h,m,ep=.35):
    """chiffre romain en relief, plan XZ, centre"""
    e=h*.17;f=h*.055;X=0;Q=[]
    for c in t:
        w={'I':h*.30,'V':h*.80,'X':h*.80}[c];x=X+w/2;X+=w
        if c=='I':Q+=[(boite(e,ep,h,.02,1),(x,0,0),0),(boite(h*.29,ep,f,.02,1),(x,0,h/2-f/2),0),(boite(h*.29,ep,f,.02,1),(x,0,-h/2+f/2),0)]
        else:
            a=math.atan2(h*.27*(2 if c=='X' else 1),h);L=h/math.cos(a)
            Q+=[(boite(e,ep,L,.02,1),(x-(h*.135 if c=='V' else 0),0,0),-a),(boite(e*.5,ep*.96,L,.02,1),(x+(h*.135 if c=='V' else 0),0,0),a)];Q+=[(boite(h*.26,ep,f,.02,1),(x+q*h*.27,0,s*(h/2-f/2)),0) for q in(-1,1) for s in((1,-1) if c=='X' else(1,))]
    for g,p,a in Q:b.met(g,m,(p[0]-X/2,p[1],p[2]),(0,a,0),v=0)
def nues(n=130):
    mn,_,_=nuage_m();N=[]
    for g in range(4):b=Bati();b.met(nuage(g),mn,v=0);N.append(range_(b,'nu%d'%g))
    return N
def monde_decor():
    R=random.Random(5);W_={}
    # ---- facades
    AV=['#c8483a','#2f7f78','#d9a13a','#7a4a78'];F=[];T_=[('Pain chaud','pain'),('Montres',None),('Livres',None),('Fleurs',None),('Potions',None),('Lampes',None)];CO=['#f2a83a','#c8362c','#1fa58c','#f5dfae','#2f7fc0','#e8702a','#d84a6a','#7a4ab0']
    for g in range(8):b=Bati();t=T_[g%6];facade(b,(0,0,0),0,5.6,2+g%2,CO[g],'enduit' if g%3 else 'brique',t[0] if g<6 else None,['#2f6f68','#7a2f2a','#24446a','#4a5a2a'][g%4],['#1f4f4a','#5a1f1c','#1a3050','#343f1c'][g%4],AV[g%4],['#3f7f86','#8a4a3a','#4a6a4a'][g%3],['#a8452f','#4a5f78','#8a4a5a','#3f6f68'][g%4],g=g+1,nuit=1,etal=t[1],taux=.7);F.append(range_(b,'fac%d'%g))
    W_['F']=F
    with groupe('place'):
        b=Bati();paves(b,-18.5,18.5,-18.5,19,.42,mat('#9c948a',.62,'grain',1.3,.35,.3,coat=.15),.07,3);b.box(60,120,.1,mat('#5f5850',.9,'enduit'),(0,30,-.06),v=0);b.fin('paves')
        K=0
        for i in range(19):
            th=2*PI*i/19+PI/2
            if abs((th-PI/2+PI)%(2*PI)-PI)<.33:continue
            inst(F[K%8],(18.2*math.cos(th),18.2*math.sin(th),0),th-PI/2,1.);K+=1
        for y in np.arange(23,96,5.7):
            for q in(-1,1):inst(F[K%8],(q*(6.6+.02*(y-23)),y,0),-q*PI/2,1.);K+=1
        b=Bati()
        # fontaine : l'eau est arretee en l'air
        P_=mat('#b9ad9a',.7,'grain',1,.4,.25)
        with b.pousse((-6.2,6.5,0)):
            b.met(lathe([(0,0),(2.5,0),(2.55,.18),(2.4,.24),(2.4,.62),(2.55,.70),(2.5,.80),(2.2,.80),(2.15,.45),(0,.42)],56),P_,v=0);b.met(cyl(2.16,2.16,.02,48,.001),mat('#3f8f9a',.04,coat=1,spec=.9),(0,0,.62),v=0);b.met(lathe([(0,.4),(.42,.4),(.30,.7),(.22,1.5),(.34,1.7),(1.1,1.95),(1.16,2.06),(.9,2.04),(0,1.98)],36),P_,v=0);b.met(lathe([(0,2),(.2,2),(.13,2.5),(.22,2.7),(0,2.95)],24),LA(),v=0);E_=mat('#c4ecf4',.03,coat=1,spec=1,emit=.35)
            for k in range(12):
                a=k*PI/6
                for u in np.linspace(0,1,17):
                    r=.15+2.0*u;z=2.9+1.4*u*1.0-3.65*u*u;s_=R.uniform(.022,.055)*(1+.4*u);b.met(sph(s_,8,(1,1,1.5)),E_,(r*math.cos(a+R.uniform(-.05,.05)),r*math.sin(a+R.uniform(-.05,.05)),z+R.uniform(-.06,.06)),v=0)
        for x,y in((-9,-6),(9.5,-5),(-10,9.5),(8.5,11),(-4.5,22),(4.5,22)):lampadaire(b,(x,y,0),1,3.4)
        for a,c_ in(((-10,-14.6,7.5),(9,-14.9,7.2)),((-17,3,7.4),(-6,16.4,7.8)),((17,2,7.6),(6.4,16.6,7.7)),((-6.4,24,8),(6.4,26,8.4)),((-6.4,36,9),(6.6,38,9.2))):guirlande(b,a,c_,1.6,17,0)
        # etals
        for x,y,rz,c in((7.6,2.6,-.7,'#c8483a'),(-9.6,-1.2,1.0,'#2f7f78')):
            with b.pousse((x,y,0),(0,0,rz)):
                for q in(-1,1):
                    for w in(-.7,.7):b.met(cyl(.05,.05,2.4,10,.01),mat('#7a4a2c',.6,'bois',2),(q*1.35,w,0))
                b.box(3,1.5,.12,mat('#8a5a36',.6,'bois',1.5,.4),(0,0,.95))
                for i in range(8):b.met(boite(.385,2.1,.05,.02,1),mat(c if i%2 else '#f2e6cc',.8,'toile',1),(-1.35+i*.385,-.05,2.52-.0*i),(.22,0,0),v=0)
                for i in range(46):b.met(sph(.10,12),mat(['#d8432e','#f0a93a','#8fae3a','#d86a2a'][(i//12)%4],.35,coat=.4),(-1.3+(i%12)*.235,-.55+.33*(i//12)+R.uniform(-.03,.03),1.10),v=.12)
        b.fin('mobilier')
    # ---- la ville vue d'en haut
    with groupe('ville'):
        b=Bati();b.box(900,900,.1,mat('#4a453e',.95,'enduit',.1),(0,0,-.3),v=0);b.fin('sol_ville');n=0
        for rr in range(1,40):
            r=8+rr*7.2;m=int(2*PI*r/6.3)
            for i in range(m):
                th=2*PI*i/m;x,y=r*math.cos(th),YF-10+r*math.sin(th)
                if (abs(x)<38 and y>YF-22) or abs(x)<10 and y>0 or math.hypot(x,y)<27 or y>YF+130 or R.random()<.06:continue
                inst(F[R.randrange(8)],(x,y,0),th-PI/2+R.uniform(-.07,.07),R.uniform(1.0,1.5));n+=1
        print('ville',n)
    # ---- la tour
    ST=mat('#a08a72',.8,'grain',.35,.5,.3);ST2=mat('#c4ab8a',.75,'grain',.4,.4,.25);Br=mat('#8a5f4c',.85,'brique',.22,.8,.3);Fe=mat('#3b444c',.45,'grain',.5,.3,.3,met=.7);To=mat('#2f6660',.55,'grain',.4,.4,.35,met=.35);VI=lum('#ffc873',2.2);VI2=mat('#22303c',.1,coat=.6)
    def arche(b,x,y,z,w,h,m,cad=.5):
        P=[(-w/2,-h/2),(w/2,-h/2)]+[(w/2*math.cos(a),h/2-w/2+w/2*math.sin(a)) for a in np.linspace(0,PI,14)];k=(w+2*cad)/w;P2=[(p[0]*k,p[1]*(h+2*cad)/h) for p in P];b.met(prisme(P2,.7,.05),ST2,(x,y,z),(PI/2,0,0),v=0);b.met(prisme(P,.74,.02),m,(x,y-.04,z),(PI/2,0,0),v=0);[b.box(.18,.9,h*.96,Fe,(x+q*w/6,y-.02,z)) for q in(-1,1)];[b.box(w,.9,.18,Fe,(x,y-.02,z+q*h/5)) for q in(-1,0,1)]
    with groupe('tour'):
        b=Bati();b.box(60,44,ZL-1,Br,(0,YF+22,(ZL-1)/2),v=0);b.box(66,50,12,ST,(0,YF+22,6),b=.4,v=0)
        for z in(12,45,78):b.box(63,47,1.4,ST2,(0,YF+22,z),b=.2,v=0);b.box(61.6,45.6,1.0,ST,(0,YF+22,z-1.1),b=.2,v=0)
        for x in(-29,-17.5,-6.2,6.2,17.5,29):b.box(3.2,2.4,ZL-2,ST,(x,YF-.6,ZL/2),b=.25,v=.05);[b.box(4.0,3.2,1.2,ST2,(x,YF-.8,z),b=.15) for z in(14,43,47,76,80,108)]
        for i,x in enumerate((-23.2,-11.8,0,11.8,23.2)):
            for z in(29,62,95):arche(b,x,YF-.1,z,5.2,18 if z<90 else 15,VI if (i+int(z))%3 else VI2,.7)
        b.fin('corps');b=Bati();GG=engrenage(5.2,1.1,34,.72,6);G2=engrenage(3.1,1.0,22,.66,5);G3=engrenage(1.9,.9,16,.6,5)
        for G_,x,z,m in((GG,-17.4,61,LAG()),(G2,-10.8,66.2,Fe),(G3,-12.2,56.4,LAG()),(GG,17.6,88,Fe),(G2,10.0,84.6,LAG()),(GG,6,33,LAG()),(G2,13.6,37.0,Fe),(G3,9.6,41.6,LAG()),(G2,-24,90,LAG()),(G3,-20,93.4,Fe)):[b.met(g,m,(x,YF-2.4,z),(PI/2,0,.1),v=0) for g in G_]
        for x,z0,z1 in((-3.4,14,ZL-3),(3.0,14,72),(20.6,47,ZL-3),(-26.2,12,78)):b.met(tube([(x,YF-1.2,z0),(x,YF-1.2,z1)],.42,14),LAG(),v=0);[b.met(cyl(.62,.62,.5,18,.06),LAG(),(x,YF-1.2,z)) for z in np.arange(z0+3,z1,8)]
        b.fin('rouages')
        M=[range_(maison(g),'mai%d'%g) for g in range(8)]
        for i in range(46):
            x=R.choice((-23.2,-11.8,0,11.8,23.2,-29,29,-17.5,17.5))+R.uniform(-1.4,1.4);z=R.choice((13,19,25,46.5,52,72,79.5,85,100,40))+R.uniform(-.6,.6);inst(M[i%8],(x,YF-1.9,z),0,R.uniform(.95,1.3))
        # encorbellement sous la corniche
        b=Bati();b.box(64,48,2.2,ST2,(0,YF+20,ZL-1.6),b=.2,v=0)
        for x in np.arange(-28,28.1,4):b.met(prisme([(0,0),(-9.2,0),(-9.2,-1.0),(-5.5,-2.4),(-2.6,-5.6),(0,-8.5)],1.1,.08),ST,(x,YF,ZL-.5),(PI/2,0,PI/2),v=.05)
        # etage du cadran
        b.box(66,46,60,ST,(0,YF+23.9,ZL+30),v=0) if 0 else None
        n=72;A=np.linspace(0,2*PI,n+1);V=[];N=[];FF=[]                                             # mur perce d'un rond
        for a in A:
            c,s=math.cos(a),math.sin(a);k=min(33/max(abs(c),1e-6),(33 if s>0 else 26.35)/max(abs(s),1e-6));V+=[(RD*1.0*c,YF+.3,ZC+RD*s),(k*c,YF+.3,ZC+k*s)];N+=[(0,-1,0)]*2
        for i in range(n):FF.append((2*i,2*i+1,2*i+3,2*i+2))
        b.met((np.array(V,float),np.array(N,float),FF),Br,v=0);b.box(66,30,60,Br,(0,YF+38,ZL+30),v=0)
        for q in(-1,1):
            b.box(.6,24,60,Br,(q*33,YF+12,ZL+30),v=0);b.box(4.4,3.2,60,ST,(q*31.2,YF-.4,ZL+30),b=.3,v=0);[b.box(5.2,4,1.4,ST2,(q*31.2,YF-.6,z),b=.2) for z in(ZL+1.2,ZC-8,ZC+8,ZL+58)]
        for q in(-1,1):
            for s in(-1,1):[b.met(g,LAG(),(q*26.3,YF-.5,ZC+s*(23.5 if s>0 else 20.5)),(PI/2,0,.2),v=0) for g in engrenage(4.0,.8,26,.68,6)]
        b.box(70,50,2.4,ST2,(0,YF+21,ZL+61),b=.3,v=0);b.box(68,48,1.6,ST,(0,YF+21,ZL+59.2),b=.3,v=0)
        for x in np.arange(-32,32.1,3.2):b.box(1.3,2,2.2,ST2,(x,YF-3.6,ZL+58),b=.1)
        b.box(54,36,20,Br,(0,YF+21,ZL+72),v=0)
        for x in(-18,-6,6,18):arche(b,x,YF+2.8,ZL+71,6,14,VI,.7)
        b.box(60,42,2,ST2,(0,YF+21,ZL+83),b=.3,v=0);b.met(cyl(41,1.0,56,4,.2),To,(0,YF+21,ZL+84),(0,0,PI/4),v=0);b.met(tube([(0,YF+21,ZL+138),(0,YF+21,ZL+160)],[.7,.15],12),LA(),v=0);b.met(sph(2.4,24),LA(),(0,YF+21,ZL+142),v=0)
        for q in(-1,1):b.met(cyl(4.2,4.2,22,16,.2),Br,(q*29,YF+2,ZL+60),v=0);b.met(cyl(5.4,.2,20,16,.2),To,(q*29,YF+2,ZL+82),v=0);b.met(sph(.9,14),LA(),(q*29,YF+2,ZL+102.4),v=0);b.box(1.6,.6,6,VI,(q*29,YF-2.1,ZL+72))
        b.fin('etage')
    # ---- le cadran
    with groupe('cadran'):
        b=Bati();Em=motif(vieil_email,e=.045,r=.30,b=.2,coat=.5,dist=.2);N_=mat('#17131a',.35,coat=.4);La=LAG();n=96
        for r0,r1,y,m in((RI,RD,0,Em),):
            V=[];F_=[]
            for a in np.linspace(0,2*PI,n+1):V+=[(r0*math.cos(a),YF+y,ZC+r0*math.sin(a)),(r1*math.cos(a),YF+y,ZC+r1*math.sin(a))]
            F_=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)];b.met((np.array(V,float),np.tile([0,-1.,0],(len(V),1)),F_),m,v=0)
        for r,e in((RD,.85),(RI,.55),(RD-1.9,.12)):b.met(tube([(r*math.cos(a),YF-.15,ZC+r*math.sin(a)) for a in np.linspace(0,2*PI,121)],e,14,False),La,v=0)
        for i in range(60):
            a=i*PI/30;g=i%5==0;b.met(boite(.42 if g else .16,.3,1.5 if g else 1.1,.03,1),N_,((RD-1.35)*math.sin(a),YF-.1,ZC+(RD-1.35)*math.cos(a)),(0,a,0),v=0)
        for i,t in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):
            if t=='VI':continue
            a=i*PI/6;f=PI if 3<i<9 else 0
            with b.pousse(((RI+3.35)*math.sin(a),YF-.12,ZC+(RI+3.35)*math.cos(a)),(0,a+f,0)):romain(b,t,4.6,N_)
        b.fin('anneau')
        b=Bati()                                                                                   # petit cadran des secondes, a la place du VI
        with b.pousse(tuple(L_(0,-.35,3.75))):
            b.met(lathe([(0,0),(3.2,0),(3.45,.06),(3.45,.30),(3.2,.36),(3.05,.22),(0,.20)],72),La,(0,0,0),(PI/2,0,0),v=0);b.met(cyl(3.04,3.04,.03,64,.004),mat('#123a9c',.22,'grain',.5,.25,.12,coat=.8),(0,-.20,0),(PI/2,0,0),v=0)
            for i in range(60):a=i*PI/30;g=i%5==0;b.met(boite(.07 if g else .025,.03,.36 if g else .2,.005,1),La,(2.78*math.sin(a),-.24,2.78*math.cos(a)),(0,a,0),v=0)
            b.met(cyl(.20,.20,.4,24,.03),LA(),(0,-.15,0),(PI/2,0,0),v=0)
        b.fin('petit_cadran');GE=[]
        for nom,L,w in(('hG',12.5,1.25),('mG',21.5,.85)):
            o=vide(nom,None,(0,YF-(1.5 if nom=='hG' else 2.3),ZC));b=Bati();zm=L*.68;r=w*1.45;N2=mat('#141826',.25,'grain',.4,.1,.2,met=.8,coat=.5);b.met(tube([(r*math.cos(a),0,zm+r*math.sin(a)) for a in np.linspace(0,2*PI,41)],w*.36,10,False),N2,v=0);b.met(prisme([(-w*.9,-3.2),(w*.9,-3.2),(w*.5,zm-r),(-w*.5,zm-r)],.5,.08),N2,(0,0,0),(PI/2,0,0),v=0);b.met(prisme([(-w*.7,zm+r),(w*.7,zm+r),(0,L)],.5,.05),N2,(0,0,0),(PI/2,0,0),v=0);b.met(cyl(1.7,1.7,1.0,36,.12),LAG(),(0,.5,0),(PI/2,0,0),v=0);b.fin(nom+'m',o);GE.append(o)
        W_['AIG']=GE
    with groupe('verre'):
        b=Bati();b.met(cyl(RI,RI,.2,90,.02),mat('#ffa63c',.5,'grain',.06,0,.5,emit=1.25),(0,YF+3.2,ZC),(PI/2,0,0),v=0);Si=mat('#5a3d22',.6,met=.5)
        for r,x,z,n in((7.5,-6,5,40),(5.2,6.4,6.6,30),(8.4,4.6,-7.4,44),(4.4,-8.8,-6.8,26),(3.2,.6,13.2,20),(2.6,-13.4,-.6,18)):[b.met(g,Si,(x,YF+1.6,ZC+z),(PI/2,0,r),v=0) for g in engrenage(r,.5,n,.74,6)]
        for i in range(12):a=i*PI/6;b.met(tube([(2.5*math.sin(a),YF+.4,ZC+2.5*math.cos(a)),(RI*math.sin(a),YF+.4,ZC+RI*math.cos(a))],.17,8),La,v=0)
        for r in(6.5,12.5):b.met(tube([(r*math.cos(a),YF+.4,ZC+r*math.sin(a)) for a in np.linspace(0,2*PI,81)],.17,8,False),La,v=0)
        b.fin('vitrail')
    with groupe('oeil'):
        M_,W_['pup'],W_['lueur']=iris_mat();o=vide('GO',None,(0,YF+19.6,ZC));b=Bati();b.met(sph(20,110),M_,v=0);b.fin('globe',o);W_['globe']=o;e=max((q.color_ramp.elements for q in M_.node_tree.nodes if q.type=='VALTORGB'),key=len);[setattr(e[k],'color',(*lin(c),1)) for k,c in enumerate(('#fff2b0','#ffc93a','#e8792a','#a8327a','#4a1a78','#160628'))]
        pm=mat('#6d4526',.38,'grain',.12,.9,.5,met=.75,coat=.3);W_['pau']=[]
        for q in(1,-1):p=vide('pa%d'%q,None,(0,YF+19.6,ZC));b=Bati();b.met(calotte(20.75,q*.015,q*1.5,ep=.8),pm,v=0);b.fin('pal%d'%q,p);W_['pau'].append(p)
        b=Bati();b.met(lathe([(RI+.2,0),(RI+.2,-20)],80),mat('#2a1712',.8),(0,YF,ZC),(PI/2,0,0),v=0);b.fin('orbite')
    # ---- la corniche
    with groupe('corniche'):
        from decor import dalles
        b=Bati();b.box(62,9.6,.6,ST,(0,YF-4.5,ZL-.36),v=0);R2=random.Random(2)
        for i in range(31):
            for j in range(5):b.met(boite(1.94,1.84,.16,.035,2),mat('#f0dcae' if (i+j)%2 else '#177f86',.42,'grain',1.1,.25,.2,coat=.3),(-30+i*2,YF-8.2+j*1.9,ZL-.075+R2.uniform(-.01,.01)),(0,0,R2.uniform(-.006,.006)),v=.14)
        # caisses a outils, pieces d'horlogerie
        for G_,x,y,z,r in((engrenage(1.5,.3,22,.66,5),-13.2,-.75,1.48,(PI/2-.2,0,.3)),(engrenage(1.0,.26,16,.6,5),-10.9,-.6,1.0,(PI/2-.25,0,.1)),(engrenage(1.2,.28,20,.66,5),10.4,-.8,1.2,(PI/2-.22,0,.5)),(engrenage(.8,.24,14,.6,4),12.4,-2.0,.13,(0,0,0))):[b.met(g,LA(),tuple(L_(x,y,z)),r,v=0) for g in G_]
        for x,y,s in((-15.4,-1.1,1.1),(-16.4,-2.0,.8),(9.0,-1.0,.0)):
            if s:b.box(s,s*.8,s*.8,mat('#8a5a36',.6,'bois',1.4,.4,.2),L_(x,y,s*.4),(0,0,x),.03);[b.box(s*1.03,.07,.05,LA(),L_(x,y,s*q),(0,0,x),.01) for q in(.12,.66)]
        # porte de l'atelier
        with b.pousse(tuple(L_(13.6,-.2,0))):
            for q in(-1,1):b.box(.5,.9,3.0,ST2,(q*1.15,0,1.5),b=.05)
            b.box(3.1,1.1,.45,ST2,(0,0,3.2),b=.06);b.box(1.9,.3,3.0,lum('#ffc06a',1.6),(0,.5,1.5),v=0);lanterne(b,(-1.9,-.5,2.3),1,1.0);enseigne_=texte('ATELIER',.26,.05,'poppins-700');b.met(enseigne_,LA(),(0,-.58,3.2),v=0)
        b.fin('corniche');W_['porte']=vide('porte',None,tuple(L_(12.72,-.35,0)));b=Bati();b.box(1.78,.12,2.95,motif(bois_peint,'#2f6f68','#8fb39a','#7a5a3a',.45,e=.6,b=.8,dist=.04,r=.6,plat=True),(.89,0,1.48),b=.02,v=0);[b.box(1.8,.17,.12,LA(),(.89,0,z),b=.02) for z in(.5,2.4)];b.met(sph(.08,14),LA(),(1.6,-.12,1.4),v=0);b.fin('porte_m',W_['porte'])
    with groupe('garde'):
        b=Bati()
        for x in np.arange(-29,29.1,.62):
            if abs(x-1.4)<2.6:continue                                                             # breche : la que Felix arrive
            b.met(lathe([(0,0),(.17,0),(.17,.08),(.09,.14),(.15,.34),(.09,.60),(.15,.68),(.15,.74),(0,.74)],14),ST2,(x,YF-9.0,ZL),v=.05)
        for x0,x1 in((-29.4,-1.5),(4.3,29.4)):b.box(x1-x0,.46,.18,ST2,((x0+x1)/2,YF-9.0,ZL+.82),b=.05,v=0)
        for x in(-29.4,-20,-10.5,-1.6,4.4,13,21.5,29.4):b.box(.62,.62,1.15,ST2,(x,YF-9.0,ZL+.56),b=.05);lanterne(b,(x,YF-9.0,ZL+1.16),1,1.15)
        for i in range(9):b.met(boite(R2.uniform(.2,.6),R2.uniform(.2,.5),R2.uniform(.15,.35),.05,2),ST2,(R2.uniform(-1.4,4.2),YF-8.6+R2.uniform(-.3,.5),ZL+.12),(0,R2.uniform(-.4,.4),R2.uniform(0,3)))
        b.fin('garde')
    N=nues()
    with groupe('nues'):
        for i in range(210):
            a=R.uniform(-PI,PI);r=R.uniform(60,520);x,y=r*math.cos(a),YF-20+r*math.sin(a)
            if abs(x)<46 and y>YF-34:continue
            inst(N[i%4],(x,y,56+R.uniform(-9,7)-.03*r),R.uniform(0,6),R.uniform(2.2,4.2)*(1+r/420))
    with groupe('nues_haut'):
        for i in range(34):a=R.uniform(-.5,PI+.5);r=R.uniform(250,560);inst(N[i%4],(r*math.cos(a),YF+r*math.sin(a),R.uniform(40,190)),R.uniform(0,6),R.uniform(6,11))
    W_['N']=N;return W_
