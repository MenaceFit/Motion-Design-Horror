"""La vitrine n° 7. python vitrine7.py temps | essai plan[:u,u] ... | rendu [plans]   (STUDIO_TMP, LARG, HAUT, ECH)
Chaque plan : une idee, une duree, ses sous-titres et ses sons. Le meme tableau sert au rendu, au montage et a la bande-son."""
from musee import *
import json,time
FPS=24;FX={};PLANS=[]
def plan_(nom,dur,L,sub=(),son=(),hs='G'):
    def deco(f):PLANS.append(dict(nom=nom,dur=dur,L=L,sub=[list(x) for x in sub],son=[list(x) for x in son],hs=hs,f=f));return f
    return deco
JOUR=dict(ciel=['#fff1dc','#efe6ea','#c3dbf5','#7fb2ea'],sol=((-.80,-.16,.58),'#ffdba0',8,1.0),halo=('#fff3d0',0,0),brume=('#ffdcb8',18,.6,.4),amb=1.0,expo=.1,lampes=1)
SOIR=dict(ciel=['#ffb98a','#e79aa0','#8f7fb8','#4c5a9c'],sol=((-.92,-.2,.30),'#ff9a52',6,1.5),halo=('#fff',0,0),brume=('#c98a86',12,1.2,.6),amb=.75,expo=.15,lampes=.6)
NUIT=dict(ciel=['#6fa3b4','#4f8294','#2f5d72','#1b3e55'],sol=((-.78,-.20,.62),'#a9e2ee',4.2,1.2),halo=('#fff',0,0),brume=('#1c3b47',9,2.6,.85),amb=.42,expo=.5,lampes=0)
NOIR=dict(NUIT,sol=((-.78,-.2,.62),'#a9e2ee',.6,1.2),amb=.2)
MATIN=dict(JOUR,sol=((-.86,-.10,.40),'#ffcf8c',9,1.2),amb=.95,expo=.15,lampes=0)
R7=dict(cil=1,sourc='#1b1420',levre='#c4213c',iris='#4a2a3a',fard='#b05a8a',joue=.28)
MO=dict(cil=1,sourc='#1b1420',levre='#c4213c',iris='#e0182c',joue=0,ride=.55,sa=.35,so=.2,ouv=1.0,bouche='large',bo=.25)
CO=[(-1.75,22.),(1.75,22.),(-1.75,25.2),(1.75,25.2)]
def lisser(P,n=1400):
    """Catmull-Rom centripete, reechantillonne a pas constant"""
    P=np.array(P,float);P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);O=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3];u=np.linspace(0,1,40,endpoint=False)[:,None];O.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
    O=np.vstack([*O,P[-2:-1]]);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(O,axis=0),axis=1))];q=np.linspace(0,s[-1],n);return np.c_[[np.interp(q,s,O[:,k]) for k in range(3)]].T,s[-1]
def tour(c,a0,a1,z0,z1,r=.50,n=7):return [(c[0]+r*math.cos(a),c[1]+r*math.sin(a),z) for a,z in zip(np.linspace(a0,a1,n),np.linspace(z0,z1,n))]
def nuque(p,k=1.):
    """le cou arrive par dessous, jamais a travers les cheveux"""
    x,y,z=p;return[(x+.10,y+1.0*k,z+.12),(x+.05,y+.50*k,z-.20),(x+.01,y+.16,z-.26),(x,y+.02,z-.13),(x,y,z+.02)]
def serpent(p):
    """le cou se voit de la galerie jusqu'a la nuque : il descend du plafond, traverse le champ et remonte"""
    x,y,z=p;return[(-.3,19,4.9),(-.1,15,4.3),(1.0,11.5,3.3),(1.55,9.0,2.0),(1.05,7.0,1.05),(.62,5.6,.92),(x+.10,y+.75,z-.50),(x+.02,y+.25,z-.46),(x,y+.03,z-.20),(x,y,z+.02)]
class Cou:
    N=200
    def __init__(s,m):
        c=s.c=D.curves.new('cou','CURVE');c.dimensions='3D';c.bevel_depth=.105;c.bevel_resolution=6;q=s.s=c.splines.new('POLY');q.points.add(s.N-1);q.use_smooth=True;c.materials.append(m);c.use_fill_caps=True;s.o=D.objects.new('cou',c);COL.objects.link(s.o);s.P=None
    def met(s,P,L,l,bosse=None,onde=0,t=0):
        """trace P (long. L), montre jusqu'a l ; bosse=(position,ampleur)"""
        d=np.linspace(0,max(.3,min(l,L)),s.N);k=np.linspace(0,L,len(P));Q=np.c_[[np.interp(d,k,P[:,j]) for j in range(3)]].T
        if onde:w=np.sin(np.pi*d/d[-1])*onde;Q=Q+np.c_[w*np.sin(d*1.1-t*3),0*w,w*np.sin(d*.9-t*2.3+1)]
        r=1+.035*np.sin(d*7);r=r*(1+.10*np.exp(-d/.15)+.12*np.exp(-(d[-1]-d)/.12))
        if bosse:r=r*(1+bosse[1]*np.exp(-((d-bosse[0])/.17)**2))
        s.s.points.foreach_set('co',np.c_[Q,np.ones(s.N)].ravel());s.s.points.foreach_set('radius',r);s.c.update_tag();s.bout=Q[-1];s.tan=Q[-1]-Q[-4];return Q[-1]
    def cle(s,f):
        for p in s.s.points:p.keyframe_insert('co',frame=f);p.keyframe_insert('radius',frame=f)
def chair(c):
    """peau sans couleur de sommet (les courbes n'en ont pas)"""
    m=D.materials.new('chair');m.use_nodes=True;T=m.node_tree;n=T.nodes;q=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');q.inputs['Base Color'].default_value=(*lin(c),1);q.inputs['Roughness'].default_value=.45;q.inputs['Subsurface Weight'].default_value=.10;q.inputs['Subsurface Radius'].default_value=(.1,.04,.02);g=n.new('ShaderNodeGroup');g.node_tree=BR;T.links.new(q.outputs[0],g.inputs[0]);T.links.new(g.outputs[0],out.inputs[0]);return m
def zone(nom,c,e,p,cible,t=1.):
    l=D.lights.new(nom,'AREA');l.size=t;l.energy=e;l.color=lin(c);o=D.objects.new(nom,l);COL.objects.link(o);o.visible_camera=False;return o
