"""La vitrine n° 5 : l'umibozu. python vitrine5.py temps | essai plan[:u,u] ... | rendu [plans]   (STUDIO_TMP, LARG, HAUT, ECH)
Meme principe que vitrine7.py, avec deux lieux : 'M' le musee, 'P' le port et la mer."""
from port import *
from port import _oeil_eau
from base import _cd
import vitrine7 as V7,time,json
eclaire,cl=V7.eclaire,V7.cl;FPS=24;PLANS=[];FILE=[];DECM=[];TOUR=0.
def plan_(nom,dur,lieu,L,sub=(),son=(),hs='G'):
    def deco(f):PLANS.append(dict(nom=nom,dur=dur,lieu=lieu,L=L,sub=[list(x) for x in sub],son=[list(x) for x in son],hs=hs,f=f));return f
    return deco
def mel(A,B,u):
    m=lambda a,b:tuple(mix(x,y,u) for x,y in zip(lin(a),lin(b)));n=lambda a,b:tuple(mix(x,y,u) for x,y in zip(a,b));g=lambda k,d:mix(A.get(k,d),B.get(k,d),u)
    return dict(ciel=[m(a,b) for a,b in zip(A['ciel'],B['ciel'])],sol=(n(A['sol'][0],B['sol'][0]),m(A['sol'][1],B['sol'][1]),mix(A['sol'][2],B['sol'][2],u),3),halo=(m(A['halo'][0],B['halo'][0]),mix(A['halo'][1],B['halo'][1],u),mix(A['halo'][2],B['halo'][2],u)),astre=n(A['astre'],B['astre']),brume=(m(A['brume'][0],B['brume'][0]),*n(A['brume'][1:],B['brume'][1:])),brume_s=m(A['brume_s'],B['brume_s']),amb=g('amb',1),expo=g('expo',0),lampes=g('lampes',1),etoiles=g('etoiles',0),contre=(n(A['contre'][0],B['contre'][0]),m(A['contre'][1],B['contre'][1]),mix(A['contre'][2],B['contre'][2],u)))
NU=NUITP;GROS=dict(NUITP,sol=((-.62,-.62,.45),'#a9d3e6',2.0,3),amb=.62)             # gros plans du geant : plus sombre
NM=dict(V7.NUIT,amb=.60,expo=.55);MA=V7.MATIN
BX,BY=0.,120.;GX,GY,GR=0.,152.,7.                                                    # barque ; geant
def monde():
    global MO,AN,G,P_ORT,U,u_,MA_,SE,SP,TO,BA,LA,RA,EY,TRU,LFB,TRP,HS,PLUS,PET
    _o=V7.musee
    def m():n0=set(D.objects);r=_o();DECM[:]=[o for o in D.objects if o not in n0];return r
    V7.musee=m;V7.monde();G=V7.G;HS=V7.HS;P_ORT=port();U,u_=Umi('U'),Umi('u',True);MA_=main_umi('H');MO=main_umi('HO',1.);(SE,AN),SP,TO=seau('se'),serpilliere('sp'),tonneau('to');BA,LA=barque('ba');RA=[rame('r0'),rame('r1')];LFB=lampe('#ffb35c',0,(0,0,0),.08);TRU,_=traces_rue()
    EY=[]
    for i in(0,1):o=disque('oeil_eau',1,(0,1,.0),_oeil_eau,2.0);o.name='oe_eau%d'%i;o.rotation_euler=(0,0,0);EY.append(o)
    b=Bati();[trace(b,(0,0,.0),1.,0,mat('#1c3a40',.05,coat=1,spec=.9))];TRP=b.fin('trace_seule')
    PLUS=V7.PLUS+[U.r,u_.r,MA_,MO,SE,AN,SP,TO,BA,LA,*RA,*EY,LFB,P_ORT['lune'],P_ORT['soleil'],TRP]+[o for x in(U,u_) for q in x.oe for o in(q[0],q[1],*q[2])]
ACC=lambda:[U.r,u_.r,MA_,MO,SE,SP,TO,BA,*RA,*EY,TRP]
def neutre(p):
    V7.neutre(p['hs']);V7.TOR.hide_render=True;M=p['lieu']=='M'
    for o in DECM:o.hide_render=not M
    for o in P_ORT['tout']:o.hide_render=M
    if not M:V7.PAN.hide_render=V7.TRA.hide_render=True;[voir(o,False) for o in(V7.PAN,)]
    else:voir(V7.PAN,True);D.objects['voile5'].hide_render=False
    TRU.hide_render=M
    for o in ACC():voir(o,False);o.location=(0,0,-90);o.scale=(1,1,1);o.rotation_euler=(0,0,0)
    LFB.data.energy=0;LFB.hide_render=True;P_ORT['lune'].hide_render=M;P_ORT['soleil'].hide_render=True;P_ORT['lune'].location=(62,430,128);G.cas.rotation_euler=(0,0,0);AN.rotation_euler=(0,0,0);P_ORT['fi'].met(0)
def met(o,p,r=(0,0,0),k=1.):
    if o.hide_render or any(c.hide_render for c in o.children):voir(o,True)
    o.location=p;o.rotation_euler=r;o.scale=(k,k,k) if isinstance(k,(int,float)) else k
hm=lambda x,y,t,k=1.,Gx=None:float(P_ORT['mer'].h(np.float64(x),np.float64(y),t,k,Gx))
def mer(c,t,k=1.,Gx=None,ec=.5,cercles=()):FILE.append(lambda:P_ORT['mer'].met(c,t,k,Gx,ec,cercles))
def jets(t,J):FILE.append(lambda:P_ORT['go'].met(t,J))
def filet(t,*a,**k):FILE.append(lambda:P_ORT['fi'].met(t,*a,**k))
def bateau(x,y,rz,t,k=1.,Gx=None,feu=55,dz=0,rl=0):
    """pose la barque sur la vague ; rend le passage repere barque -> monde"""
    c,s=math.cos(rz),math.sin(rz);f=lambda a,b:hm(x+a*c-b*s,y+a*s+b*c,t,k,Gx);z=(f(0,1.4)+f(0,-1.4)+f(.6,0)+f(-.6,0))/4+dz;rx=math.atan2(f(0,1.4)-f(0,-1.4),2.8)*.8;ry=-math.atan2(f(.6,0)-f(-.6,0),1.2)*.5+rl;met(BA,(x,y,z),(rx,ry,rz));LA.rotation_euler=(-rx+.05*math.sin(t*2.2),-ry+.08*math.sin(t*1.7),0);R=np.array(Euler((rx,ry,rz)).to_matrix())
    L=lambda a,b,d=0:tuple(R@np.array([a,b,d],float)+[x,y,z]);LFB.hide_render=feu<=0;LFB.data.energy=feu;LFB.location=L(0,1.02,1.62);return L
def dedans(L,rz,a=0,b=.15,assis=True,t=0,pieds=(-1.5,.72),**k):
    """gardien dans la barque ; rz : ou il regarde (0 = -Y)"""
    p=L(a,b,-.20 if assis else .06);G.pose(p,rz,t,**k)
    if assis:[G.pied(i,(q*.5,*pieds)) for i,q in enumerate((-1,1))]
def geant(z,t,x=GX,y=GY,R=GR,rz=0,**v):
    met(U.r,(x,y,z),(0,0,rz),R);U.visage(**v);FILE.append(lambda:U.visage(**v))