def eclaire(o,p,cible,c,e,t=1.):o.location=p;o.rotation_euler=(Vector(cible)-Vector(p)).to_track_quat('-Z','Y').to_euler();o.data.color=lin(c);o.data.energy=e;o.data.size=t;o.hide_render=e<=0
def monde():
    global M,G,K_,N_,D_,R_,T_,C_,KEY,RIM,FEU,LMP,FLA,TOR,TOL,HUILE,VI,AR,COF,PIE,GOU,FLQ,TRA,PAN,HS,PLUS,PL,PLL
    M=musee();mains=('repos','ouvert','index','prise')
    G=Heros('G','gardien',vis=dict(taches=1,sourc='#b97a2c'),mains=mains);K_=Heros('K','kappa',taille=.74,vis=dict(bouche='rien',joue=0,ouv=1.1,sourc='#1d2a1c'),mains=('repos','ouvert'));N_=Heros('N','nokken',vis=dict(iris='#8fe8b8',blanc='#eefae8',ouv=.6,sa=-.2,sourc='#1f3d24',joue=0,poch=.5,bouche='sourire'),mains=('repos','prise'));D_=Heros('D','draugr',taille=1.12,vis=dict(iris='#4fd6ff',sourc='#d9e2e6',joue=0,ouv=.75,sa=.8,bouche='rien',poch=.7),mains=('repos','ouvert'))
    R_=Heros('R','directrice','#f6d9c4',vis=R7,mains=('repos',),jupe=True);T_=Heros.seule('T','#f6d9c4',MO);C_=Cou(chair('#f6d9c4'));HS=dict(G=G,K=K_,N=N_,D=D_,R=R_,T=T_)
    KEY,RIM=zone('KEY','#fff',0,(0,0,3),(0,0,0)),zone('RIM','#fff',0,(0,0,3),(0,0,0));FEU=lampe('#ffa348',0,(0,0,0),.05);TOL=lampe('#e8f4ff',0,(0,0,0),.1)
    Or_=mat('#e8b545',.25,met=1);ro=mat('#c2303a',.3,coat=.5)
    LMP=vide('lampe',G.po[1],(0,-.12,-.52));b=Bati();b.met(tube([(.42*math.cos(a),0,-.42+.42*math.sin(a)) for a in np.linspace(0,PI,17)],.035,8),Or_,v=0);b.met(lathe([(0,-1.62),(.46,-1.62),(.48,-1.55),(.30,-1.46),(.40,-1.36),(.42,-1.22),(.30,-1.08),(.20,-1.04),(.24,-1.0),(.24,-.94),(0,-.94)],32),Or_,v=0)
    for q in(-1,1):b.met(tube([(q*.42,0,-.42),(q*.40,0,-1.06),(q*.22,0,-1.02)],.028,8),Or_,v=0)
    b.met(lathe([(.16,-.36),(.22,-.34),(.24,-.38),(.12,-.24),(.06,-.2)],24),Or_,v=0);b.met(cyl(.05,.05,.12,10),ro,(.30,0,-1.0),(0,PI/2,0),v=0);b.fin('lampe_m',LMP);V=Bati();V.met(lathe([(.17,-.92),(.24,-.78),(.23,-.66),(.15,-.5),(.15,-.36)],28),verre(),v=0);o=V.fin('lampe_v',LMP);o.visible_shadow=False
    FLA=vide('flamme',LMP,(0,0,-.90));b=Bati();b.met(lathe([(0,0),(.05,.02),(.08,.10),(.055,.22),(.02,.33),(0,.38)],16),lum('#ffb84a',26,True),v=0);o=b.fin('flamme_m',FLA);o.visible_shadow=False;FEU.parent=LMP;FEU.location=(0,0,-.68)
    TOR=vide('torche',G.po[0],(0,-.14,-.42));b=Bati();b.met(cyl(.12,.12,.8,18,.02),mat('#22252c',.4,met=.5),(0,-.25,0),(PI/2,0,0),v=0);b.met(cyl(.22,.13,.24,20,.02),ro,(0,-.76,0),(PI/2,0,0),v=0);b.fin('torche_m',TOR);b=Bati();b.met(cyl(.185,.185,.02,20),lum('#eef6ff',14,True),(0,-.89,0),(PI/2,0,0),v=0);HUILE=b.fin('torche_l',TOR);TOL.parent=TOR;TOL.location=(0,-1.3,0)
    # violon, archet
    VI=vide('violon',N_.corps,(.62,-.72,1.86));VI.rotation_euler=(-.25,.10,.5);Bo=mat('#a34a1e',.2,'bois',1.4,.4,.25,coat=.9);N=mat('#17120f',.35,coat=.4);b=Bati();P=[]
    for a in np.linspace(0,2*PI,40,endpoint=False):y=.62*math.sin(a);w=(.36 if y<0 else .30)*(1-.34*math.exp(-((y-.05)/.14)**2));P.append((w*math.copysign(abs(math.cos(a))**.7,math.cos(a)),y))
    b.met(prisme(P,.16,.04),Bo,(0,-.6,0),(0,0,PI),v=0);b.met(boite(.12,1.0,.07,.02,2),N,(0,-1.45,.12),v=0);b.met(boite(.14,.3,.1,.03,2),Bo,(0,-2.0,.08),v=0);b.met(boite(.22,.05,.12,.01,1),mat('#e8c98a',.5),(0,-.62,.15),v=0);b.met(boite(.15,.34,.05,.02,1),N,(0,-.22,.13),v=0);[b.met(tube([(x*.03,-.1,.16),(x*.03,-.62,.22),(x*.025,-1.95,.17)],.007,4),Or_,v=0) for x in(-1.5,-.5,.5,1.5)];[b.met(boite(.03,.24,.02,.008,1),N,(q*.17,-.62,.095),(0,0,q*.15),v=0) for q in(-1,1)];b.fin('violon_m',VI)
    AR=vide('archet',N_.po[0],(0,-.12,-.46));b=Bati();b.met(tube(courbe((0,0,0),(.0,-1.2,.10),(0,-2.5,0),n=8),.022,6),Bo,v=0);b.met(tube([(0,.05,-.07),(0,-2.48,-.05)],.015,4),mat('#f4efe0',.6),v=0);b.fin('archet_m',AR)
    # coffre et piece
    COF=vide('coffre',D_.corps,(0,-1.18,.35));Bz=mat('#6a3b1c',.5,'bois',1.2,.4,.3,coat=.2);Pi=mat('#ffcb3f',.22,met=1);b=Bati();b.met(boite(1.5,.95,.72,.06,3),Bz,v=0);[b.met(boite(1.54,.99,.10,.03,2),Or_,(0,0,z),v=0) for z in(-.32,.30)];[b.met(boite(.12,.99,.74,.03,2),Or_,(q*.58,0,0),v=0) for q in(-1,1)];b.met(boite(.28,.08,.30,.04,2),Or_,(0,-.5,.18),v=0);q=random.Random(5)
    for i in range(70):b.met(cyl(.15,.15,.035,16,.008),Pi,(q.uniform(-.58,.58),q.uniform(-.32,.32),.36+q.uniform(0,.22)),(q.uniform(-.7,.7),q.uniform(-.7,.7),0),v=.05)
    for i,c in enumerate(('#e23b5a','#3fb8e0','#5fd08a')):b.met(sph(.11,6),mat(c,.05,coat=1),(-.35+.35*i,-.3,.62),v=0)
    b.fin('coffre_m',COF);PIE=vide('piece',G.po[1],(-.14,-.36,-.60));b=Bati();b.met(cyl(.24,.24,.05,28,.012),Pi,(0,0,0),(PI/2,0,0),v=0);b.met(cyl(.17,.17,.065,28,.012),Pi,(0,0,0),(PI/2,0,0),v=0,c=.8);b.fin('piece_m',PIE)
    # eau du kappa
    Ea=mat('#58c8ea',.04,coat=1,spec=.9,emit=.12);GOU=[]
    for i in range(16):b=Bati();b.met(sph(.05+.02*(i%3),10,(1,1,1.4)),Ea,v=0);GOU.append(b.fin('goutte%d'%i))
    b=Bati();b.met(lathe([(0,.0),(.5,.0),(.5,.02),(.44,.035),(0,.035)],36),Ea,v=0);FLQ=b.fin('flaque')
    # panneau de consigne sur pied
    # traces humides devant la vitrine 5 : pieds a trois doigts
    TRA=vide('traces5',D.objects['vit5']);b=Bati();Hu=mat('#1c3a2c',.06,coat=1,spec=.9)
    for i in range(6):
        q=1 if i%2 else -1
        with b.pousse((q*.21-.05*i,-1.35-.52*i,.028),(0,0,q*.12)):
            b.met(sph(.13,14,(1,1.35,.06)),Hu,v=0);[b.met(sph(.062,10,(.8,1.9,.10)),Hu,(k*.115,-.22+.03*abs(k),0),(0,0,k*.35),v=0) for k in(-1,0,1)]
    TRA=b.fin('traces5_m',TRA)
    PAN=vide('panneau',None,(1.15,26.6,.22));b=Bati();b.met(cyl(.22,.26,.06,24,.02),Or_,(0,0,.03),v=0);b.met(cyl(.03,.03,1.1,12),Or_,(0,0,.58),v=0);b.met(boite(.98,.07,.72,.03,3),Or_,(0,0,1.40),v=0);b.met(boite(.90,.075,.64,.02,2),mat('#fffaf0',.6),(0,-.005,1.40),v=0)
    for t_,h,z,c in(('CONSIGNE N° 7',.070,1.64,'#b3202e'),('SURVEILLE',.098,1.50,'#1d1a22'),('SA TÊTE',.150,1.35,'#b3202e'),('PAS SON CORPS',.082,1.17,'#1d1a22')):b.met(texte(t_,h,.012,'fira-sans-700'),mat(c,.6),(0,-.05,z),v=0)
    b.fin('panneau_m',PAN);PLUS=[KEY,RIM,CAM,LMP,FLA,TOR,AR,VI,COF,PIE,FLQ,*GOU,*[p for p in M['porte'].values() if p],D.objects['voile5']]
def neutre(hs):
    for k,h in HS.items():
        voir(h.root,k in hs)
        if k in hs:h.root.location=(0,0,-40);h.root.scale=(h.k,)*3;h.mine();[h.tenir(i,(h.tenue[i] if False else 'repos')) for i in(0,1)] if h.q else 0
    for o in(LMP,TOR,PIE,COF,VI,AR):voir(o,False)
    if 'D' in hs:voir(COF,True)
    if 'N' in hs:voir(VI,True);voir(AR,True)
    for o in[*GOU,FLQ,TRA]:o.hide_render=True
    voir(M['v'][5],True)
    for p in M['porte'].values():
        if p:p.rotation_euler=(0,0,0);voir(p,True)
    C_.o.hide_render='T' not in hs;V5=D.objects['voile5'];V5.scale=(1,1,1);V5.location=(0,0,0);eclaire(KEY,(0,0,3),(0,0,0),'#fff',0);eclaire(RIM,(0,0,3),(0,0,0),'#fff',0);FX.clear();FX.update(feu=0,torche=0);G.cas.location=(0,.02,1.46);K_.eau.scale=(1,1,1)
    for i,o in enumerate(M['lustres']):o.rotation_euler=(0,0,0)
def tetep(p,rz=0,rx=0,ry=0,k=1.):T_.root.location=p;T_.root.rotation_euler=(rx,ry,rz);T_.root.scale=(.34*k,)*3
def lampe_on(f=1.):voir(LMP,True);FX['feu']=f;voir(FLA,f>.02)
cl=lambda t,g=0:1 if (t+g)%2.9>.11 else .04       # clignement
# ---------- traces du cou
B7=[(0,28.6,2.02),(0,28.5,2.55),(0,28.1,2.98),(0,27.2,3.05)]
LONG,LL=lisser(B7+tour(CO[3],2.6,-3.5,3.1,3.75)+[(.2,23.6,4.1)]+tour(CO[0],.6,5.6,4.0,3.5)+[(-.9,20.2,4.4),(-.5,17.6,5.3)]+tour((0,16.5),2.6,-3.4,5.95,6.15,.36)+[(.7,14.2,5.0),(1.5,11.5,4.5),(.9,8.2,4.4),(.2,6.0,3.7),(.36,4.9,2.4),*nuque((.42,3.4,1.95),.8)])
SLA,LS=lisser([(0,28.6,2.02),(0,28.5,2.5),(0,28.0,2.8),(-.3,27.2,2.5)]+tour(CO[2],1.2,4.4,2.2,1.9,.62)+tour(CO[1],2.5,-1.6,1.9,1.8,.62,6)[::1]+tour(CO[3],-.6,3.4,1.8,1.85,.62)+tour(CO[0],1.1,4.3,1.85,1.9,.62)+[(-.9,20.6,1.9),(-.1,19.75,1.55),(.0,19.3,1.48),(0,19.12,1.58),(.0,19.1,1.74)])
# ---------- LES PLANS
@plan_('crochet',2.0,NUIT,[(.12,'Elle est derrière lui.')],[(0,'impact',.9),(0,'drone',1),(.75,'cou',.9)],'GT')
def _(u,s,t):
    G.pose((-.27,3.2,0),0,t,tete=(.02,-.05+.12*u,.03));G.main(1,(1.55,-1.15,.75),rot_=(0,0,.1*math.sin(t*3)));G.main(0,(-1.3,-.5,-.1));G.tenir(1,'prise');lampe_on();G.mine(ouv=.95*cl(t,1.9),bouche='sourire',so=.25,rx=-.1)
    e=ss(0,.75,u);p=(mix(.80,.46,e),mix(4.4,3.86,e),mix(1.98,1.64,e));tetep(p,-.10+.3*(1-e),-.05,mix(.55,.20,e),1.08);T_.mine(bo=mix(.1,.85,ss(.35,.95,u)),ouv=mix(.8,1.2,e),pup=mix(1,.65,e),rx=-.7*(1-ss(.5,.8,u))-.1)
    P,L=lisser(serpent(p));C_.met(P,L,L,onde=.04,t=t)
    eclaire(KEY,(-1.4,.6,2.6),(0,3.3,1.4),'#8fd0e8',45,1.2);eclaire(RIM,(1.9,5.6,3.2),(0,3.3,1.5),'#7fe0ff',90,.8);cadre((.04,mix(.42,.62,u),1.52),(.07,3.3,1.42),45,f=5,t=t,net=2.6)
@plan_('sanstete',1.7,NUIT,[(.05,'Son corps, lui,'),(.8,'est resté dans la vitrine.')],[(0,'coup',.8),(.1,'cou',.6)],'RT')
def _(u,s,t):
    corps7(t);tetep((0,10,-9));C_.met(LONG,LL,12,onde=.0);M['porte'][7].rotation_euler=(0,0,-1.25);eclaire(KEY,(-1.6,25.6,2.6),(0,28.6,1.6),'#a5dcec',120,1.4);eclaire(RIM,(1.8,27.0,3.6),(0,28.5,2),'#ffb066',70,.6);cadre((mix(.55,.35,u),mix(24.0,24.7,u),1.35),(0,28.4,mix(1.95,2.35,ss(.2,1,u))),44,f=6,t=t)
def corps7(t,**k):R_.pose((0,28.6,.69),0,t*.6,**k);voir(R_.cou,False);R_.main(0,(-.55,-.78,.05),(-.8,.3,-.4));R_.main(1,(.55,-.78,.05),(.8,.3,-.4))
def corps7t(t,**k):
    R_.pose((0,28.6,.69),0,t*.6,**k);voir(R_.cou,True);R_.main(0,(-.55,-.78,.05),(-.8,.3,-.4));R_.main(1,(.55,-.78,.05),(.8,.3,-.4))
@plan_('entree',1.7,JOUR,[(.1,'Six heures plus tôt.')],[(0,'rembobine',.8),(.1,'musique',1)])
def _(u,s,t):G.pose((mix(.2,.0,u),mix(-1.6,1.6,u),0),PI,t,tete=(.1,.3*math.sin(t*2),0));G.marche(s*9.2);cadre((mix(-.9,-.6,u),mix(-4.6,-3.4,u),mix(.55,.8,u)),(.1,6,2.35),62,f=9,t=t,net=5)
@plan_('badge',1.7,JOUR,[(.05,'Premier jour'),(.75,'comme gardien de nuit.')],[(.55,'ting',.8)])
def _(u,s,t):
    e=back(ss(.1,.45,u));G.pose((0,2.2,0),.12-.1*u,t,haut=.10*math.sin(PI*ss(.12,.5,u)),tete=(.10*e,.12,-.06*e),sq=1+.04*math.sin(PI*ss(.05,.35,u)));G.tenir(0,'index');G.main(0,(mix(-1.3,-.98,e),mix(-.4,-.92,e),mix(.0,3.05,e)),(-1,.2,-.1));G.main(1,(1.62,.1,.62),(1,.6,0));G.cas.rotation_euler=(-.10*math.sin(PI*ss(.4,.8,u)),0,0);G.mine(bouche='ouvert' if u<.5 else 'sourire',bo=.5,so=.45,ouv=1.08*cl(t,.4),joue=.5)
    eclaire(KEY,(-2,-.8,3),(0,2.2,1.3),'#fff0d8',95,1.6);eclaire(RIM,(2,4.2,3.4),(0,2.2,1.5),'#ffd49a',90,.8);cadre((.28,mix(-.9,-.7,u),1.22),(.0,2.2,1.32),42,f=3.2,t=t,net=2.8)
@plan_('moi',1.5,JOUR,[(.05,'Nombre de candidats :'),(.85,'moi.')],[(.85,'poc',.9)])
def _(u,s,t):
    G.pose((0,2.2,0),-.06,t,tete=(-.03,0,.05*ss(.5,.65,u)));v=ss(.42,.55,u);G.mine(ouv=mix(.95,.50,v),bouche='plat',so=mix(.2,-.15,v),sa=.05,ry=mix(0,.15,v),bo=1);eclaire(KEY,(-1.6,.2,2.7),(0,2.2,1.6),'#fff0d8',60,1.4);eclaire(RIM,(2,4.2,3.4),(0,2.2,1.5),'#ffd49a',90,.8);cadre((.05,mix(.45,.62,ss(.5,.6,u)),1.62),(0,2.2,1.66),34,f=2.8,t=t,net=1.4)
@plan_('galerie',1.7,JOUR,[(.05,'Ici, on garde sept monstres.')],[(0,'whoosh',.6)],'GKDN')
def _(u,s,t):poste(t);G.pose((.1,mix(4.6,6.0,u),0),PI,t,tete=(.1,mix(.5,-.6,u),0));G.marche(s*8.4);cadre((mix(1.15,.75,u),mix(1.2,2.9,u),mix(3.2,2.2,u)),(mix(-1.4,-.7,u),10,1.6),60,f=9,t=t,net=5)
def poste(t):
    K_.pose((-3,6,.69),PI/2,t);D_.pose((-3,12,.69),PI/2,t);D_.main(0,(-.62,-1.35,.30),(-1,.2,-.3));D_.main(1,(.62,-1.35,.30),(1,.2,-.3));violon(t)
def violon(t,p=(3,6,.69),rz=-PI/2):
    a=math.sin(t*4.2);N_.pose(p,rz,t,cote=.05*math.sin(t*2.1),tors=.06*a,tete=(-.04,.16,.20));N_.tenir(0,'prise');N_.tenir(1,'prise');VI.location=(.22,-.66,1.80);VI.rotation_euler=(.10,-.85,.98);N_.main(1,(1.92,-1.55,1.42),(1,.3,-.6));d=Vector((1.25,-.10,.62)).normalized();h=Vector((-.62,-1.42,1.12))+d*.42*a;N_.main(0,h,(-1,.3,-.2),rot_=d.to_track_quat('-Y','Z').to_euler())