def petit(p,rz=0,k=.36,**v):met(u_.r,(p[0],p[1],p[2]+2.36*k),(0,0,rz),k);u_.visage(**v);FILE.append(lambda:u_.visage(**v))
def vers_main(h,P,pen=0):
    """point du monde -> repere du buste"""
    a=h.root.rotation_euler[2];d=(np.array(P,float)-np.array(h.root.location))/h.root.scale[0];c,s=math.cos(a),math.sin(a);v=np.array([d[0]*c+d[1]*s,-d[0]*s+d[1]*c,d[2]-h.bas.location[2]]);p=h.corps.rotation_euler[0];c,s=math.cos(p),math.sin(p);return(v[0],v[1]*c+v[2]*s,-v[1]*s+v[2]*c)
def tient(h,i,P,m='prise',**k):h.tenir(i,m);h.main(i,vers_main(h,P),**k)
def balai(bas,haut):
    """manche de bas vers haut ; rend f(q) point a la distance q"""
    b,h=np.array(bas,float),np.array(haut,float);d=(h-b)/np.linalg.norm(h-b);met(SP,tuple(b),Vector(d).to_track_quat('Z','Y').to_euler());return lambda q:tuple(b+d*q)
def seau_main(i,P,r=(0,0,0),**k):met(SE,(P[0],P[1],P[2]-.535),r);tient(G,i,P,**k)
S0=lambda y:RUE(y)+.02
CASC=[tuple(_) for _ in np.c_[np.sin(np.linspace(-1.9,1.9,26))*1.02,-np.cos(np.linspace(-1.9,1.9,26))*.96,-.05-.25*np.cos(np.linspace(0,9,26))]]
def cascade(z,n=420,R=GR,r=.042,x=GX,y=GY,f=1.):return dict(o=[(x+a*R,y+b*R,z+c*R) for a,b,c in CASC],n=int(n*1.7),v=(0,-.8,0),e=(.5,.5,.4),vie=1.3,r=r*f,g=9.8)
# ================= LES PLANS =================
@plan_('surgit',1.9,'P',GROS,[(.05,'« DONNE-MOI »'),(.95,'« UN TONNEAU. »')],[(0,'impact',1),(0,'cascade',1),(0,'grondement',1),(.95,'grave',1)])
def _(u,s,t):
    e=outC(u*1.15);z=mix(3.2,8.6,e);g=(GX,GY,13,mix(1.6,.7,u));geant(z,t,ouv=ss(.10,.24,u),pup=mix(1.0,.55,ss(.25,.5,u)),ry=-.55,rx=0,go=.10+.62*ss(.40,.60,u)*(1-.35*math.sin(s*9)**2),sou=.62,lueur=0.46);mer((0,124),t,1.15,g,.8);jets(t,[cascade(z,700),dict(o=[(a*13,GY-9,.4) for a in np.linspace(-1,1,14)],n=300,v=(0,-2,4.5),e=(1.5,1,1.6),vie=1.0,r=.07)])
    L=bateau(.4,121,PI,t,1.15,g,70);dedans(L,PI,0,.15,t=t,tete=(.35*ss(.1,.5,u),0,0));G.mine();G.main(0,(-1.5,-.7,.5));G.main(1,(1.5,-.7,.5));LFB.location=L(0,1.05,1.6)
    cadre((2.0-.5*u,mix(114.2,113.0,u),1.5),(.4,136,mix(6.2,8.6,e)),62,roll=.03*math.sin(s*3),f=9,t=t,net=9,tremble=.35)
@plan_('donne',1.45,'P',GROS,[(.05,'Tu le donnes ?'),(.75,'Il te noie avec.')],[(0,'whoosh',.8),(.45,'cascade',1.2),(.5,'impact',.8)])
def _(u,s,t):
    g=(GX,132,7,.5);e=back(ss(.12,.45,u));mer((0,120),t,1,g,.8);geant(9.4,t,y=133,ry=-.8,pup=.55,go=.25,sou=.7,lueur=.4);L=bateau(0,120,.25,t,1,g,60,dz=-.12*ss(.5,1,u),rl=.12*math.sin(s*9)*ss(.4,.6,u));dedans(L,PI+.2,t=t,tete=(.5,0,0),pen=-.1);tient(G,0,L(-.55,-.1,1.65),'ouvert');tient(G,1,L(.55,-.1,1.65),'ouvert');G.mine()
    P=np.array((1.2,121.6,7.2));met(MO,tuple(P+[.35,.55,.35]),(.25,0,-.25),1.75);a=mix(.2,2.25,e);met(TO,tuple(P),(a*.95,0,.15),1.15);k=ss(.33,.40,u);filet(t,*((tuple(P+[-.1,-.95,-.35]),(-.95,-1.0,-.6),.62,1.05,ss(.33,.60,u)) if k>0 else ()));jets(t,[dict(o=[tuple(P+[x,-.95,-.6]) for x in(-.5,-.25,0,.25,.5)],n=int(700*k)+1,v=(-.9,-.9,-.5),e=(.9,.8,1.0),vie=1.05,r=.035),dict(o=[L(x,y_,.9) for x in(-.6,0,.6) for y_ in(-.3,.3)],n=int(1300*ss(.52,.62,u))+1,v=(0,-.5,3.4),e=(3.2,3.2,2.2),vie=.8,r=.032)])
    cadre((-2.4,113.2,1.6),(.35,121,mix(4.6,3.9,u)),66,roll=-.05,f=9,t=t,net=7.5,tremble=.4)
@plan_('refuse',1.35,'P',GROS,[(.05,'Tu refuses ?'),(.68,'Il te noie sans.')],[(0,'whoosh',.9),(.6,'impact',1.3),(.62,'cascade',1.3),(.62,'bois',1)])
def _(u,s,t):
    e=ss(.12,.46,u)**2.2;c=ss(.46,.50,u);g=(0,120,2.4,1.3*c*math.exp(-(s-.62)*1.6) if s>.62 else 0);mer((0,120),t,1,g if c else None,.8);geant(9.0,t,y=135,ry=-.75,pup=.5,go=.7*ss(.2,.4,u),sou=.35,inc=-.5,lueur=0.50);L=bateau(0,120,.35,t,1,None,50*(1-c),dz=-1.1*c-1.2*ss(.5,1,u),rl=1.1*c);dedans(L,PI,t=t,tete=(.4,0,0));G.mine()
    if c:voir(G.root,True);G.root.location=(-1.7-1.8*(u-.46),118.6-3*(u-.46),.3+5*(u-.46)*2.2-17*(u-.46)**2);G.root.rotation_euler=(1.1+3*u,2*u,1);
    met(MO,(0,120.4,mix(12,.6,e)-.6*ss(.5,1,u)),(mix(.75,.15,e),0,0),2.5);jets(t,[dict(o=[(2.0*math.cos(a),120+2.0*math.sin(a),.2) for a in np.linspace(0,6.2,24)],n=2500,v=(0,-.6,6.6),e=(4.4,4.4,4.6),vie=1.4,r=.026,coup=1,depuis=t-s+.62)]);k=(1-e)*.0+.35*math.exp(-abs(s-.66)*6)*(s>.6);cadre((-2.0+k*math.sin(s*90)*.3,112.4,1.9+k*math.cos(s*77)*.3),(.1,121,mix(4.6,3.2,e)),64,roll=.04,f=9,t=t,net=7.6,tremble=.5)
@plan_('question',1.6,'P',GROS,[(.05,'Personne ne trouve'),(.80,'la bonne réponse.')],[(0,'grondement',1),(.75,'dents',.9)],'')
def _(u,s,t):
    mer((0,146),t,1,(GX,GY,13,.4),.6);geant(8.2,t,rx=.6*math.sin(s*2.2)*(1-ss(.4,.5,u)),pup=mix(.95,.38,ss(.42,.52,u)),ry=-.15,go=mix(.12,.95,ss(.45,.85,u)),sou=mix(.4,.7,u),lueur=mix(.25,.62,ss(.4,.6,u)));jets(t,[cascade(8.2,500,r=.05)]);cadre((mix(-1.8,0,u),mix(126.0,132.5,ss(0,1,u)),6.2),(0,152,mix(9.0,8.3,u)),50,roll=mix(.05,0,u),f=16,t=t,tremble=.3)
@plan_('retour',2.1,'P',NU,[(.45,'Trois heures plus tôt.')],[(0,'rembobine',1),(.1,'vent',1),(1.2,'cloche',.7)],'')
def _(u,s,t):
    e=ss(0,.92,u);e=e*.55+.45*outC(u);y=mix(26,-40,e);z=mix(2.6,15.6,e)+3.2*math.sin(PI*e);mer((0,30),t,.8);jets(t,[]);TRU.hide_render=True;cadre((mix(.6,.4,e),y,z),(0,mix(-4,-64,ss(0,.7,u)),mix(5,21,e)),mix(74,60,e),roll=.10*math.sin(PI*u),f=16,t=t,tremble=.1)
@plan_('cinqvide',1.75,'M',NM,[(.05,'La vitrine cinq'),(.85,'est vide.')],[(0,'coup',.8),(.85,'coeur',1),(0,'gouttes',.8)])
def _(u,s,t):
    o=D.objects['vit5'];V5=D.objects['voile5'];V5.scale=(1.16,1.16,.09);V5.location=(0,-.12,.04);V7.TRA.hide_render=False;G.pose((-.15,18.7,0),-1.05,t,tete=(.02,-.25,0),resp=.7);f=balai((.05,18.0,.02),(.0,18.18,1.6));tient(G,1,f(1.25));seau_main(0,(-.50,19.15,.86));G.mine(ouv=.62*cl(t,1),bouche='plat',poch=.8,rx=-.3,sa=.1);eclaire(KEY(),(-1.2,16.6,4.4),(-2.6,18,.8),'#bfeaf5',170,1.0);eclaire(RIM(),(1.4,16.4,3.0),(-.2,18.6,1.4),'#ffc27a',130,1.0);cadre((mix(1.2,.9,u),mix(13.7,14.1,u),1.75),(-1.0,18.45,1.70),62,f=9,t=t,net=4.8)
KEY=lambda:V7.KEY
RIM=lambda:V7.RIM
@plan_('trempe',1.8,'M',NM,[(.05,'Et mon sol'),(.75,'est TREMPÉ.')],[(.05,'gouttes',1),(.72,'poc',1)])
def _(u,s,t):
    V7.TRA.hide_render=False;met(TRP,(.4,14.6,.02),(0,0,-.3),.30);G.pose((.35,16.2,0),0,t,pen=.10,tete=(-.42,0,.03*math.sin(s*3)),resp=.6);f=balai((-.5,15.75,.02),(-.42,16.0,1.6));tient(G,0,f(1.25));G.main(1,(1.55,-.35,.35),(1,.6,.2));G.mine(ouv=.5*cl(t,2),ry=.6,bouche='triste' if u>.42 else 'plat',poch=.9,sa=.35*ss(.4,.5,u),so=-.2);eclaire(KEY(),(-1.4,13.9,3.4),(.35,16.2,1.0),'#bfeaf5',95,1.0);eclaire(RIM(),(2.0,18.0,3.2),(.35,16.2,1.4),'#ffc27a',130,.8);cadre((.62,mix(13.0,13.25,u),.98),(.25,16.1,.98),56,f=6,t=t,net=2.7)
@plan_('perce',2.7,'M',NM,[(.05,'Mon seau est percé.'),(.95,'J’en ai demandé un neuf.'),(1.95,'REFUSÉ.')],[(.05,'zinc',1),(.95,'soupir',.8),(1.92,'tampon',1.2)])
def _(u,s,t):
    e=back(ss(.02,.12,u));b=ss(.64,.72,u);G.pose((0,10.0,0),0,t,tete=(.02,0,-.05*e+.12*b),resp=.8);z=mix(1.05,1.585,e)-.52*b;y=mix(9.50,9.44,e)-.05*b;met(SE,(mix(-.09,-.25,b),y,z),(-PI/2+PI+.35*b,0,.2*b),1.0);AN.rotation_euler=(1.75,0,0);tient(G,0,(-.36-.1*b,y+.12,z-.12),'prise');tient(G,1,(.24,y+.12,z-.14) if b<.5 else (.62,9.5,.95),'prise' if b<.5 else 'repos')
    G.mine(ouv=(1.25 if s<.9 else .7)*cl(t,.4) if b<.5 else .42,pup=.9,rx=(.7*math.sin(s*5) if s<.9 else 0),bouche='plat' if b<.5 else 'triste',poch=1,sa=.1 if b<.5 else -.1,so=0);eclaire(KEY(),(-1.5,7.4,2.9),(0,10,1.4),'#cdeef6',95,1.2);eclaire(RIM(),(1.8,12,3.0),(0,10,1.5),'#ffc27a',150,.9);cadre((.10,mix(8.05,8.18,u),1.60),(.02,10,1.50),42,f=4.5,t=t,net=1.65)
@plan_('sort',2.0,'P',NU,[(.05,'Alors il suit les traces.'),(1.05,'Il nettoie.')],[(0,'vent',.7),(.1,'frotte',1),(1.0,'frotte',1),(0,'musique',1)])
def _(u,s,t):
    y=-54+3.2*u;w=math.sin(s*9);mer((0,30),t,.8);jets(t,[]);G.pose((-.25,y,S0(y)),PI+.15,t,pen=.18,tete=(-.35,0,.05*w));[G.pied(i,(q*.45,-.35*math.sin(s*6+i*PI),.10*max(0,math.cos(s*6+i*PI)))) for i,q in enumerate((-1,1))];f=balai((.12+.30*w,y+.95,S0(y+.95)+.04),(-.15,y+.18,S0(y)+1.32));tient(G,0,f(1.35));tient(G,1,f(.95));G.mine(ouv=.55,bouche='plat',poch=.9,ry=.5);eclaire(RIM(),(-2.4,y-2.4,S0(y)+3.4),(-.2,y,S0(y)+1.1),'#ffc27a',160,.9);eclaire(KEY(),(2.6,y+4,S0(y)+3),(-.2,y,S0(y)+1),'#a8dcea',90,1.4)
    cadre((1.75,y-4.6+.3*u,S0(y)+2.75),(-.95,y+7,S0(y+7)+1.5),62,f=8,t=t,net=4.5)
@plan_('taille1',1.2,'P',NU,[(.05,'Pointure 38.')],[(0,'frotte',1),(.05,'ting',.7)])
def _(u,s,t):_taille(-49.5,u,s,t,3.6)
@plan_('taille2',1.2,'P',NU,[(.05,'Pointure 112.')],[(0,'frotte',1),(.05,'ting',.8)])
def _(u,s,t):_taille(-33.5,u,s,t,6.2)
def _taille(y0,u,s,t,h):
    y=y0+1.3*u*h/4;w=math.sin(s*10);mer((0,30),t,.8);jets(t,[]);n=PI+.1;G.pose((-.75,y-.5,S0(y-.5)),n,t,pen=.22,tete=(-.4,0,.05*w));f=balai((.0+.38*w,y+.35,S0(y+.35)+.05),(-.62,y-.32,S0(y)+1.28));tient(G,0,f(1.35));tient(G,1,f(.95));G.mine();[G.pied(i,(q*.45,-.35*math.sin(s*7+i*PI),.10*max(0,math.cos(s*7+i*PI)))) for i,q in enumerate((-1,1))];eclaire(KEY(),(-2.6,y-1,S0(y)+4),(0,y,S0(y)),'#ffc27a',190,.8);cadre((.15,y-1.3,S0(y)+h),(-.18,y+.9,S0(y+.9)),60,roll=.10-.06*u,f=11,t=t)