@plan_('kappa1',1.5,JOUR,[(.05,'Règle une : le kappa.')],[(.2,'ting',.55),(0,'tam',.8),(.3,'grenouille',.6)],'K')
def _(u,s,t):K_.pose((-3,6,.69),PI/2,t,tete=(.1,.35*math.sin(t*3),.22*math.sin(t*2.2)),sq=1+.02*math.sin(t*7));K_.mine(rx=.6*math.sin(t*3),ouv=1.1*cl(t,2.1));M['porte'][1].rotation_euler=(0,0,-1.7);eclaire(KEY,(-.9,4.7,2.8),(-3,6,1.5),'#fff0d0',75,1.2);eclaire(RIM,(-3.4,6.7,3.3),(-3,6,1.6),'#9fe8ff',30,.5);cadre((mix(-.35,-.75,u),5.55,1.55),(-3,6.02,1.62),43,f=3.5,t=t,net=2.2)
def deux(u,s,t,b1,b2):
    voir(M['porte'][1],False);K_.pose((-1.92,6,0),PI/2,t,pen=1.02*b2,tete=(-.35*b2,0,0));G.pose((-.34,6,0),-PI/2,t,pen=.80*b1,tete=(-.25*b1,0,0),haut=-.05*b1);[G.main(i,(q*1.15,-.05+.1*b1,-.2)) for i,q in enumerate((-1,1))];G.mine(ouv=0 if b1>.4 else 1,bouche='sourire');K_.mine(ouv=.05 if .3<b2 else 1.05)
@plan_('kappa2',1.8,JOUR,[(.05,'Tu le salues,'),(.85,'il doit te saluer.')],[(.15,'glisse1',.5),(.85,'glisse2',.5)],'GK')
def _(u,s,t):deux(u,s,t,back(ss(.05,.32,u))*(1-ss(.62,.8,u)),back(ss(.46,.75,u)));eclaire(KEY,(-.8,3.2,3),(-1.4,6,1.),'#fff0d0',100,1.6);eclaire(RIM,(-2.0,8.2,3.2),(-2,6,1.4),'#ffd49a',70,.8);cadre((-.95,mix(2.1,2.3,u),1.15),(-1.06,6,1.0),52,f=6,t=t,net=3.4)
@plan_('kappa3',1.6,JOUR,[(.45,'Et il se vide.')],[(.05,'eau',1),(.8,'poc',.7)],'K')
def _(u,s,t):
    b=1-.75*ss(.42,.62,u);voir(M['porte'][1],False);K_.pose((-2.0,6,0),PI/2,t,pen=1.02*b,tete=(-.35*b+.25*(1-b),0,.10*math.sin(s*30)*ss(.6,.7,u)*(1-u)));v=ss(.5,.62,u);K_.eau.scale=(max(.02,1-ss(.05,.4,u)),)*3;K_.mine(ouv=mix(.05,1.35,v),pup=mix(1,.4,v),so=.6*v,sa=-.8*v,ry=-.8*v);FLQ.hide_render=False;FLQ.location=(-1.18,6,.015);FLQ.scale=(1.1*outC(ss(.2,.9,u))+.01,)*2+(1,)
    for i,o in enumerate(GOU):q=s-.03-i*.045;o.hide_render=not(0<q<.62);o.location=(-1.28+.5*q+.04*math.sin(i*3),6+.14*math.sin(i*2.4)*(1+q),max(.03,.98-.3*q-4.2*q*q))
    eclaire(KEY,(-.2,4.0,2.6),(-1.8,6,.9),'#fff0d0',80,1.4);eclaire(RIM,(-2.4,7.6,3.0),(-2.6,6,1.4),'#9fe8ff',45,.6);cadre((-.25,4.15,.95),(-1.72,6,.88),45,f=4,t=t,net=2.35)
@plan_('nokken1',1.9,JOUR,[(.05,'Règle deux : le nøkken.'),(.95,'N’écoute pas son violon.')],[(.2,'ting',.55),(0,'tam',.8),(.1,'violon',1)],'N')
def _(u,s,t):violon(t);N_.mine(ouv=.0 if u<.45 else .6,rx=-.35,bouche='sourire');voir(M['porte'][2],False);eclaire(KEY,(.8,4.6,2.9),(3,6,1.7),'#e0fff0',80,1.3);eclaire(RIM,(3.5,6.7,3.3),(3,6,1.9),'#5fe8c0',60,.5);cadre((mix(-.25,.15,u),mix(5.2,5.6,u),1.75),(2.8,6.05,1.78),46,f=3.5,t=t,net=2.6)
@plan_('nokken2',1.5,JOUR,[(.05,'J’ai trouvé une méthode.')],[(0,'lala',1)],'GN')
def _(u,s,t):violon(t,(2.9,6.4,.69),-PI/2-.5);voir(M['porte'][2],False);w=math.sin(s*9);G.pose((.9,4.6,0),.1,t,cote=.10*w,haut=.05*abs(w),tete=(.12,.1*w,.16*w));[(G.tenir(i,'index'),G.main(i,(q*1.02,-.12,2.78),(q,.1,-.3))) for i,q in enumerate((-1,1))];G.mine(ouv=0,bouche='ouvert',bo=.5+.5*math.sin(s*18),so=.5,joue=.55);eclaire(KEY,(-.9,2.2,2.9),(.9,4.6,1.4),'#fff0d8',80,1.4);eclaire(RIM,(-.6,6.2,3.2),(.9,4.6,1.5),'#ffd49a',80,.7);cadre((.78,1.75,1.42),(1.06,4.6,1.46),42,f=4,t=t,net=2.6)
@plan_('draugr1',1.8,JOUR,[(.05,'Règle trois : le draugr.'),(.95,'Ne touche pas à son or.')],[(.2,'ting',.55),(0,'tam',.8),(.5,'pieces',.7)],'D')
def _(u,s,t):D_.pose((-3,12,.69),PI/2,t,pen=.08,cote=.05*math.sin(t*2.6),tete=(-.12,.35*math.sin(t*1.9),0));D_.main(0,(-.62,-1.5,.25),(-1,.2,-.3));D_.main(1,(.62,-1.5,.25),(1,.2,-.3));D_.mine(rx=.8*math.sin(t*1.9),ouv=.6);voir(M['porte'][3],False);eclaire(KEY,(-.7,10.6,2.9),(-3,12,1.6),'#fff0d0',90,1.3);eclaire(RIM,(-3.5,12.7,3.4),(-3,12,1.9),'#7fd8ff',70,.5);cadre((mix(.25,-.1,u),mix(11.3,11.6,u),1.5),(-2.8,12,1.66),47,f=4,t=t,net=2.6)
@plan_('draugr2',1.7,JOUR,[(.05,'J’en ai pris une.'),(.95,'Je l’ai remise.')],[(.1,'ting',.8),(.75,'grogne',.9)],'GD')
def _(u,s,t):
    v=ss(.38,.5,u);G.pose((-.55,11.4,0),0,t,tete=(.0,mix(-.12,.16,v),.02*math.sin(s*40)*v),haut=.012*math.sin(s*45)*v);G.tenir(1,'prise');voir(PIE,True);G.main(1,(1.05,-1.25,2.05),(1,.2,-.5),rot_=(1.6,0,0));PIE.rotation_euler=(-1.5,0,.6*math.sin(s*3));G.main(0,(-1.4,-.2,-.1));G.mine(ouv=mix(1.05,1.3,v),pup=mix(1,.45,v),rx=mix(.5,.55,v),bouche='sourire' if v<.5 else 'vague',sa=-.8*v,so=.3+.3*v,sueur=(s*.7)%1 if v>.5 else 0)
    D_.pose((-1.30,mix(13.6,12.5,back(ss(.2,.5,u))),0),.22,t,pen=.12,tete=(-.1,.15,.12),k=1.12);voir(COF,False);D_.mine(rx=.45,ry=.35,ouv=.62,sa=1);eclaire(KEY,(1.0,8.9,2.9),(-.5,11.4,1.5),'#fff0d8',80,1.4);eclaire(RIM,(.9,13.4,3.4),(-.9,12,1.8),'#7fd8ff',110,.8);cadre((-.62,8.55,1.55),(-.68,11.4,1.62),42,f=4.5,t=t,net=2.75)