@plan_('taille3',2.2,'P',NU,[(.55,'Pointure… MAISON.')],[(0,'whoosh',1),(.55,'grave',1),(.5,'impact',.8)])
def _(u,s,t):
    e=ss(.05,.75,u);y=-13.2;w=math.sin(s*10);mer((0,30),t,.8);jets(t,[]);G.pose((-.6,y,S0(y)),PI,t,pen=.2,tete=(-.35,0,0));f=balai((.1+.38*w,y+.85,S0(y+.85)+.06),(-.45,y+.15,S0(y)+1.3));tient(G,0,f(1.35));tient(G,1,f(.95));G.mine();eclaire(KEY(),(-1.6,y-2,S0(y)+3.4),(-.5,y,S0(y)+.8),'#ffc27a',170,.8);cadre((mix(.2,.6,e),mix(y-3.0,-31,e),S0(y)+mix(3.6,24,e)),(0,mix(y+1.2,-2.5,e),mix(S0(y),2.4,e)),mix(56,48,e),roll=mix(.12,-.03,e),f=11,t=t,tremble=.08)
@plan_('regard',1.5,'P',NU,[(.55,'Ah.')],[(.05,'silence',1),(.5,'poc',1)])
def _(u,s,t):
    y=-1.6;mer((0,30),t,.8);jets(t,[]);v=ss(.18,.32,u);G.pose((0,y,S0(y)+.02),PI,t,pen=.04,tete=(mix(-.30,.06,v),0,.04),resp=.8);f=balai((-.62,y+.42,S0(y)+.02),(-.5,y+.25,S0(y)+1.6));tient(G,1,f(1.3));seau_main(0,(.62,y+.10,S0(y)+.80));G.mine(ouv=mix(.45,.9,v)*cl(t,1.2),ry=.6*(1-v),bouche='plat',poch=.9,so=.35*ss(.4,.5,u),sod=-.1);eclaire(KEY(),(-1.7,y+3.0,S0(y)+2.6),(0,y,S0(y)+1.4),'#c4ecf5',95,1.2);eclaire(RIM(),(1.6,y-2.0,S0(y)+2.8),(0,y,S0(y)+1.5),'#ffb867',170,.8);cadre((.12,y+mix(2.05,1.85,u),S0(y)+1.42),(0,y,S0(y)+1.40),46,f=3.2,t=t,net=1.75)
@plan_('jetee',2.2,'P',NU,[(.10,'Elles finissent'),(.95,'dans la mer.')],[(0,'vagues',1),(.1,'vent',.8),(.2,'bois',.4)])
def _(u,s,t):
    y=20.2;mer((0,30),t,1.);jets(t,[]);met(TRP,(0,17.2,1.42),(0,0,PI),2.5);G.pose((-.35,y,1.41),PI,t,tete=(.02,.1*math.sin(s),0),resp=1);f=balai((.28,y+.05,1.42),(.18,y+.05,3.0));tient(G,0,f(1.25));seau_main(1,(-.98,y-.05,2.22));G.mine();eclaire(KEY(),(-2.5,y-2.5,4.4),(-.3,y,2.4),'#ffc27a',110,1.);e=outC(u);cadre((mix(1.25,.9,e),mix(14.3,15.3,e),mix(2.7,2.3,e)),(.6,60,mix(10.5,13.5,e)),62,f=11,t=t,net=6.5,tremble=.1)
@plan_('contrat',1.5,'P',NU,[(.05,'« C’est dans'),(.70,'mon contrat. »')],[(0,'soupir',1),(.7,'pince',.5),(0,'vagues',.7)])
def _(u,s,t):
    y=21;mer((0,10),t,1);jets(t,[]);G.pose((0,y,1.41),PI,t,tete=(mix(.05,-.12,ss(.3,.5,u)),.1,.06),haut=-.05*ss(.1,.3,u)+.02,resp=1.4);f=balai((-.55,y+.25,1.42),(-.45,y+.15,3.0));tient(G,1,f(1.3));seau_main(0,(.62,y+.10,2.2));G.mine(ouv=(.5 if u<.5 else .38)*cl(t,.6),bouche='triste',poch=1,sa=-.2,so=-.1);eclaire(KEY(),(1.8,y+2.8,4.2),(0,y,2.8),'#c4ecf5',100,1.2);eclaire(RIM(),(-1.9,y-2,4.4),(0,y,2.9),'#ffb867',170,.8);cadre((-.45,y+2.5,2.62),(.03,y,2.68),47,f=3.4,t=t,net=2.3)
def ramer(L,rz,s,t,om=5.2,b=.15):
    a=s*om;d=.30*math.sin(a);lv=.16*max(0,math.cos(a));dedans(L,rz,0,b,t=t,pen=.10+.16*math.sin(a),tete=(.08,0,0))
    c=math.cos(rz-0);sg=1 if abs(((rz-BA.rotation_euler[2]+PI)%(2*PI))-PI)<1 else -1
    for i,q in enumerate((-1,1)):
        H=np.array(L(sg*q*.30,b+sg*(-.62+d*.55),.86-.10*math.cos(a)));P=np.array(L(sg*q*.80,b+sg*(-.50),.70));v=P-H;v/=np.linalg.norm(v);met(RA[i],tuple(H+v*.0),Vector(v).to_track_quat('Z','Y').to_euler());RA[i].location=tuple(H+v*.70);tient(G,i,tuple(H))
@plan_('rame',1.7,'P',NU,[(.05,'Il rame.'),(.85,'Longtemps.')],[(0,'rame',1),(.6,'rame',.9),(1.2,'rame',1),(0,'vagues',.6)])
def _(u,s,t):
    y=70+3*u;mer((0,74),t,.9,None,.5,[(0,y-2.2-1.2*k,.4+.5*k,.5-.12*k) for k in range(3)]);jets(t,[dict(o=[(q*1.9,y+.1,.1) for q in(-1,1)],n=50,v=(0,0,1.0),e=(.4,.4,.4),vie=.5,r=.025)]);L=bateau(0,y,PI,t,.9);ramer(L,0,s,t);G.mine(ouv=.5*cl(t),bouche='plat',poch=1);eclaire(KEY(),(-2.4,y-3.2,3.2),(0,y,1.0),'#c4ecf5',90,1.4);cadre((mix(-3.4,-2.6,u),y-5.4,mix(1.0,1.5,u)),(.7,y+3,3.0),56,f=9,t=t,net=6,tremble=.2)
@plan_('dessous',2.5,'P',dict(NU,brume=('#2c5a66',40,.3,.5),amb=.55),[(.10,'Rien à signaler.')],[(0,'rame',.8),(.1,'sifflote',.8),(1.25,'silence',1),(1.3,'baleine',1),(1.35,'coeur',1)])
def _(u,s,t):
    y=100+1.4*u;mer((0,y),t,.85,None,.35,[(0,y-2.4-1.1*k,.4+.6*k,.35-.09*k) for k in range(3)]);jets(t,[]);L=bateau(0,y,PI,t,.55,feu=80);ramer(L,0,s,t,5.2*(1 if u<.72 else .0));G.mine();o=ss(.46,.58,u)*(1-.96*ss(.80,.83,u)*(1-ss(.85,.88,u)));k=mix(4.6,5.0,u)
    for i,q in enumerate((-1,1)):met(EY[i],(q*3.6,y+.6,.62 if o>.03 else -60),(0,0,0),(k*.62,k*.62*max(.02,o),1))
    e=ss(0,1,u);cadre((.3,y-1.2,mix(9.5,24,e)),(0,y+.3,0),52,roll=mix(.25,.02,e),f=16,t=t,tremble=.08)
@plan_('derriere',2.0,'P',GROS,[(.05,'« Il y a quelqu’un ? »')],[(0,'poc',.4),(.7,'grondement',1),(.75,'cascade',.7)])
def _(u,s,t):
    e=ss(.30,1,u);z=mix(-10,3.6,e);g=(GX,GY-10,10,.5*e);mer((0,124),t,.8,g,.6);geant(z,t,y=GY-10,R=6.2,ouv=ss(.62,.72,u),pup=.45,ry=-.6,go=0,sou=.5,lueur=0.59);jets(t,[cascade(z,600,6.2,y=GY-10)] if e>.05 else []);L=bateau(0,120,0,t,.8,g);dedans(L,0,0,-.1,t=t,tete=(.06,.45*math.sin(s*2.3),0));tient(G,0,L(-.55,-.45,1.35),'ouvert');G.main(1,(1.5,-.7,.1));G.mine(ouv=.62*cl(t,1.5),rx=.8*math.sin(s*2.3),bouche='o' if s<.75 else 'plat',bo=.3,poch=.9,so=.2);eclaire(KEY(),(-1.8,116.6,3.0),(0,120,1.4),'#c4ecf5',110,1.3);cadre((.55,116.3,1.15),(.25,122,mix(2.0,2.55,e)),58,f=5.6,t=t,net=3.7,tremble=.25)
@plan_('geant',2.2,'P',GROS,[],[(0,'cascade',1.3),(0,'grondement',1.2),(.35,'impact',1)])
def _(u,s,t):
    e=outC(u*1.05);z=mix(2.5,9.5,e);g=(GX,GY,13,mix(1.3,.6,u));mer((0,124),t,1.1,g,.8);geant(z,t,ouv=.95,pup=.5,ry=-.5,go=.05+.12*u,sou=.55,lueur=0.50);jets(t,[cascade(z,1000)]);L=bateau(0,121,PI,t,1.1,g,80);dedans(L,PI,0,.2,assis=False,t=t,tete=(.45*ss(.1,.4,u),0,0));G.mine();cadre((mix(-6.5,-3.6,u),mix(108,106,u),mix(.9,1.9,u)),(.0,140,mix(6.5,8.4,e)),60,roll=.04,f=11,t=t,net=15,tremble=.3)
@plan_('exige',1.7,'P',GROS,[(.10,'« UN… TONNEAU. »')],[(0,'grave',1.2),(.1,'grondement',1),(1.0,'grave',.7)],'')
def _(u,s,t):
    mer((0,146),t,1,(GX,GY,13,.4),.6);w=abs(math.sin(s*5.2));geant(9,t,pup=.42,ry=-.75,go=.18+.62*w,sou=.45,larg=1.02,lueur=0.55,inc=-.3);jets(t,[cascade(9,600,r=.05)]);cadre((-3.6+.6*u,138.0,3.4),(.3,152,8.3),56,roll=-.06,f=16,t=t,tremble=.3)
@plan_('formulaire',2.0,'P',GROS,[(.05,'« Vous avez rempli'),(.95,'le formulaire ? »')],[(0,'silence',1),(.05,'poc',.7),(.95,'papier',1)])
def _(u,s,t):
    g=(GX,GY,13,.4);mer((0,120),t,1,g,.6);jets(t,[dict(o=[(a,119,5) for a in np.linspace(-2,2,9)],n=120,v=(0,0,0),e=(.4,1,.4),vie=1.2,r=.02)]);L=bateau(0,120,PI,t,1,g);dedans(L,PI,0,0,assis=False,t=t,tete=(.38,0,.06),resp=.8);seau_main(0,L(-.62,.0,.86));G.tenir(1,'index');G.main(1,(1.30,-1.0,mix(.2,1.9,back(ss(.05,.2,u)))),(1,.3,-.5),rot_=(PI,0,0));G.mine(ouv=.55*cl(t,1.1),ry=-.6,bouche='o' if int(s*7)%2 and .1<s<1.7 else 'plat',bo=.2,poch=.9,so=.1,sod=.5,sueur=0);eclaire(KEY(),(-1.6,123.4,3.6),(0,120,1.6),'#dff3ee',115,1.2);eclaire(RIM(),(1.9,117.8,3.0),(0,120,1.6),'#ffb867',170,.8);cadre((-.15,122.75,2.35),(.02,120,1.62),48,f=3.6,t=t,net=2.6,tremble=.2)
@plan_('rugit',1.5,'P',GROS,[(.12,'« TONNEAU ! »')],[(.05,'rugit',1.3),(.05,'impact',1),(.1,'vent',1)])
def _(u,s,t):
    g=(GX,GY-4,13,1.2);k=ss(.04,.14,u);mer((0,122),t,1.3,g,1);geant(8.6,t,y=GY-4,pup=.3,ry=-.5,go=1.0*k,sou=.2,larg=1.06,lueur=0.76,inc=-.6,rx=.05*math.sin(s*60));jets(t,[dict(o=[(a*3,GY-11,5.5+b) for a in np.linspace(-1,1,7) for b in(-1,0,1)],n=int(1500*k)+1,v=(0,-21,0),e=(5,4,3),vie=1.1,r=.026,g=5)]);L=bateau(0,120,PI,t,1.3,g,60,rl=.08*math.sin(s*14));dedans(L,PI,0,.2,assis=False,t=t,pen=-.22*k,tete=(.3,0,0));G.mine();G.main(0,(-1.5,.3,.9));G.main(1,(1.5,.3,.9));G.cas.location=(0,.02+7*ss(.1,.6,u),1.46+3.2*math.sin(PI*ss(.08,.75,u)));G.cas.rotation_euler=(-9*ss(.08,.8,u),0,0);cadre((.9,113.4,2.1),(.1,140,6.6),60,roll=.05*math.sin(s*13),f=11,t=t,net=8,tremble=1.1)
@plan_('mieux',2.0,'P',GROS,[(.10,'Il regarde son seau.'),(1.15,'« J’ai mieux. »')],[(0,'gouttes',.8),(.3,'zinc',.8),(1.1,'ting',1)])
def _(u,s,t):
    g=(GX,GY,13,.4);mer((0,120),t,1,g,.6);L=bateau(0,120,PI,t,1,g);v=ss(.45,.56,u);dedans(L,PI,0,0,assis=False,t=t,tete=(mix(-.30,.30,v),mix(-.35,0,v),.05),resp=.8);e=ss(.03,.2,u);P=L(mix(-.62,-.16,e),mix(0,-.62,e),mix(.9,1.04,e));met(SE,(P[0],P[1],P[2]),(-.35*e,0,.2),1.);AN.rotation_euler=(1.5*e,0,0);tient(G,0,(P[0]+.24,P[1]-.04,P[2]+.18));tient(G,1,(P[0]-.24,P[1]-.04,P[2]+.18));G.cas.location=(0,-30,-30);G.mine(ouv=mix(.62,.75,v)*cl(t,.2),ry=mix(.7,-.4,v),rx=mix(-.4,0,v),bouche='coin' if v>.5 else 'plat',poch=.9,so=.3*v,sod=.7*v,larme=0);jets(t,[dict(o=[tuple(np.array(G.root.location)+[a,.25,1.75]) for a in(-.2,0,.2)],n=16,v=(0,0,0),e=(.05,.05,.05),vie=.7,r=.010)]);eclaire(KEY(),(-1.6,123.2,3.4),(0,120,1.6),'#dff3ee',115,1.2);eclaire(RIM(),(1.9,117.8,3.0),(0,120,1.6),'#ffb867',170,.8);cadre((-.45,122.7,2.45),(.10,120,1.50),50,f=3.8,t=t,net=2.55,tremble=.15)