@plan_('sept',1.9,JOUR,[(.1,'Et puis, il y a la sept.')],[(0,'whoosh',.5),(.2,'grave',.8)],'GR')
def _(u,s,t):corps7t(t);R_.mine(ouv=0);G.pose((-.62,mix(20.2,20.9,u),0),PI,t,tete=(.16,-.1,0));G.marche(s*5,.4);eclaire(KEY,(-1.0,25.2,4.2),(0,28.5,1.8),'#ffe9c4',150,1.2);cadre((.35,mix(16.4,17.3,ss(0,1,u)),mix(1.0,1.2,u)),(0,28,2.55),52,f=9,t=t,net=10)
@plan_('dort',1.5,JOUR,[(.1,'Elle dort.')],[(.1,'boite',.8)],'R')
def _(u,s,t):corps7t(t,tete=(-.06,0,.10+.02*math.sin(t)));R_.mine(ouv=0,bouche='plat',joue=.4);M['porte'][7].rotation_euler=(0,0,-1.6);eclaire(KEY,(-1.3,26.6,3.0),(0,28.5,2.3),'#ffe6c8',55,1.2);eclaire(RIM,(1.0,28.0,3.6),(0,28.6,2.4),'#ff9fc0',35,.4);cadre((mix(.22,.1,u),mix(26.35,26.6,u),2.22),(0,28.5,2.30),35,f=2.8,t=t,net=1.75)
@plan_('consigne',1.7,JOUR,[],[(0,'poc',.6),(.1,'papier',.6)],'')
def _(u,s,t):eclaire(KEY,(.2,24.9,2.8),(1.15,26.6,1.6),'#fff3dc',45,1.2);cadre((mix(1.02,1.08,u),mix(24.55,24.8,u),1.66),(1.15,26.6,1.52),40,f=5,t=t)
@plan_('pareil',1.6,JOUR,[(.35,'C’est pareil, non ?')],[(.4,'pince',.7)])
def _(u,s,t):v=back(ss(.18,.36,u));G.pose((.55,24.4,0),.2,t,tete=(0,-.1,.17*v));G.main(0,(-.70,-1.15,1.40),(-1,.1,-.8));G.tenir(0,'index');G.mine(ouv=.72,ouvd=1.05,so=-.2,sod=mix(0,.85,v),bouche='coin' if v>.5 else 'plat',rx=.15);eclaire(KEY,(-1.2,22,2.9),(.5,24.4,1.5),'#fff0d8',70,1.4);eclaire(RIM,(1.6,26.4,3.4),(.5,24.4,1.5),'#ffd49a',80,.7);cadre((.62,21.9,1.50),(.52,24.4,1.52),38,f=3,t=t,net=2.3)
NUITS=[JOUR,SOIR,dict(SOIR,lampes=.25,sol=((-.92,-.2,.30),'#d2688a',3.2,1.5),amb=.62,expo=.35),NUIT]
@plan_('eteint',2.1,lambda s:NUITS[min(3,int(s/.45))],[(.3,'22 heures.'),(1.3,'On ferme.')],[(.45,'clac',.7),(.9,'clac',.85),(1.35,'clac',1),(1.4,'coupe',1)])
def _(u,s,t):G.pose((.25,6.4,0),PI-.2,t,tete=(.35,.2*math.sin(t*3),0));cadre((-.35,mix(2.3,2.6,u),1.0),(.1,14,2.9),60,f=8,t=t,net=4)
@plan_('torche',1.7,NUIT,[(.05,'Ma torche a tenu'),(.85,'neuf secondes.')],[(.15,'clic',.8),(.6,'gresille',.6),(1.0,'meurt',.8)])
def _(u,s,t):
    G.pose((0,4.2,0),.05,t,tete=(-.15,-.12,.05),haut=.03*abs(math.sin(s*22))*(.55<u<.95));voir(TOR,True);G.tenir(0,'prise');G.main(0,(-.60,-1.35,1.70),(-1,.1,-.5),rot_=(-.25,0,-.25));G.tenir(1,'ouvert');k=abs(math.sin(s*22)) if .62<u<.95 else 0;G.main(1,(mix(.7,.25,k),-1.45,1.55),(1,.1,-.5)) if k else G.main(1,(1.35,-1.05,.9),(1,.3,-.3));on=1. if .1<u<.32 or .38<u<.43 or .5<u<.53 else .0;FX['torche']=on;G.mine(ouv=1.0 if on else .85,ry=.6,rx=-.4,bouche='sourire' if on else 'plat',so=.3 if on else -.2,sa=0 if on else .5)
    eclaire(KEY,(-1.4,1.8,2.8),(0,4.2,1.5),'#9fd8ea',62,1.3);eclaire(RIM,(1.7,6.0,3.2),(0,4.2,1.5),'#7fe0ff',80,.7);cadre((.12,1.62,1.5),(-.02,4.2,1.44),42,f=3.2,t=t,net=2.3)
@plan_('mamie',1.9,NUIT,[(.1,'Il me reste'),(.7,'la lampe à huile de mamie.')],[(.15,'allumette',.9),(.45,'flamme',.8)])
def _(u,s,t):
    G.pose((0,4.2,0),0,t,tete=(-.05,.12,.06*ss(.3,.6,u)));G.tenir(1,'prise');e=outC(ss(.0,.35,u));G.main(1,(.95,-1.45,mix(.6,2.35,e)),(1,.1,-.4),rot_=(0,0,.12*math.sin(t*4)));f=ss(.20,.36,u)*(1+.06*math.sin(s*31)+.05*math.sin(s*47));lampe_on(f);G.mine(ouv=1.05*cl(t,.7),rx=.55,ry=.2,so=.4,bouche='ouvert' if u>.4 else 'plat',bo=.3,joue=.3+.3*f);eclaire(KEY,(-1.4,1.8,2.8),(0,4.2,1.5),'#8fd0e8',28,1.3);eclaire(RIM,(-1.7,6.0,3.2),(0,4.2,1.5),'#7fe0ff',80,.7);cadre((.18,1.7,1.52),(.08,4.2,1.48),42,f=3.2,t=t,net=2.2)
@plan_('verifie',2.0,NUIT,[(.05,'La sept ?'),(.65,'Kimono. Mains. Pieds.'),(1.45,'Tout y est.')],[(0,'coche',.5),(.65,'coche',.6),(1.0,'coche',.7),(1.45,'ting',.6)],'GRT')
def _(u,s,t):
    corps7(t);tetep((0,0,-9));C_.met(LONG,LL,30);M['porte'][7].rotation_euler=(0,0,-1.25);G.pose((-1.0,25.2,.22),PI-.45,t,tete=(-.05,0,0));G.tenir(1,'prise');G.main(1,(1.25,-1.5,1.35),(1,.2,-.4),rot_=(0,0,0));lampe_on();eclaire(KEY,(1.4,26.2,1.9),(0,28.5,1.3),'#ffb870',50,.8);cadre((mix(.15,.35,u),mix(24.2,24.5,u),1.40),(-.10,28.5,.98),35,f=5,t=t,net=4)