@plan_('tenez',1.9,'P',GROS,[(.15,'« Tenez. »')],[(.1,'pince',.6),(.9,'silence',1),(1.05,'ting',1)])
def _(u,s,t):
    g=(GX,GY-8,13,.4);mer((0,122),t,.8,g,.6);geant(9.6,t,x=.6,y=GY-9,ouv=.9,pup=.95,ry=-.95,rx=.05,go=.04,sou=.15,lueur=0.42,inc=.7);L=bateau(0,120,PI,t,.8,g);dedans(L,PI,0,.2,assis=False,t=t,tete=(.42,0,0));p=np.array(L(-.42,-.42,2.18));e=ss(.35,.62,u);q=ss(.66,1,u);p=p+[0,.25*q,2.0*q];met(SE,tuple(p),(0,.08*math.sin(s*4),0),1.25);tient(G,1,tuple(np.array(L(-.42,-.36,2.2 if q<=0 else 2.0))),'ouvert');G.main(0,(-1.5,-.2,.1));G.cas.location=(0,-30,-30);G.mine();met(MA_,tuple(p+[0,.05,mix(3.4,.64,e)]),(.18,0,0),1.35);jets(t,[dict(o=[tuple(p+[x,.5,1.5+mix(3,0,e)]) for x in(-.5,0,.5)],n=130,v=(0,0,0),e=(.3,.3,.3),vie=.9,r=.03)]);cadre((-1.6,112.4,1.5),(.1,122,mix(3.7,4.5,u)),62,f=9,t=t,net=6.5,tremble=.2)
def puise(u,s,t,nuit=1.,cam=True,LU=None):
    """un cycle : plonge, leve, verse ; rien ne sort"""
    g=(GX,GY-9,13,.35);c=(u%1);a=2*PI*c;P=np.array([1.7-1.2*ss(.35,.65,c)+1.2*ss(.92,1,c),123.0,.2+5.0*ss(.12,.45,c)-5.0*ss(.86,1,c)]);v=ss(.50,.62,c)*(1-ss(.80,.90,c));return P,2.2*v,ss(.02,.10,c)*(1-ss(.30,.52,c)),g
@plan_('puise',2.2,'P',GROS,[(.05,'Il puise.'),(1.1,'Il verse.')],[(.1,'eau',1),(.7,'cascade',.6),(1.25,'silence',1)])
def _(u,s,t):
    P,v,c,g=puise(mix(.04,.80,u),s,t);mer((0,122),t,.8,g,.6,[(1.7,123,.3+1.6*u,.8*(1-u))]);geant(9.6,t,x=-.6,y=GY-9,ouv=.9,pup=.8,ry=-.85,rx=.15,go=.10+.1*math.sin(s*3),sou=.6,lueur=0.42);L=bateau(0,120,PI,t,.8,g);dedans(L,PI,0,.2,assis=False,t=t,tete=(.35,-.1,0));G.cas.location=(0,-30,-30);G.mine();met(SE,tuple(P),(0,-v,0),1.7);Q=P+[.05,.05,.90];met(MA_,tuple(Q),(.18,-v*.10,-.2),1.35);jets(t,[dict(o=[tuple(P+[x,y,0]) for x in(-.05,0,.05) for y in(-.05,.05)],n=int(520*c)+1,v=(0,0,-.6),e=(.10,.10,.3),vie=.95,r=.022)]);filet(t,*((tuple(P),(0,0,-.5),.15,.95,ss(.0,.25,c)) if c>.02 else ()));cadre((-1.2,112.2,1.8),(.45,122,4.0),62,f=9,t=t,net=7,tremble=.2)
@plan_('ploc',1.6,'P',GROS,[(.75,'Une goutte.')],[(.55,'goutte1',1.2),(0,'silence',1)])
def _(u,s,t):
    g=(GX,GY,13,.4);mer((0,120),t,.8,g,.6);L=bateau(0,120,PI,t,.8,g);dedans(L,PI,0,0,assis=False,t=t,tete=(mix(.42,.10,ss(.42,.6,u)),0,0),resp=.7);G.cas.location=(0,-30,-30);p=np.array(L(0,.02,1.98));k=s-.05;z=p[2]+max(0,2.4-4.9*2*k*k*.95) if k>0 else p[2]+2.4;h=k>.5;G.main(0,(-1.45,-.3,-.1));G.main(1,(1.45,-.3,-.1));G.mine(ouv=.62*cl(t,.9) if not h else (.04 if s<.72 else .5),ry=-.7 if not h else 0,bouche='plat',poch=.9);jets(t,[dict(o=[(p[0],p[1]+.1,z)],n=1 if not h else 1,v=(0,0,-.01),e=(0,0,0),vie=60,r=.035 if not h else .0001,g=0),dict(o=[(p[0],p[1]+.12,p[2])],n=46,v=(0,.3,1.5),e=(1.1,1.0,.6),vie=.6,r=.011,coup=1,depuis=t-s+.55)]);eclaire(KEY(),(-1.6,123.2,3.6),(0,120,1.6),'#dff3ee',115,1.2);eclaire(RIM(),(1.9,117.8,3.0),(0,120,1.6),'#ffb867',170,.8);cadre((.0,122.75,2.0),(.0,120,1.75),46,f=3.8,t=t,net=2.6,tremble=.1)
@plan_('nuit',3.0,'P',lambda s:mel(GROS,AUBE,ss(1.5,2.9,s)*.8),[(.10,'Une heure.'),(.85,'Trois heures.'),(1.65,'Toute la nuit.')],[(0,'eau',.7),(.5,'eau',.7),(.95,'eau',.7),(1.4,'eau',.7),(1.8,'eau',.7),(2.2,'eau',.7),(0,'tic',1)])
def _(u,s,t):
    P,v,c,g=puise((s*(1.6+.35*s))%1,s,t);mer((0,122),t*1.8,.8,g,.6);geant(9.6-.8*u,t,y=GY-9,ouv=mix(.9,.62,u),pup=.8,ry=-.85,rx=.12,go=.12+.08*math.sin(s*11),sou=mix(.6,-.35,u),lueur=mix(.4,.25,u),inc=.6*u);L=bateau(0,120,PI/2,t,.8,g);dedans(L,0,0,.35,t=t,pieds=(-.85,.80),pen=-.02,tete=(mix(.0,-.30,ss(.5,.7,u)),0,.16*ss(.5,.7,u)));tient(G,0,tuple(np.array(G.root.location)+[-.20,-.46,mix(1.02,1.28,abs(math.sin(s*2.6)))]));G.main(1,(1.2,-1.0,-.3));G.cas.location=(0,-30,-30);G.mine(ouv=.5 if u<.55 else 0,bouche='plat',poch=1);eclaire(KEY(),(-2.0,116.4,3.4),(0,120,1.2),'#dff3ee',100,1.4);met(SE,tuple(P),(0,-v,0),1.7);met(MA_,tuple(P+[.05,.05,.90]),(.18,-v*.10,-.2),1.35);jets(t,[dict(o=[tuple(P+[x,y,0]) for x in(-.05,0,.05) for y in(-.05,.05)],n=int(480*c)+1,v=(0,0,-.6),e=(.1,.1,.3),vie=.8,r=.022)]);filet(t,*((tuple(P),(0,0,-.5),.15,.95,1.) if c>.3 else ()));a=mix(.0,1,u);P_ORT['lune'].location=(mix(-120,240,a),430,mix(60,150,math.sin(PI*min(1,a*.9+.1)))-60*ss(.7,1,u));cadre((mix(-.6,.2,u),112.6,1.9),(.2,122,3.6),62,f=10,t=t,net=7,tremble=.08)