@plan_('ras',1.7,NUIT,[(.1,'Rien à signaler.')],[(.1,'sifflote',.8),(.5,'cou',.5)],'GT')
def _(u,s,t):tetep((0,0,-9));C_.met(LONG,LL,mix(20,24,u));G.pose((0,mix(14.6,12.6,u),0),0,t,tete=(.08,0,.08*math.sin(t*4)));G.marche(s*8.2,bras=False);G.tenir(1,'prise');G.main(1,(1.55,-1.0,.72),(1,.6,-.1),rot_=(0,0,.15*math.sin(s*8)));G.main(0,(-1.45,.4*math.sin(s*8.2),-.15));lampe_on();G.mine(ouv=.0,bouche='o',bo=.05,so=.35,joue=.5);y=G.root.location[1];eclaire(KEY,(-1.1,y-2.6,2.3),(0,y,1.6),'#ffc890',55,.9);eclaire(RIM,(-1.2,17.4,3.6),(0,14,3.4),'#7fe0ff',160,1.);cadre((-.15,mix(9.4,8.8,u),1.0),(.02,14,2.45),50,f=6,t=t,net=4)
@plan_('oeil',1.5,NUIT,[(.55,'…et la tête ?')],[(0,'silence',1),(.5,'coeur',1)])
def _(u,s,t):v=ss(.30,.42,u);G.pose((0,4.2,0),0,t,tete=(0,.02,.012*math.sin(s*40)*v),resp=.3);G.mine(ouv=mix(.95,1.38,v),pup=mix(1,.32,v),so=.8*v,sa=-.55*v,bouche='plat',rx=.0,sueur=.12+.35*u if v>.6 else 0);lampe_on();G.tenir(1,'prise');G.main(1,(1.3,-1.4,1.2),rot_=(0,0,0));eclaire(KEY,(-1.4,2.2,2.6),(0,4.2,1.7),'#8fd0e8',38,1.2);cadre((0,mix(2.75,3.02,outC(v)),1.70),(0,4.0,1.68),30,f=3,t=t,net=.95)
@plan_('monte',2.1,NUIT,[],[(0,'drone',1),(.2,'cou',1),(1.2,'monte',.8)],'RT')
def _(u,s,t):corps7(t);tetep((0,0,-9));C_.met(LONG,LL,LL);M['porte'][7].rotation_euler=(0,0,-1.25);e=.82*ss(.08,.95,u);eclaire(KEY,(-1.4,26.2,2.9),(0,28.2,2.4),'#ffb870',75,.9);eclaire(RIM,(1.3,27.2,4.3),(0,28,2.9),'#7fe0ff',90,.6);cadre((mix(.1,-.7,e),mix(25.9,24.3,e),mix(1.5,1.7,e)),(mix(0,.25,e),mix(28.4,26.9,e),mix(1.55,3.15,e)),50,f=5,t=t)
@plan_('suit1',1.6,NUIT,[(.05,'Le cou sortait.')],[(0,'cou',.8),(0,'whoosh',.4)],'T')
def _(u,s,t):tetep((0,0,-9));C_.met(LONG,LL,LL);e=ss(-.2,1.1,u);eclaire(KEY,(-.6,22.9,2.2),(0,25,3.6),'#ffb870',110,.9);eclaire(RIM,(0,26.4,4.4),(0,23.6,3.6),'#7fe0ff',90,.6);cadre((mix(.1,-.35,e),mix(22.4,19.4,e),mix(2.2,1.9,e)),(mix(1.5,-1.3,e),mix(25.2,22,e),mix(3.35,3.75,e)),50,f=6,t=t)
@plan_('suit2',1.6,NUIT,[(.05,'Il traversait tout le musée.')],[(0,'cou',.8),(.3,'cristal',.7)],'T')
def _(u,s,t):tetep((0,0,-9));C_.met(LONG,LL,LL);e=ss(-.1,1.1,u);eclaire(KEY,(.9,13.6,3.6),(0,16.5,5.8),'#ffb870',150,.9);eclaire(RIM,(-.9,18.8,5.0),(0,16,5.6),'#7fe0ff',120,.7);M['lustres'][3].rotation_euler=(.05*math.sin(t*3),.04*math.sin(t*2.6),0);cadre((mix(-.7,.1,e),mix(12.9,9.2,e),mix(3.4,3.0,e)),(mix(0,.7,e),mix(16.5,13.4,e),mix(5.6,4.9,e)),52,f=7,t=t)
@plan_('suit3',1.6,NUIT,[(.05,'Et il s’arrêtait…')],[(0,'cou',.8),(.2,'coeur',1)],'GT')
def _(u,s,t):
    e=ss(0,1,u);p=C_.met(LONG,LL,LL);tetep(p+[0,-.02,-.03],0,.0,.1,1.05);T_.mine(bo=.1,ouv=.6);G.pose((0,2.75,0),0,t,resp=.3);G.tenir(1,'prise');G.main(1,(1.5,-1.1,.8),rot_=(0,0,0));lampe_on();eclaire(KEY,(-1.2,6.5,3.2),(.2,4.6,2.8),'#ffb870',50,.9);eclaire(RIM,(1.6,3.0,3.8),(.2,4.5,2.4),'#7fe0ff',90,.7);cadre((mix(-.75,-1.05,e),mix(8.6,6.4,e),mix(4.1,2.5,e)),(mix(.8,.22,e),mix(6.2,3.0,e),mix(4.0,1.75,e)),50,f=6,t=t)
@plan_('derriere',2.2,NUIT,[(.15,'derrière moi.')],[(0,'coupe',1),(.3,'souffle',1),(1.3,'cou',.6)],'GT')
def _(u,s,t):
    v=ss(.45,.62,u);G.pose((-.20,3.2,0),0,t,tete=(0,.42*v,.012*math.sin(s*42)),haut=.012*math.sin(s*47),resp=.3);G.tenir(1,'prise');G.main(1,(1.45,-1.2,.70),rot_=(.04*math.sin(s*40),0,0));lampe_on();G.mine(ouv=1.3,pup=.42,rx=mix(0,1,ss(.18,.3,u)),bouche='dents' if u>.3 else 'plat',sa=-.8,so=.6,bo=.3,sueur=(.1+s*.4)%1)
    p=(.45,mix(3.95,3.62,ss(0,.5,u)),1.64);tetep(p,-.18-.1*v,-.03,.16+.10*math.sin(s*1.6),1.05);T_.mine(bo=.12+.35*ss(.5,1,u),ouv=.85*(1 if not .30<u<.34 else .05),rx=-.75);P,L=lisser(serpent(p));C_.met(P,L,L,onde=.04,t=t);eclaire(KEY,(-1.5,.7,2.6),(0,3.3,1.5),'#8fd0e8',42,1.2);eclaire(RIM,(1.9,5.5,3.2),(.2,3.4,1.5),'#7fe0ff',90,.8);cadre((.08,mix(.8,1.0,u),1.52),(.09,3.3,1.56),41,f=5,t=t,net=2.35)
@plan_('sourit',1.0,NUIT,[],[(0,'silence',1),(.35,'dents',1)],'T')
def _(u,s,t):v=back(ss(.28,.55,u));p=(.05,3.6,1.5);tetep(p,0,-.02,.10+.10*v,1.05);T_.mine(bo=mix(.12,1.,v),ouv=mix(.7,1.36,v),pup=mix(.9,.38,v),so=.6*v,sa=.5,ride=.4+.5*v);P,L=lisser([(1.2,12,3.8),(1.5,8.5,4.2),(1.1,6,3.0),*nuque(p)]);C_.met(P,L,L,onde=.03,t=t);eclaire(KEY,(.3,2.1,.75),(.05,3.5,1.75),'#ffb060',16,.5);eclaire(RIM,(1.2,5,3),(0,3.6,1.8),'#7fe0ff',60,.6);cadre((.05,mix(2.12,2.30,v),1.74),(mix(.05,.09,v),3.4,1.76),38,roll=.06*v,f=4,t=t,net=1.0)
@plan_('cri',.9,NUIT,[],[(0,'cri',1),(0,'impact',1)])
def _(u,s,t):j=outC(ss(0,.3,u));G.pose((0,3.2,0),0,t,haut=.35*math.sin(PI*min(1,u*1.25)),sq=1+.16*math.sin(PI*min(1,u*1.6)),tete=(.2,.05*math.sin(s*60),0));[(G.tenir(i,'ouvert'),G.main(i,(q*1.75,-.7,2.75+.1*math.sin(s*50+i)),(q,.2,-.4))) for i,q in enumerate((-1,1))];G.cas.location=(0,.02,1.46+1.05*math.sin(PI*min(1,u*1.05))*j);G.cas.rotation_euler=(.4*u,.5*u,0);G.mine(ouv=1.42,pup=.28,bouche='cri',bo=1,so=1,sa=-.6,sueur=(s*1.2)%1);eclaire(KEY,(-.6,1.2,.9),(0,3.2,1.6),'#ffb060',50,.7);eclaire(RIM,(1.7,5,3.2),(0,3.2,1.6),'#7fe0ff',140,.8);cadre((0,mix(.75,1.05,j),1.55),(0,3.2,1.72),52,f=4,t=t,tremble=1.6,net=2.1)
def course(t,s,p,rz,v=15):G.pose(p,rz,t,pen=.24,tete=(.1,.0,.06*math.sin(s*v)));G.marche(s*v,.72,.42,True,1);G.tenir(1,'prise');G.main(1,(1.5,-1.15,1.45+.12*math.sin(s*v)),(1,.5,-.1),rot_=(.35*math.sin(s*v),0,0));G.tenir(0,'ouvert');lampe_on()
@plan_('fuite',2.0,NUIT,[(.1,'J’ai couru.')],[(0,'course',1),(0,'poursuite',1)],'GT')
def _(u,s,t):
    y=mix(13.2,5.4,u);course(t,s,(.12*math.sin(s*4),y,0),.06*math.sin(s*5));G.mine(ouv=1.3,pup=.45,bouche='cri' if u<.6 else 'dents',bo=.5,so=.8,sa=-.7,rx=.5*math.sin(s*6),sueur=(s*1.3)%1);p=(.70*math.sin(s*3.6+1.2),y+mix(2.3,1.25,u),2.62+.20*math.sin(s*5));tetep(p,.25*math.cos(s*3.6),-.18,.22*math.sin(s*3.6),1.5);T_.mine(bo=.8+.2*math.sin(s*14),ouv=1.25,pup=.5);P,L=lisser([(0,30,4.6),(-1.0,25,4.9),(1.0,y+9,4.5),(-.9*math.cos(s*3.6),y+5.8,3.9),*nuque(p,1.3)]);C_.met(P,L,L);eclaire(KEY,(-1.2,y-3.2,2.4),(0,y,1.4),'#8fd0e8',70,1.2);eclaire(RIM,(1.6,y+3,3.8),(0,y,1.6),'#7fe0ff',150,.9);cadre((-.15,mix(9.2,1.7,u),.85),(.05,y,1.55),50,roll=.05*math.sin(s*3),f=6,t=t,tremble=.8)
def surtrace(d,z=None):k=np.linspace(0,LS,len(SLA));q=np.array([np.interp(d,k,SLA[:,j]) for j in range(3)]);r=np.array([np.interp(d+.25,k,SLA[:,j]) for j in range(3)])-q;return q,math.atan2(r[1],r[0])+PI/2
@plan_('zigzag',2.2,NUIT,[(.1,'J’ai zigzagué.')],[(0,'course',1),(0,'poursuite',.8),(.4,'zip',.6),(1.0,'zip',.7),(1.6,'zip',.8)],'GRT')
def _(u,s,t):
    corps7(t);M['porte'][7].rotation_euler=(0,0,-1.25);d=mix(5.2,LS-1.4,u);q,a=surtrace(d);course(t,s,(q[0],q[1],.2 if abs(q[0])<2.45 and 21.1<q[1]<26.1 else 0),a,17);dd=d-1.55;p=C_.met(SLA,LS,dd);_,b=surtrace(dd);tetep(p+[0,0,-.03],b,-.1,.2*math.sin(s*7),1.25);T_.mine(bo=.9,ouv=1.2,pup=.5);eclaire(KEY,(-1,20.6,5.6),(0,23.6,1),'#a5dcec',260,1.6);eclaire(RIM,(2.4,27,5.2),(0,24,1.4),'#7fe0ff',160,1.);cadre((.0,mix(19.0,19.4,u),4.55),(0,23.7,1.05),76,roll=.03,f=9,t=t,net=5.5,tremble=.4)
def noeud(t,av=0,bosse=None,bas=0):
    w=np.clip((np.linspace(0,LS,len(SLA))-LS+1.5)/1.5,0,1)[:,None]**2*bas;return C_.met(SLA+w*np.array([[0,-.16,-.33]]),LS,LS+av,bosse)
@plan_('coince',1.7,NUIT,[(.35,'Et elle s’est coincée.')],[(.28,'tendu',1),(.3,'coupe',.8),(.45,'pince',.6)],'GT')
def _(u,s,t):
    voir(M['v'][5],False);k=ss(0,.17,u);r=.18*math.exp(-max(0,s-.29)*7)*math.cos(max(0,s-.29)*34) if s>.29 else 0;tr=.010*math.sin(s*70)*(u>.2);a=C_.met(SLA,LS,mix(LS-2.2,LS-.02,k)+r);tetep((a[0]+tr,a[1]-.02,a[2]-.04),-.45,-.05,.08*math.sin(s*20)*(u>.2)*math.exp(-s*1.2),1.05);T_.mine(bo=mix(.9,.35,ss(.3,.5,u)),ouv=1.25,pup=.55,sa=mix(.4,-.5,ss(.3,.5,u)),so=.5);G.pose((-.05,mix(18.05,17.92,k),0),PI+.55,t,pen=-.16*k,tete=(.1,-.0,0));[(G.tenir(i,'ouvert'),G.main(i,(q_*1.45,-.35,2.35),(q_,.2,-.4))) for i,q_ in enumerate((-1,1))];G.tenir(1,'prise');G.main(1,(1.45,-.7,1.15),(1,.3,-.3),rot_=(.4*r,0,0));lampe_on()
    G.mine(ouv=1.3,pup=.4,bouche='dents',sa=-.8,so=.7,sueur=(s*.8)%1);eclaire(KEY,(-2.3,17.2,2.7),(0,18.8,1.7),'#9fd8ea',75,1.);eclaire(RIM,(1.6,21.4,3.6),(0,19.2,1.8),'#7fe0ff',110,.8);cadre((-3.0,mix(18.35,18.5,u),1.62),(.0,18.52,1.62),50,f=6,t=t,net=3.3,tremble=.12+1.2*math.exp(-abs(s-.32)*9))
@plan_('regarde',1.7,NUIT,[(.05,'Sauf qu’elle ne me regardait pas,'),(1.05,'moi.')],[(.1,'silence',1),(.8,'pince2',.7)],'T')
def _(u,s,t):a=noeud(t);v=ss(.36,.46,u);tetep((a[0],a[1]-.02,a[2]-.04),0,-.02-.12*v,.10*v,1.05);T_.mine(ouv=1.1*(1 if not .30<u<.36 else .05),pup=mix(.7,1.45,v),rx=-.85*v,ry=.75*v,sa=mix(.3,-.45,v),so=.35*v,bouche='large' if v<.5 else 'o',bo=.2 if v<.5 else .05,joue=.45*v,ride=.3*(1-v));eclaire(KEY,(-.75,17.6,1.35),(0,19,1.95),'#ffb060',26,.4);eclaire(RIM,(1.3,20.8,3.3),(0,19.1,2),'#7fe0ff',60,.6);cadre((-.05,17.52,1.98),(-.02,19,1.98),35,f=3.5,t=t,net=1.0)
@plan_('boit',2.2,NUIT,[(.1,'Elle voulait l’huile.')],[(.35,'glou',1),(.75,'glou',1),(1.15,'glou',1),(1.6,'slurp',.7)],'GT')
def _(u,s,t):
    e=ss(0,.2,u);voir(M['v'][5],False);gl=max(0,math.sin((s-.35)*15.7))*(.3<s<1.7);a=noeud(t,0,(LS-.25-2.2*((s*1.27)%1),.75*(.3<s)),e);G.pose((-.34,17.75,0),PI+.45,t,tete=(-.05,-.1,-.10));G.tenir(1,'prise');G.main(1,(.55,-1.62,mix(1.4,2.35,e)),(1,.2,-.4),rot_=(-.35*e,0,0));lampe_on(max(.0,1-.85*ss(.25,.9,u))*(1+.07*math.sin(s*37)));G.mine(ouv=.55,bouche='plat',rx=-.7,sa=.05,so=-.1)
    tetep((a[0]+.0,a[1]-.04,a[2]-.06),-.42,.22*e+.05*gl,-.10,1.05);T_.mine(ouv=0 if u>.15 else .8,bouche='o',bo=.05+.12*gl,so=.4,joue=.6,ride=0,sa=-.3);eclaire(KEY,(-2.2,17.6,2.8),(-.1,18.7,1.8),'#ffb870',50,.9);eclaire(RIM,(1.5,20.6,3.4),(0,18.9,1.9),'#7fe0ff',90,.7);cadre((-2.75,18.45,1.72),(-.12,18.42,1.62),50,f=5,t=t,net=2.75)
@plan_('bosse',1.6,NUIT,[(.5,'Jusqu’à la dernière goutte.')],[(.05,'glou',.8),(.5,'glou',.7),(.95,'glou',.6)],'T')
def _(u,s,t):tetep((0,0,-9));k=np.linspace(0,LS,len(SLA));i=np.argmin(np.linalg.norm(SLA[:,:2]-np.array([-1.05,21.2]),axis=1)+(k<LS*.75)*9);C_.met(SLA,LS,LS,(k[i]+mix(1.3,-1.5,u),1.0));eclaire(KEY,(-1.0,18.9,2.6),(-1.5,21.6,1.9),'#ffb870',85,.9);eclaire(RIM,(.2,23.6,3.2),(-1.4,22,1.9),'#7fe0ff',80,.7);cadre((mix(-.25,-.15,u),18.7,1.85),(-1.15,21.6,1.92),45,f=5,t=t)
@plan_('eteinte',1.2,NOIR,[(.45,'Mince.')],[(0,'meurt',.8),(.35,'soupir',.8)])
def _(u,s,t):G.pose((0,4.2,0),0,t,tete=(-.05,.1,0));G.tenir(1,'prise');G.main(1,(1.0,-1.45,1.9),(1,.1,-.4),rot_=(0,0,0));lampe_on(.55*(1-ss(.1,.32,u))*(1+.3*math.sin(s*60)));G.mine(ouv=.55,rx=.55,ry=.2,bouche='plat',so=-.2);eclaire(RIM,(-1.7,6,3.2),(0,4.2,1.5),'#7fe0ff',50,.7);cadre((.15,1.75,1.55),(.06,4.2,1.52),40,f=3.2,t=t,net=2.2)
@plan_('matin',1.9,MATIN,[(.05,'Au matin,'),(.75,'elle avait tout oublié.')],[(0,'oiseaux',1),(.05,'musique2',1)],'R')
def _(u,s,t):corps7t(t,tete=(.02,.0,.12*math.sin(t*1.4)));v=ss(.35,.5,u);R_.mine(ouv=.85*v*cl(t,1.2) if v>.1 else 0,bouche='sourire',joue=.55,so=.25,rx=.1);M['porte'][7].rotation_euler=(0,0,-1.6);eclaire(KEY,(-1.4,26.4,3.0),(0,28.5,2.2),'#ffdca8',75,1.2);eclaire(RIM,(1.0,28.0,3.6),(0,28.6,2.4),'#ff9fc0',35,.4);cadre((mix(-.3,-.12,u),mix(25.7,26.0,u),2.1),(0,28.5,2.17),38,f=3,t=t,net=2.3)
@plan_('moinon',1.7,MATIN,[(.35,'Moi, non.')],[(.35,'poc',.9)])
def _(u,s,t):
    G.pose((-1.9,-6.72,-.16),PI,t,pen=-.10,tete=(-.05,0,.10));[G.pied(i,(q*.55,-1.55,.45)) for i,q in enumerate((-1,1))];[G.main(i,(q*1.35,-1.0,.72),(q,.6,-.2)) for i,q in enumerate((-1,1))];G.cas.rotation_euler=(-.05,.28,.35);G.cas.location=(.12,.02,1.42);v=1 if u<.62 else .5;G.mine(ouv=1.18 if v==1 else .42,ouvd=1.05 if v==1 else .5,pup=.5,bouche='vague' if v==1 else 'plat',poch=1,sa=-.35,so=.3,joue=0,ride=.6);eclaire(KEY,(-.6,-4.0,2.8),(-1.9,-6.7,1.3),'#ffe2b8',85,1.3);eclaire(RIM,(-3.7,-5.6,3),(-1.9,-6.8,1.5),'#ffc98a',60,.7);cadre((-1.78,mix(-3.35,-3.55,u),1.42),(-1.9,-6.7,1.34),40,f=3.5,t=t,net=3.0)