@plan_('comprend',2.3,'P',dict(mel(NUITP,AUBE,.75)),[(.05,'Il regarde dedans.'),(1.35,'Il comprend.')],[(0,'zinc',.8),(.1,'silence',1),(1.3,'poc',1),(1.35,'baleine',.6)],'')
def _(u,s,t):
    """l'oeil du geant, vu par le fond du seau"""
    g=(GX,GY,13,.3);mer((0,140),t,.8,g,.5);z=9.0;b=ss(.52,.60,u);w=.12 if (s%1.1)>.98 else 1;geant(z,t,ouv=.92*w if b<.5 else .98*w,pup=mix(1.0,.30,b),rx=mix(-.05,0,b),ry=mix(.0,-.1,b),go=.05+.16*b,sou=mix(.1,-.7,b),lueur=.3,inc=.9*b);jets(t,[]);e=mix(1,0,ss(.44,.54,u));p=np.array([mix(1.2,-2.78,e),mix(141.0,140.6,e),mix(6.8,10.05,e)]);K=mix(5.2,5.0,e);met(SE,tuple(p),(PI/2+.0,0,0),K);AN.rotation_euler=(1.6,0,0);met(MA_,tuple(p+[K*.20,-.5,0]),(0,.2,-1.35),1.5);P0=np.array([-2.9*e+0*(1-e),136.0,mix(8.7,10.1,e)]);cadre(tuple(P0+[0,-2.0*(1-e),0]),(mix(0,-2.95,e),152,mix(9.0,10.05,e)),mix(56,42,e),f=16,t=t,tremble=.15)
@plan_('aube',2.3,'P',AUBE,[(.10,'Trop tard.'),(1.0,'Le soleil se lève.')],[(.1,'aube',1),(.1,'mouettes',1)])
def _(u,s,t):
    g=(-5,GY-2,12,.25);mer((0,124),t,.7,g,.3);geant(8.6,t,x=-5,y=GY-2,rz=-.9*ss(.15,.5,u),ouv=.95,pup=.6,ry=.1,rx=.5,go=.12,sou=-.6,lueur=.35,inc=.8);jets(t,[]);P_ORT['soleil'].hide_render=False;P_ORT['lune'].hide_render=True;P_ORT['soleil'].location=(42,300,mix(6,44,outC(u)));L=bateau(1.8,121,PI-.3,t,.7,g,0);dedans(L,PI-.2,0,.2,assis=False,t=t,tete=(.1,0,0));G.cas.location=(0,-30,-30);G.mine();cadre((mix(-1.5,1.0,u),mix(108,105,u),mix(2.2,5.2,u)),(3.2,150,mix(9,11,u)),56,f=16,t=t,tremble=.08)
@plan_('seche',2.0,'P',AUBE,[(.05,'Au soleil,'),(.75,'il rétrécit.')],[(.05,'vapeur',1),(.2,'degonfle',1.2)])
def _(u,s,t):
    k=mix(7,.55,ss(.08,.90,u)**.8)*(1+.05*math.sin(s*22)*(1-u));y=mix(GY-12,124.5,ss(.1,.95,u));g=(0,y,2.0*k,.35);mer((0,124),t,.6,g,.3);geant(1.25*k+.0,t,y=y,R=k,ouv=1,pup=mix(.4,1.5,u),ry=.0,go=.10*(1+math.sin(s*20)),sou=-.7,lueur=.35,inc=1);P_ORT['soleil'].hide_render=False;P_ORT['lune'].hide_render=True;P_ORT['soleil'].location=(42,300,44);jets(t,[dict(o=[(a*k,y-.2*k,k*(1.4+.6*b)) for a in np.linspace(-.9,.9,8) for b in(-1,0,1)],n=1700,v=(0,0,3.2),e=(1.1,.8,1.4),vie=1.0,r=.016+.005*k,g=-2)]);L=bateau(-.9,121,PI-.3,t,.6,None,0);dedans(L,PI-.15,0,.2,assis=False,t=t,tete=(mix(.35,-.15,u),-.15,0));G.cas.location=(0,-30,-30);G.mine();cadre((mix(1.4,.9,u),mix(112.5,115.4,u),2.4),(mix(.2,.0,u),mix(140,124,u),mix(7.4,1.2,u)),mix(60,50,u),f=11,t=t,net=7,tremble=.1)
@plan_('petit',2.0,'P',AUBE,[(.55,'« …tonneau ? »')],[(0,'silence',1),(.1,'gouttes',.5),(.55,'couine',1)])
def _(u,s,t):
    mer((0,120),t,.5,None,.3);jets(t,[]);P_ORT['soleil'].hide_render=False;P_ORT['lune'].hide_render=True;P_ORT['soleil'].location=(-30,300,40);L=bateau(0,120,PI/2,t,.5,None,0);p=L(-.05,.12,.30);petit(p,.0,.36,ouv=1 if (s+.4)%1.5>.1 else .1,pup=mix(1.0,1.2,ss(.2,.4,u)),ry=.35,rx=-.2,go=.10*(1+math.sin(s*16)) if .5<s<1.2 else .0,sou=-.45);met(SE,(p[0]-.02,p[1]-.45,p[2]+.18+.10*back(ss(.25,.4,u))),(-.5,0,0),.85);eclaire(KEY(),(-1.6,116.4,2.6),(0,120,.8),'#ffd9b0',85,1.4);eclaire(RIM(),(1.8,122,2.4),(0,120,.8),'#ff9f7a',100,1.);cadre((.12,mix(115.9,116.3,u),1.75),(0,120,1.12),36,f=5,t=t,net=3.0,tremble=.12)
@plan_('mouille',2.0,'P',AUBE,[(.05,'« Vous êtes trempé. »')],[(.05,'poc',.5),(.95,'frotte',1),(.95,'couine',.8)])
def _(u,s,t):
    mer((0,120),t,.5,None,.3);jets(t,[]);P_ORT['soleil'].hide_render=False;P_ORT['lune'].hide_render=True;P_ORT['soleil'].location=(60,300,50);L=bateau(0,120,PI/2,t,.5,None,0);v=ss(.42,.52,u);w=math.sin(s*20)*v;dedans(L,.75,-.0,.95,assis=False,t=t,pen=.10+.06*v,tete=(-.28,0,.05));G.cas.location=(0,-30,-30);p=L(-.1,-.30,.30);petit(p,-.75,.34,rx=.0,ouv=.95*(1-v)+.02,pup=1.2,ry=.6,go=0,sou=mix(.1,-.5,v));f=balai(tuple(np.array(p)+[-.02+.10*w,-.10,1.22+.35*(1-v)]),tuple(np.array(p)+[-1.05,-.15,2.0+.2*(1-v)]));tient(G,0,f(.85));tient(G,1,f(1.2));G.mine(ouv=.55*cl(t,.3),ry=.5,rx=.4,bouche='o' if int(s*8)%2 and s<.8 else 'plat',bo=.2,poch=.9,sa=.15);eclaire(KEY(),(-1.6,116.2,3.0),(0,120,1.2),'#ffd9b0',100,1.4);eclaire(RIM(),(2.0,122.4,2.8),(0,120,1.3),'#ff9f7a',110,1.);cadre((.0,115.0,1.95),(-.25,120,1.38),41,f=6,t=t,net=4.2,tremble=.12)
@plan_('range',2.2,'M',MA,[(.05,'Deux de réglées.'),(1.15,'Plus que cinq.')],[(0,'oiseaux',.8),(.1,'ting',.9),(1.1,'clac',.6)])
def _(u,s,t):
    voir(D.objects['voile5'],False);petit((-3,18,.70),PI/2-.35,.36,ouv=1 if (s+.2)%1.4>.1 else .1,pup=1.15,rx=.3,ry=.25,go=0,sou=.55);met(SE,(-2.42,17.72,.72),(0,0,0),.9);G.pose((-1.05,16.55,0),-.45,t,tete=(.0,.10,.03));G.tenir(1,'index');G.mine(ouv=.62*cl(t,.5),bouche='coin',poch=.8,so=.15);v=back(ss(.48,.60,u));G.main(1,(1.35,-1.0,mix(-.1,1.7,v)),(1,.2,-.5),rot_=(PI,0,0) if v>.4 else None);eclaire(KEY(),(.6,14.4,3.2),(-1.6,17,1.4),'#ffe2b8',150,1.4);eclaire(RIM(),(-1.6,16.6,3.9),(-3,18,1.6),'#e4f6ff',95,.7);cadre((mix(.55,.35,u),12.55,1.6),(-1.85,17.2,1.55),50,f=8,t=t,net=4.4)
@plan_('monseau',1.7,'M',MA,[(.05,'« Et mon seau ? »'),(1.05,'« NON. »')],[(.05,'poc',.6),(1.0,'grogne',1)])
def _(u,s,t):
    voir(D.objects['voile5'],False);v=back(ss(.56,.66,u));petit((-3,18,.70),PI/2-.12,.40,ouv=(1 if v<.5 else .55),pup=1.0 if v<.5 else .6,rx=.0,ry=.1,go=.55*v,sou=mix(.3,-.1,v),inc=-.7*v,lueur=.2+.3*v);met(SE,(-2.46,17.98,1.02-.06*v),(-.12,.25,PI/2),1.0*(1+.06*v));eclaire(KEY(),(-.4,16.2,3.2),(-3,18,1.5),'#ffe2b8',110,1.2);eclaire(RIM(),(-2.6,17.0,3.55),(-3,18,1.6),'#e4f6ff',80,.6);G.pose((0,0,-40),0,t);cadre((mix(-.55,-.75,v),17.45,1.95),(-3,18.0,1.55),44,f=7,t=t,net=2.2)
@plan_('quatre',3.0,'M',lambda s:NM if s>1.0 else MA,[(1.75,'La quatre'),(2.35,'a frappé.')],[(.35,'toc',1),(.72,'toc',1),(1.0,'clac',1),(1.05,'silence',1),(1.55,'toc3',1.4),(2.0,'coeur',1)])
def _(u,s,t):
    o=D.objects['voile4'];b=lambda t0:math.exp(-(s-t0)*7)*math.sin((s-t0)*30)*(s>t0);q=b(.35)*.03+b(.72)*.04+b(1.55)*.10;o.scale=(1+q*1.2,1+q,1);o.rotation_euler=(0,0,q*.15);G.pose((1.15,10.35,0),PI/2+.55,t,tete=(.0,mix(.5,-.45,ss(.14,.24,u)),0),resp=.5);G.mine();eclaire(KEY(),(.2,12.6,4.2),(3,12,1.6),'#bfe6f2' if s>1 else '#ffe2b8',150 if s<1 else 120,.8);eclaire(RIM(),(-.2,8.3,3.0),(1.1,10.3,1.4),'#ffc27a',70 if s<1 else 110,.8);e=ss(.0,1,u);cadre((mix(-1.45,-1.2,e),mix(9.2,9.45,e),1.62),(3,mix(11.7,11.8,e),1.75),mix(66,60,e),f=8,t=t,net=5.2)
# ================= RENDU =================
def temps():
    t=0
    for p in PLANS:p['f0']=round(t*FPS);t+=p['dur'];p['f1']=round(t*FPS)
    return round(t*FPS)
def pose_(p,f):
    FILE.clear();s=(f-p['f0'])/FPS;u=(f-p['f0'])/max(1,p['f1']-p['f0']-1);p['f'](min(1.03,max(-.03,u)),s,f/FPS);return [(HS[k],dict(HS[k].vis)) for k in p['hs']],list(FILE),LFB.data.energy
def applique(E):
    for h,v in E[0]:h.vis=v;h.peint()
    for g in E[1]:g()
    LFB.data.energy=E[2]
def main():
    N=temps();mode=sys.argv[1];json.dump(dict(fps=FPS,images=N,plans=[{k:v for k,v in p.items() if k not in('f','L')} for p in PLANS]),open(f'{TMP}/v5.json','w'),ensure_ascii=False);print(len(PLANS),'plans',N,'images',N/FPS,'s',flush=True)
    if mode=='temps':return
    monde();es=mode=='essai';E_=os.environ.get;moteur(int(E_('LARG',360 if es else 720)),int(E_('HAUT',640 if es else 1280)),int(E_('ECH','4')),not es);S.cycles.denoising_prefilter='FAST';S.cycles.denoising_quality=E_('DEB','BALANCED');S.cycles.max_bounces=3;S.render.threads_mode='FIXED' if 'FILS' in os.environ else 'AUTO';S.render.threads=int(E_('FILS','4'));[os.makedirs(TMP+x,exist_ok=True) for x in('/v5','/v5e')];W_={a.split(':')[0]:a for a in sys.argv[2:]}
    for p in PLANS:
        if W_ and p['nom'] not in W_:continue
        f0,f1=p['f0'],p['f1'];fs=list(range(f0,f1));L=p['L'];hs=[HS[k] for k in p['hs']];ob=[o for h in hs for o in[h.root,*h.tq,*h.q,h.cas]]+PLUS+V7.M['lustres']+[D.objects['voile4']];pl=list(dict.fromkeys(PLUS+[D.objects['voile4']]+[h.cas for h in hs]))
        if es:a=W_.get(p['nom'],'');fs=[round(f0+float(x)*(f1-1-f0)) for x in (a.split(':')[1].split(',') if ':' in a else ['.6'])]
        elif all(os.path.exists(f'{TMP}/v5/{f:04d}.jpg') for f in fs):continue
        for o in ob:o.animation_data_clear()
        _cd.animation_data_clear();neutre(p);E={};D.objects['voile4'].scale=(1,1,1);D.objects['voile4'].rotation_euler=(0,0,0)
        if not es:
            for f in range(f0-1,f1+1):E[f]=pose_(p,f);cles(hs,f,pl);_cd.keyframe_insert('lens',frame=f);_cd.dof.keyframe_insert('focus_distance',frame=f)
            lineaire()
        for f in fs:
            q=f'{TMP}/v5/{f:04d}.jpg' if not es else f'{TMP}/v5e/{p["nom"]}_{f-f0:03d}.jpg'
            if not es and os.path.exists(q):continue
            t0=time.time()
            if es:E[f]=pose_(p,f)
            else:S.frame_set(f)
            applique(E[f]);lumiere(L((f-f0)/FPS) if callable(L) else L);S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=97;S.render.filepath=q+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(q+'.tmp.jpg',q);print(p['nom'],f,round(time.time()-t0,1),flush=True)
if __name__=='__main__':main()