@plan_('plusque',1.7,MATIN,[(.05,'Une de réglée.'),(.85,'Plus que six.')],[(.1,'ting',.7)],'G')
def _(u,s,t):v=back(ss(.05,.3,u));G.pose((-.45,14.6,0),.06,t,tete=(.08*v,.05,.05));G.cas.rotation_euler=(0,.10,0);G.tenir(0,'index');G.main(0,(-1.15,-1.1,mix(.6,2.6,v)),(-1,.2,-.5),rot_=(PI,0,0));G.mine(ouv=.8*cl(t,.3),bouche='coin',poch=.8,so=.15,joue=.2);eclaire(KEY,(.9,11.9,2.9),(-.4,14.6,1.5),'#ffe2b8',90,1.4);eclaire(RIM,(1.4,16.8,3.4),(-.4,14.6,1.5),'#ffc98a',90,.8);cadre((.05,11.0,1.35),(-.62,14.6,1.5),44,f=7,t=t,net=3.4)
@plan_('cinq',1.75,MATIN,[(1.0,'La cinq…')],[(.25,'drap',1),(1.0,'silence',1)],'G')
def _(u,s,t):
    u=s/2.6;v=ss(.36,.46,u);G.pose((-.45,14.6,0),.06,t,tete=(.02,-.55*v,0),resp=.5);G.cas.rotation_euler=(0,.10,0);G.mine(ouv=mix(.8,1.32,v),pup=mix(1,.4,v),rx=-.75*v,bouche='coin' if v<.4 else 'plat',poch=.8,so=.6*v,sa=-.6*v,sueur=.2+.3*u if u>.6 else 0);V5=D.objects['voile5'];d=ss(.06,.30,u)**1.6;V5.scale=(1+.16*d,1+.16*d,mix(1,.09,d));V5.location=(.0,-.12*d,.04);eclaire(KEY,(.9,11.9,2.9),(-.6,14.6,1.5),'#ffe2b8',90,1.4);eclaire(RIM,(-1.2,15.6,3.6),(-3,18,1.9),'#ffd9a8',130,.9);cadre((.05,mix(11.0,11.35,ss(.4,1,u)),1.35),(mix(-.62,-.80,ss(.3,.6,u)),14.6,1.6),44,f=9,t=t,net=4.2)
@plan_('vide5',1.65,MATIN,[(.05,'est vide.')],[(0,'impact',1),(.45,'coeur',.8)],'G')
def _(u,s,t):
    """contrechamp : la vitrine ouverte, le drap au sol, des traces humides qui viennent vers nous"""
    o=D.objects['vit5'];m=o.matrix_world;L=lambda x,y,z:tuple(m@Vector((x,y,z)))
    V5=D.objects['voile5'];V5.scale=(1.16,1.16,.09);V5.location=(0,-.12,.04);TRA.hide_render=False
    a=math.atan2(*(np.array(L(1,0,0))-np.array(L(0,0,0)))[[1,0]]);G.pose(L(1.22,-1.55,0),a+2.5,t,tete=(.02,.35,.04*math.sin(s*30)),resp=.6);G.mine(ouv=1.35,pup=.4,rx=-.5,bouche='vague',poch=.8,so=.7,sa=-.7,sueur=(.2+s*.5)%1)
    eclaire(KEY,L(.2,-.3,3.45),L(0,0,.6),'#cfeaff',70,.7);eclaire(RIM,L(-2.6,-3.6,3.0),L(.6,-.6,1.2),'#ffd9a8',90,1.2);z=mix(0,.55,ss(0,1,u));cadre(L(-1.5+.3*z,-5.2+z,1.75),L(.22,-.4,1.42),70,f=9,t=t,net=4.9)
def temps():
    t=0
    for p in PLANS:p['f0']=round(t*FPS);t+=p['dur'];p['f1']=round(t*FPS)
    return round(t*FPS)
def applique(e):
    FX.update(e[1]);FEU.data.energy=FX['feu']*34;FLA.scale=(max(.01,FX['feu']),)*3 if False else FLA.scale;TOL.data.energy=FX['torche']*26;HUILE.hide_render=FX['torche']<.5
    for h,v in e[0]:h.vis=v;h.peint()
def pose_(p,f):
    u=(f-p['f0'])/max(1,p['f1']-p['f0']-1);s=(f-p['f0'])/FPS;p['f'](min(1.05,max(-.05,u)),s,f/FPS);FLA.scale=(max(.02,FX['feu']),)*3;return [(HS[k],dict(HS[k].vis)) for k in p['hs']],dict(FX)
def main():
    N=temps();mode=sys.argv[1];json.dump(dict(fps=FPS,images=N,plans=[{k:v for k,v in p.items() if k not in('f','L')} for p in PLANS]),open(f'{TMP}/v7.json','w'),ensure_ascii=False)
    print(len(PLANS),'plans',N,'images',N/FPS,'s')
    if mode=='temps':return
    monde();es=mode=='essai';w,h,sp=int(os.environ.get('LARG',360 if es else 720)),int(os.environ.get('HAUT',640 if es else 1280)),int(os.environ.get('ECH','4'));moteur(w,h,sp,not es);S.cycles.denoising_prefilter='FAST';S.cycles.denoising_quality=os.environ.get('DEB','BALANCED');S.cycles.max_bounces=3;S.render.threads_mode='FIXED' if 'FILS' in os.environ else 'AUTO';S.render.threads=int(os.environ.get('FILS','4'));os.makedirs(TMP+'/v7',exist_ok=True);os.makedirs(TMP+'/v7e',exist_ok=True);W_={a.split(':')[0]:a for a in sys.argv[2:]}
    for p in PLANS:
        if W_ and p['nom'] not in W_:continue
        f0,f1=p['f0'],p['f1'];fs=list(range(f0,f1));L=p['L'];ob=[o for k in p['hs'] for o in[HS[k].root,*HS[k].tq,*HS[k].q,*getattr(HS[k],'tq_extra',[])]]+PLUS+M['lustres']
        if es:a=W_.get(p['nom'],'');fs=[round(f0+float(x)*(f1-1-f0)) for x in (a.split(':')[1].split(',') if ':' in a else ['.6'])]
        elif all(os.path.exists(f'{TMP}/v7/{f:04d}.jpg') for f in fs):continue
        for o in ob:o.animation_data_clear()
        _cd.animation_data_clear();C_.c.animation_data_clear();neutre(p['hs']);E={}
        if not es:
            for f in range(f0-1,f1+1):
                E[f]=pose_(p,f);cles([HS[k] for k in p['hs']],f,PLUS+M['lustres']);_cd.keyframe_insert('lens',frame=f);_cd.dof.keyframe_insert('focus_distance',frame=f)
                for o in GOU:o.keyframe_insert('hide_render',frame=f)
                if 'T' in p['hs']:C_.cle(f)
            lineaire()
        prec=None
        for f in fs:
            q=f'{TMP}/v7/{f:04d}.jpg' if not es else f'{TMP}/v7e/{p["nom"]}_{f:04d}.jpg'
            if not es and os.path.exists(q):continue
            t0=time.time()
            if es:E[f]=pose_(p,f)
            else:S.frame_set(f)
            applique(E[f]);l=L((f-f0)/FPS) if callable(L) else L
            if l is not prec:lumiere(l);prec=l
            S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=97;S.render.filepath=q+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(q+'.tmp.jpg',q);print(p['nom'],f,round(time.time()-t0,1),flush=True)
        for o in GOU:o.animation_data_clear()
from base import _cd
if __name__=='__main__':main()
