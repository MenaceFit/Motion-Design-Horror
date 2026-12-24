"""« Dans mon immeuble », episode 1 : La dame du troisieme (banshee). python troisieme.py temps | essai plan[:u,u] ... | rendu [plans]
Animation image par image : 12 poses par seconde, tout est repose a chaque image, sans flou de mouvement."""
from immeuble import *
from base import _cd
import json,time
FPS=12;PLANS=[];X12,X8,X9,X14,X5=(PX(k) for k in('12','8','9','14','5'));TX_,TY=TC
def plan_(nom,dur,lieux,sub=(),son=()):
    def d(f):PLANS.append(dict(nom=nom,dur=dur,lieux=lieux.split(),sub=[list(x) for x in sub],son=[list(x) for x in son],f=f));return f
    return d
JI=random.Random(0);H={};O={}
def j(a):return JI.uniform(-a,a)
def P(k,p,rz=0,tete=(0,0,0),**q):
    h=H[k];voir(h.root,True)
    if k=='D':h.rid.hide_render=True
    h.pose((p[0]+j(.0012),p[1]+j(.0012),p[2]),rz+j(.006),tete=(tete[0]+j(.010),tete[1]+j(.010),tete[2]+j(.008)),**q);return h
def met(n,p,r=(0,0,0),k=1.):o=O[n];voir(o,True);o.location=p;o.rotation_euler=r;o.scale=(k,k,k) if isinstance(k,(int,float)) else k
def assis(k,p,rz=0,z=.47,**q):
    h=P(k,p,rz,haut=z-H[k].h[0],**q)
    for i,w in enumerate((-1,1)):h.pied(i,(w*.075,-.27,z-.24),.25)
    return h
def cl(t,g=0):
    """clignement : 0 ferme, 1 ouvert"""
    v=(t+g)%2.9;return 0. if v<.09 else .45 if v<.17 else 1.
sob=lambda s:.5+.5*math.sin(s*7.5)*(.6+.4*math.sin(s*2.1))
NUI=dict(ciel=['#4a6a8a','#35547a','#22385f','#141f40'],sol=((.3,-.6,.6),'#8fb4ff',.12,4),halo=('#fff',0,0),brume=('#0f1a30',60,0,0),amb=.35,expo=.5)
JOU=dict(NUI,ciel=['#fff0d8','#e8e4f0','#b8d0f0','#8fb4e8'],amb=.55,expo=.35)
SOI=dict(NUI,ciel=['#5a6a9a','#46568c','#2c3b6e','#1c2650'],amb=.42,expo=.35)
def lum_palier(n,k=1.,f=1.,froid='#7fb8d8'):x=PX(n);lumiere(NUI);eclaire(K,(x+1.1,-1.9,2.7),(x,-.2,1.),'#ffd29a',52*k);eclaire(F,(x-2.4,-2.6,1.9),(x,-.3,1),froid,34*f,1.4)
def lum_cuis(k=1.,f=1.):lumiere(NUI);eclaire(K,(TX_,TY,1.71),(TX_,TY,0),'#ffc77a',34*k,.34);eclaire(F,(-.4,CY-2.4,2.6),(0,CY+1.6,.9),'#ffd9b0',46*f,1.6);eclaire(R,(2.2,CY+.6,2.3),(-1.4,CY+1.4,.7),'#8fc4e8',16*f,.8)
def table(n=3):
    for k,a in enumerate((2.75,4.60,.35)[:n]):met('ta%d'%k,(TX_+.33*math.cos(a),TY+.30*math.sin(a),.668),(0,0,a*.7))
def meubles(bloc=False,tilt=1.):
    met('ch0',(-1.80,CY+1.42,0),(-.16*tilt,0,PI/2)) if bloc else met('ch0',(TX_-.82,TY-.02,0),(0,0,PI/2))
    met('ch1',(TX_+.86,TY+.06,0),(0,0,-PI/2+.1));met('ch2',(TX_,TY+.86,0),(0,0,0));met('bou',(-.36,CY+2.6,.91),(0,0,.3))
TAB=lambda **q:assis('Y',(TX_,TY+.80,0),0,**q)
def pleure(h,s,t,**k):h.mine(lar=1,t=t,sa=-1,so=.35,sou=-.9,ouv=mix(.55,.95,cl(t,.6)),onde=.6*sob(s),**k)
# ================= LES PLANS =================
@plan_('pleure',3.25,'p14',[(.1,'Dans mon immeuble,'),(1.15,'quand la dame du troisième'),(2.2,'pleure devant ta porte…')],[(0,'nuit',1),(.1,'pleurs',1),(.0,'gouttes',1)])
def _(u,s,t):
    fl=1 if int(s*12)%17 not in(3,4,9) else .25;lum_palier('14',.75*fl,.9);h=P('D',(X14,-.74,0),PI,pen=.10+.035*sob(s),cote=.02*math.sin(s*3),tete=(-.35-.05*sob(s),.10*math.sin(s*1.3),0));h.main(0,(-.36,-.60,1.50));h.main(1,(.35,-.60,1.38+.03*sob(s)));met('lan',(X14,-.80,.004),(0,0,.3),(mix(.8,1.7,u),mix(.6,1.25,u),1));cadre((X14+mix(.50,.18,u),mix(-4.5,-3.0,u),mix(1.0,1.28,u)),(X14,-.5,mix(1.15,1.38,u)),48,f=8,net=mix(3.8,2.3,u))
@plan_('tourne',2.25,'p14',[(.15,'quelqu’un meurt'),(1.05,'chez toi.')],[(0,'grave',1),(.08,'craque',1),(1.05,'coeur',1)])
def _(u,s,t):
    e=ss(.0,.24,u);lum_palier('14',.55,1.15,'#a9dcea');h=P('D',(X14,-.74,0),mix(PI,2*PI+.02,e),pen=.06*e,tete=(mix(-.3,.02,e),.22*(1-e),mix(0,.30,ss(.45,.62,u))));h.rid.hide_render=False;h.mine(lar=1,t=t,ouv=mix(.2,1.15,ss(.22,.32,u)),pup=mix(1,.62,ss(.45,.6,u)),sa=-.5,sou=-.5);h.main(0,(-.33,-.05,.62));h.main(1,(.33,-.05,.62));met('lan',(X14,-.80,.004),(0,0,.3),(1.8,1.3,1));cadre((X14,mix(-3.0,-2.30,ss(.2,1,u)),1.52),(X14,-.8,mix(1.50,1.58,ss(.2,.5,u))),mix(40,31,ss(.45,.6,u)),f=7,net=mix(2.1,1.33,ss(.2,1,u)))
@plan_('toujours',2.25,'f',[(.1,'Toujours'),(.75,'le lendemain.')],[(.75,'interrupteur',1),(0,'vent',.8),(.75,'cloche',.7)])
def _(u,s,t):
    lumiere(dict(NUI,ciel=['#6a7cac','#3b5490','#20336a','#101b42'],etoiles=1.2,amb=1.2));fenetres(lambda e,k:(e*7+k*3)%5!=0 and not((e,k)==(4,1) and s>.75));NE.met(t,(0,FY-3.5,6),(14,7,13));cadre((-.3,FY-11.5+.5*u,5.6),(-.55,FY,7.1),34,f=16)
@plan_('pons',2.75,'p12',[(.1,'Devant le 12 : monsieur Pons.'),(1.65,'94 ans.')],[(0,'porte',.7),(1.6,'pouf',1)])
def _(u,s,t):
    v=s>=1.6;lum_palier('12',1.1,.7);PORTES['12'].rotation_euler[2]=1.25;eclaire(R,(X12+.2,1.1,1.9),(X12,-.2,.7),'#ffcf8a',22,.5);h=P('P',(X12,-.02,0),.06,tete=(.05,.08*math.sin(s*3),.06*math.sin(s*6)))
    h.mine(sou=1,ouv=.8*cl(t,1.),go=.18);h.main(0,(-.36+.05*math.sin(s*13),-.12,1.02));h.main(1,(.23,-.1,.45))
    if v:
        voir(h.root,False);[voir(q,True) for q in h.pi]
    cadre((X12-.25,-2.55,1.05),(X12,0,mix(.78,.74,u)),40,f=8)
@plan_('poisson',3.75,'p8',[(.1,'Devant le 8 :'),(.95,'le poisson rouge.'),(2.35,'Elle a pleuré quand même.')],[(0,'pleurs',1),(.95,'plouf',.8),(2.3,'mouche',1)])
def _(u,s,t):
    lum_palier('8',1.15,.8);met('ch2',(X8+.18,-.62,0),(0,0,.15),(1,1,.92));met('poi',(X8+.18,-.64,.435),(0,0,0),1.25);met('fis',(X8+.17+.03*math.sin(s*1.4),-.64,.435+.195+.005*math.sin(s*4)),(PI*.94+.06*math.sin(s*3),0,.3),2.1);b=ss(.58,.66,u)
    h=P('D',(X8-.42,-.42,0),.85,pen=.42+.03*sob(s),tete=(-.10-.05*sob(s)-.25*b,.1,.08*math.sin(s*2)));pleure(h,s,t,ry=-.7,rx=.5,go=.25+.25*sob(s));h.main(0,(-.10,-.44,1.20+.03*sob(s)));h.main(1,(.10,-.44,1.20+.03*sob(s)));h.cad.hide_render=True;cadre((X8+.15,-2.95+.2*u,1.12),(X8-.04,-.5,.98),46,f=8)
@plan_('tapis',2.6,'p9',[(.1,'Alors ici, tout le monde'),(1.2,'a le même paillasson.')],[(0,'whoosh',.6),(1.2,'tampon',1)])
def _(u,s,t):lum_palier('9',1.1,.8);e=outC(u*1.3);cadre((X9+mix(.0,.0,e),mix(-1.35,-1.05,e),mix(2.3,.98,e)),(X9,mix(-.20,-.33,e),0),mix(50,47,e),roll=mix(-.10,.03,e),f=10)
@plan_('roux',3.1,'p9',[(.1,'Madame Roux met la musique'),(1.35,'très, très fort.'),(2.3,'Au cas où.')],[(0,'porte',.6),(.1,'basse',1)])
def _(u,s,t):
    lum_palier('9',1.05,.9);PORTES['9'].rotation_euler[2]=.80;b=abs(math.sin(s*2*PI));eclaire(R,(X9+.4,1.0,1.8),(X9+.2,-.3,.8),'#ff9ad0' if int(s*2)%2 else '#8fd0ff',26,.5);h=P('X',(X9+.20,.02,0),.05,tete=(-.16*b,.35*ss(.70,.76,u)-.5*ss(.80,.86,u),.10*math.sin(s*PI)),haut=.0);h.corps.location.z+=.0
    h.mine(ouv=1.12*cl(t,.4),pup=.62,so=.6,sa=-.4,sou=-.3,rx=.75*ss(.70,.76,u)-1.5*ss(.80,.86,u));h.main(0,(-.29,-.06,.98));h.main(1,(.29,-.06,.98));cadre((X9-.05,-2.35,1.02),(X9+.08,0,.86),40,f=8)
@plan_('mina',4.25,'c',[(.1,'Moi, c’est Mina.'),(1.05,'J’ai huit ans.'),(2.1,'J’habite au 5, avec Mamie.')],[(0,'boite',1),(2.1,'bouilloire',.6)])
def _(u,s,t):
    lum_cuis(1.,1.);meubles();table(2);w=ss(.0,.07,u)*(1-ss(.24,.32,u));a=ss(.46,.56,u);h=assis('M',(TX_-.02,TY+.80,0),0,z=.50,tete=(.04+.10*a,.18*math.sin(s*1.2)*(1-a)+.45*a,.08-.20*a));h.mine(ouv=cl(t,.8),sou=1,go=.32*w+.1*a,so=.3,rx=.6*a,ry=.4*a);h.main(0,(mix(-.20,-.30,w),-.24,mix(.70,1.08+.05*math.sin(s*14),w)));h.main(1,(.18,-.26,.70))
    y=P('Y',(TX_+.50+.02*math.sin(s),TY+.98,0),-.35,pen=.10,haut=.14,tete=(-.12,-.35*a,.05));y.mine(ouv=.75*cl(t,1.9),sou=1,rx=-.6);y.main(0,(TX_+.10+.05*math.sin(s*7)*a,TY+.74,mix(1.0,1.29,a)),True);y.main(1,(.20,-.18,.52));cadre((TX_-.10,CY-.72+.25*u,1.18),(TX_+.10,TY+.8,.95),38,f=6,net=2.75)
@plan_('escalier',4.5,'p3 esc rampe',[(.1,'La dame, je la croise'),(1.2,'dans l’escalier.'),(2.45,'Elle me regarde'),(3.35,'longtemps.')],[(0,'pas',1),(0,'gouttes',.8),(2.4,'grave',.5)])
def dame_marche(u,s,t):
    lum_palier('3',1.0,1.0);eclaire(R,(-3.6,-2.2,3.0),(-1.8,-.6,1.2),'#9fdcea',34,.8);x=mix(.95,-.62,ss(.0,.62,u));h=P('M',(x,-1.55,0),mix(-PI/2+.25,-PI/2+1.0,ss(.5,.66,u)),tete=(.25*ss(.4,.6,u),-.55*ss(.35,.6,u)-.6*ss(.62,.72,u),0))
    h.marche(s*8.6 if u<.62 else 0,.12 if u<.62 else 0);h.mine(ouv=cl(t),so=.1,sa=.35,sou=-.2,rx=-.6*ss(.4,.6,u));d=P('D',(-1.81,-.66,.68),mix(.62,.70,u),sq=.62,pen=.10,tete=(-.12,mix(.35,-.05,ss(.1,.7,u)),.10));d.mine(lar=.8,t=t,ouv=.9*cl(t,.5),rx=mix(.7,.35,ss(.1,.7,u)),ry=-.5,sa=-1,so=.3,sou=-.6);d.main(0,(-.16,-.34,.52));d.main(1,(.16,-.34,.52));cadre((-.75,-4.8+.5*u,1.35),(-1.0,-.8,1.05),49,f=9,net=3.7)
@plan_('langue',1.9,'p3 esc rampe',[(.1,'Moi, je lui tire'),(.85,'la langue.')],[(.75,'pouet',1)])
def _(u,s,t):
    lum_palier('3',1.1,.9);eclaire(R,(-1.2,-2.9,1.3),(-.35,-1.5,.75),'#ffe0b8',30,.8);l=ss(.36,.44,u);h=P('M',(-.35,-1.5,0),-.25,pen=.08*l,tete=(.02,-.1,.18*l));h.mine(ouv=1 if l<.5 else .55,ouvd=None if l<.5 else .15,sa=.6,so=.1,sou=.2,go=.55*l,langue=l*(1+.12*math.sin(s*22)));h.main(0,(mix(-.2,-.26,l),mix(-.1,-.16,l),mix(.35,.74,l)));h.main(1,(mix(.2,.26,l),mix(-.1,-.16,l),mix(.35,.74,l)));cadre((-.62,-2.75,.78),(-.33,-1.5,.70),34,f=5)
@plan_('nuit',2.75,'c',[(.1,'Un soir, ça a pleuré'),(1.35,'tout près.')],[(0,'pleurs_loin',1),(0,'horloge',1)])
def _(u,s,t):
    lum_cuis(.95,.35);meubles();e=ss(.30,.38,u);h=assis('M',(TX_-.02,TY+.80,0),0,z=.50,tete=(mix(-.30,.06,e),-.75*e,0));h.mine(ouv=mix(.7,1.1,e),pup=mix(1,.75,e),rx=-.75*e,ry=mix(-.6,0,e),so=.6*e,sa=-.5*e,sou=mix(.4,-.2,e));h.main(0,(-.12+.03*math.sin(s*9)*(1-e),-.30,.70));h.main(1,(.16,-.28,.70));y=assis('Y',(TX_+.84,TY+.06,0),-PI/2+.75,tete=(-.1*(1-e),-.35*e,0));y.mine(ouv=.7,rx=-.4*e,sou=.1);y.main(0,(-.08,-.26,.66+.03*math.sin(s*8)*(1-e)));y.main(1,(.08,-.26,.66-.03*math.sin(s*8)*(1-e)));cadre((TX_-.35,CY-1.45+.2*u,1.25),(TX_+.36,TY+.6,.92),43,f=8)
@plan_('dessous',2.6,'c',[(.75,'Devant chez nous.')],[(0,'pleurs',.9),(0,'gouttes',1.2),(.7,'grave',1)])
def _(u,s,t):
    lum_cuis(.9,.6);d=P('D',(-2.72,CY+1.13,0),PI/2);d.mine(lar=1,t=t);eclaire(R,(-3.7,CY+1.12,.45),(-2.2,CY+1.12,.0),'#a9e4f4',160,.15);PORTES['c'].location=(0,0,.075);met('raie',(-2.30,CY+1.13+.03*math.sin(s*2.5),0));met('lan',(-2.02+.12*u,CY+1.13,.003),(0,0,.4),(mix(.3,1.55,ss(0,1,u)),mix(.5,1.7,ss(0,1,u)),1));cadre((-.80-.25*u,CY+.80,.42),(-2.2,CY+1.13,.16),40,f=7,net=1.35)
@plan_('deux',1.75,'c',[(.1,'Chez nous,'),(.75,'on est deux.')],[(0,'horloge',1)])
def _(u,s,t):lum_cuis(.95,.30);meubles();table(1);h=assis('M',(TX_-.30,TY+.80,0),0,z=.50,tete=(.0,-.35,0));h.mine(ouv=1.05,pup=.8,rx=-.7,so=.5,sa=-.6,sou=-.3);y=assis('Y',(TX_+.32,TY+.80,0),0,tete=(0,-.25,0));y.mine(ouv=.85,rx=-.6,sou=.1);[q.main(i,(w*.13,-.28,.70)) for q in(h,y) for i,w in enumerate((-1,1))];cadre((TX_-.02,CY-.35,1.10),(TX_,TY+.8,.98),40,f=6)
@plan_('deux_y',1.35,'c',[(.1,'Mamie.')],[(0,'coeur',.8)])
def _(u,s,t):lum_cuis(.95,.35);meubles();y=assis('Y',(TX_+.32,TY+.80,0),0,tete=(.02,-.10,.05));y.mine(ouv=.8*cl(t,2.0),sou=.7,sa=-.3);cadre((TX_+.22,CY+.98-.06*u,1.13),(TX_+.31,TY+.8,1.06),34,f=5)
@plan_('deux_m',1.6,'c',[(.1,'Et moi.')],[(0,'coeur',1)])
def _(u,s,t):lum_cuis(.95,.35);meubles();e=ss(.35,.5,u);h=assis('M',(TX_-.30,TY+.80,0),0,z=.50,tete=(.02,-.10*(1-e),0));h.mine(ouv=mix(.95,1.14,e),pup=mix(.9,.58,e),so=.7*e,sa=-.8,sou=-.5,onde=.6*e,rx=-.5*(1-e));cadre((TX_-.20,CY+.98-.12*u,1.13),(TX_-.30,TY+.8,1.05),34,f=5)
def porte_mina(u,s,t,pousse=1.,ou=0.,tete=(0,0,0),x=-1.33):
    eclaire(R,(-1.55,CY-.75,1.45),(x-.1,CY+1.4,.72),'#ffdcb4',26,.7)
    met('ch0',(-1.80,CY+1.42,0),(-.16*pousse,0,PI/2));h=P('M',(x,CY+1.40,0),-PI/2+ou,pen=.30*pousse,tete=tete);h.pied(0,(-.08,.02,0));h.pied(1,(.08,.24,.0),-.3)
    for i,y in enumerate((1.26,1.54)):h.main(i,(-1.70,CY+y,.50),True)
    return h
@plan_('chaise',2.75,'c',[(.1,'J’ai bloqué la porte'),(1.3,'avec une chaise.')],[(.0,'racle',1),(1.25,'coup',1)])
def _(u,s,t):
    lum_cuis(.95,.45);meubles();e=ss(.05,.44,u);x=mix(-.55,-1.33,e);h=porte_mina(u,s,t,mix(.55,1,e),x=x,tete=(.05,.70,0));met('ch0',(x-.47,CY+1.42,0),(-.16*ss(.40,.46,u),0,PI/2))
    if e<1:h.marche(s*13,.10,False);[h.main(i,(x-.37,CY+y,.50),True) for i,y in enumerate((1.26,1.54))]
    h.mine(ouv=1.1,pup=.7,so=.2,sa=.6,sou=-.6,go=0,onde=.5);table(2);met('lan',(-1.96,CY+1.13,.003),(0,0,.4),1.3);cadre((-1.35,CY-1.55+.2*u,.95),(-1.42,CY+1.4,.72),44,f=8)
@plan_('tasses',3.0,'c',[(.1,'Mamie, elle,'),(1.0,'a sorti trois tasses.')],[(.35,'tasse',1),(1.2,'tasse',1),(2.05,'tasse',1.2)])
def _(u,s,t):
    lum_cuis(1.,.45);meubles(True);y=P('Y',(TX_+.02,TY+.76,0),0,pen=.20,haut=.12,tete=(-.12,0,0));y.pied(0,(-.1,0,.12));y.pied(1,(.1,0,.12));y.mine(ouv=.55,ry=-.6,sou=.5);a=[(2.75,.35),(4.60,1.2),(.35,2.05)];m=(-.18,-.26,.80);C=[]
    for k,(g,q) in enumerate(a):
        c=(TX_+.33*math.cos(g),TY+.30*math.sin(g),.668)
        if s>q-.42:e=ss(q-.42,q,s);z=(TX_+mix(.10,c[0]-TX_,e),mix(TY+.36,c[1],e),c[2]+.20*(1-e)*1.0);met('ta%d'%k,z,(0,0,g*.7));C.append((z,q))
    if C:z,q=C[-1];e=ss(q+.05,q+.35,s);y.main(0 if len(C)<3 else 1,(mix(z[0],TX_,e)+(-.05 if len(C)<3 else .05),mix(z[1]+.05,TY+.42,e),z[2]+.09+.08*e),True)
    y.main(1 if len(C)<3 else 0,((.20 if len(C)<3 else -.20),-.26,.74));cadre((TX_+.02,TY-1.45+.12*u,1.42),(TX_,TY+.28,.80),40,f=6)
@plan_('viens',2.25,'c',[(.1,'« Viens t’asseoir,'),(1.1,'ma puce. »')],[(0,'horloge',.8)])
def _(u,s,t):lum_cuis(1.,.4);meubles(True);table();y=TAB(tete=(.02,-.42,.10));y.mine(ouv=.85*cl(t,1.7),rx=-.55,sou=.9,sa=-.4,go=.14*(math.sin(s*11)>.0)*(s<1.8));y.main(0,(-.34,-.14,.72+.03*abs(math.sin(s*7))));y.main(1,(.16,-.30,.71));cadre((TX_-.55,TY-.98+.06*u,1.12),(TX_-.02,TY+.7,.96),40,f=6)
@plan_('pasmaint',1.75,'c',[(.1,'« Pas maintenant ! »')],[(0,'coup',.8)])
def _(u,s,t):lum_cuis(.95,.5);meubles(True);h=porte_mina(u,s,t,1.,.0,tete=(.02,1.15,0));h.mine(ouv=1.,rx=.6,sa=.9,so=-.1,sou=-.5,go=.45*(.5+.5*abs(math.sin(s*9)))*(s<1.2)+.0);cadre((-1.18,CY-.15,.92),(-1.36,CY+1.4,.80),36,f=6)
@plan_('crie',3.4,'c',[(.05,'« VA-T’EN ! »'),(1.15,'« C’EST TOI'),(2.0,'QUI LES TUES ! »')],[(.05,'impact',1),(1.15,'impact',.8),(2.0,'impact',1.2)])
def _(u,s,t):
    lum_cuis(.8,.35);meubles(True);b=max(math.exp(-6*abs(s-q)) for q in(.12,1.2,2.05));h=porte_mina(u,s,t,1.+.3*b,.10,tete=(.16+.10*b,.80,.0));h.mine(ouv=.85-.25*b,sa=1.,so=-.2,sou=-.4,go=.55+.45*b,larg=1.1,lar=.6*ss(.55,.7,u),t=t);[h.main(i,(-1.72+.06*b,CY+y,.48+.05*b),True) for i,y in enumerate((1.24,1.56))];cadre((-1.62+.05*j(1)*b,CY-.05+.10*u,.66),(-1.46,CY+1.4,.80),mix(42,35,u),roll=.05,f=6)
@plan_('pardon',4.4,'p5',[(.35,'Elle a arrêté de pleurer.'),(2.5,'Elle a dit : « Pardon. »')],[(0,'silence',1),(.3,'goutte',1),(2.4,'soupir',1)])
def _(u,s,t):
    lum_palier('5',.7,.8);met('lan',(X5,-.72,.004),(0,0,.3),(1.6,1.2,1));h=P('D',(X5-.05,-.62,0),PI-1.45,pen=.06,tete=(mix(.02,-.38,ss(.45,.72,u)),-.45+.2*ss(.5,.7,u),.06));w=ss(.22,.32,u)*(1-ss(.44,.54,u));h.mine(lar=mix(1,.25,ss(.25,.45,u)),t=t*(1-ss(.1,.2,u)),ouv=mix(1.02,.42,ss(.42,.6,u)) if w<.3 else .2,sa=-1,so=.4,sou=-.7,ry=-.6*ss(.4,.6,u),go=.16*(ss(.58,.62,u)-ss(.70,.74,u)));h.main(1,(.02,-.50,1.46));h.main(0,(mix(-.20,-.05,w),mix(-.18,-.27,w),mix(1.05,1.62,w)));h.cad.hide_render=True;cadre((X5+1.05,-2.05+.08*u,1.50),(X5+.04,-.55,1.52),35,f=6)
@plan_('matin',4.5,'c',[(.1,'J’ai tenu toute la nuit.'),(2.2,'Au matin, Mamie'),(3.25,'était vivante.')],[(0,'oiseaux',1),(2.2,'boite',.8)])
def _(u,s,t):
    lumiere(JOU);eclaire(K,(2.2,CY-.6,2.5),(-1.3,CY+1.4,.3),'#ffd98a',150,.5);eclaire(F,(-1.6,CY-2.2,1.8),(-1,CY+1.4,.6),'#ffe9d0',34,1.5);meubles(True);table()
    w=ss(.62,.70,u);h=P('M',(-1.42,CY+1.30,0),.30,haut=-.16,pen=-.06,cote=-.08,tete=(mix(-.28,.18,w),.55*w,mix(-.30,.05,w)),);[h.pied(i,(q*.09,-.33,.02),-.9) for i,q in enumerate((-1,1))];h.mine(ouv=1.05*w,sou=mix(.1,1,w),go=.4*w,rx=.6*w,ry=.6*w,so=.5*w);h.main(0,(-.12,-.20,.16));h.main(1,(.12,-.20,.16));met('cou',(-1.40,CY+1.10,.24),(.62,0,.3));y=P('Y',(-.93+.0,CY+1.24,0),-.95,pen=.28,tete=(-.18,-.05,.05));y.mine(ouv=.7,sou=1,rx=-.3,ry=-.5);y.main(0,(-1.30,CY+1.10,.80+.02*math.sin(s*5)*(1-w)),True);y.main(1,(.18,-.20,.45));cadre((-.95,CY-1.25+.2*u,.95),(-1.27,CY+1.3,.62),43,f=8)
@plan_('gagne',1.9,'c',[(.1,'J’avais gagné.')],[(0,'fanfare',1)])
def _(u,s,t):lumiere(JOU);eclaire(K,(2.2,CY-.6,2.5),(-.4,CY+1.2,.6),'#ffd98a',130,.5);eclaire(F,(-1.6,CY-2.2,1.8),(-.3,CY+1.2,.7),'#ffe9d0',40,1.5);meubles();table();z=abs(math.sin(s*6.2));h=P('M',(-.62,CY+.72,.16*z),.15*math.sin(s*6),sq=1+.08*(z-.5),tete=(.12,0,.10*math.sin(s*6)));h.mine(ouv=.0 if z>.6 else .9,sou=1,go=.75,so=.7,larg=1.1);[h.main(i,(q*(.24+.03*math.sin(s*12)),-.05,1.02)) for i,q in enumerate((-1,1))];cadre((-.60,CY-1.45,.62),(-.60,CY+.8,.78),42,f=6)
@plan_('fauteuil',4.75,'c',[(1.0,'Le soir,'),(2.0,'son fauteuil était vide.')],[(0,'silence',1),(.2,'horloge_lente',1)])
def _(u,s,t):lumiere(SOI);eclaire(K,(1.2,CY+.2,2.5),(1.7,CY+2.1,.6),'#8fb8f0',34,.7);eclaire(F,(.55,CY+2.7,1.9),(1.7,CY+2.1,.6),'#cfe0ff',18,.4);meubles();O['ch1'].location=(0,0,-9);O['ch2'].location=(0,0,-9);met('cha',(1.74,CY+2.20,.92),(-.14,0,-.45));met('bou',(-.36,CY+2.6,.91),(0,0,.3));cadre((mix(.95,1.12,u),CY-.15+.25*u,1.05),(1.72,CY+2.1,.72),42,f=7)
@plan_('seule',4.25,'c',[(.2,'J’avais chassé la dame.'),(2.2,'Mamie est morte'),(3.05,'quand même.')],[(0,'horloge_lente',1),(3.0,'grave',.5)])
def _(u,s,t):
    lumiere(SOI);eclaire(K,(.2,CY+.0,2.6),(.9,CY+1.5,.6),'#8fb8f0',46,.7);eclaire(F,(2.2,CY+2.0,1.9),(.9,CY+1.3,.8),'#cfe0ff',16,.4);eclaire(R,(.5,CY-.9,1.2),(1.1,CY+1,.7),'#b9cdf5',9,.8);meubles();h=P('M',(1.12,CY+1.02,0),-.28,pen=.06,tete=(-.10-.18*ss(.5,.7,u),.0,.03));h.mine(ouv=mix(.95,.70,ss(.5,.62,u)),lar=ss(.52,.75,u),t=t,sa=-1,so=.5,sou=-.9,onde=.8*ss(.5,.6,u),ry=-.4);[h.main(i,(q*.05,-.20,.42)) for i,q in enumerate((-1,1))];o=O['cha'];met('cha',(1.05,CY+.83,.41),(.0,0,-.28),(.50,1,.52));[h.main(i,(q*.07,-.285,.41)) for i,q in enumerate((-1,1))];cadre((mix(.86,.92,u),CY-.62+.32*u,.90),(1.10,CY+1.0,.72),40,f=6)
@plan_('previent',4.2,'p3 esc rampe',[(.1,'La dame ne tue personne.'),(2.35,'Elle prévient.')],[(0,'nappe',1),(2.3,'cloche',.8)])
def _(u,s,t):[voir(x,False) for x in G['rampe']];lum_palier('3',.9,.9);eclaire(R,(-3.4,-2.0,2.9),(-1.8,-.6,1.4),'#cfeef4',40,.7);d=P('D',(-1.81,-.66,.68),.45,sq=.62,pen=.08,tete=(mix(-.18,.02,ss(.4,.58,u)),-.18+.15*ss(.4,.6,u),.08));d.mine(lar=.9,t=t,ouv=.95*cl(t,.5),sa=-1,so=.35,sou=-.4,ry=mix(-.7,0,ss(.4,.58,u)));d.main(0,(-.13,-.30,.62));d.main(1,(.10,-.31,.58));cadre((-1.32,-2.55+.25*u,1.66),(-1.78,-.6,1.66),38,f=6)
@plan_('fils',4.0,'p12',[(.1,'Sa dernière nuit, monsieur Pons'),(2.1,'a appelé son fils.')],[(0,'nappe',1),(0,'telephone',.8)])
def _(u,s,t):
    lum_palier('12',1.05,.8);PORTES['12'].rotation_euler[2]=1.35;eclaire(R,(X12+.2,1.1,1.9),(X12,-.2,.7),'#ffcf8a',26,.5);met('ch1',(X12+.18,-.28,0),(0,0,.1));h=assis('P',(X12+.18,-.34,0),.05,tete=(.04,.10,.16+.05*math.sin(s*5)));h.mine(ouv=.0 if (s%1.9)>1.1 else .8,sou=1,go=.22+.22*abs(math.sin(s*8)),so=.4,lar=.35,t=t);h.main(1,(.215,-.04,1.02));h.main(0,(-.17+.02*math.sin(s*6),-.26,.74));p=h.ma[1].location;a=h.root.rotation_euler[2];met('tel',(X12+.18+.215,-.42,1.08),(0,.10,1.5),.95);d=P('D',(X12-.60,-.52,0),.35,pen=.10,tete=(-.22,.25,.12));d.mine(lar=1,t=t,ouv=.6*cl(t,.7),sa=-1,so=.3,sou=.35,rx=.6,ry=-.6);d.main(1,(X12-.05,-.40,.92),True);d.main(0,(-.12,-.26,1.02));cadre((X12-.15,-3.5+.2*u,1.16),(X12-.17,-.3,1.02),45,f=8)
@plan_('histoire',3.4,'p8',[(.1,'Le 8 a lu une histoire'),(1.75,'à son poisson.')],[(0,'nappe',1),(1.7,'plouf',.6)])
def _(u,s,t):
    lum_palier('8',1.15,.9);met('ch2',(X8+.36,-.62,0),(0,0,.15),(1,1,.92));met('poi',(X8+.36,-.64,.435),(0,0,0),1.25);met('fis',(X8+.36+.09*math.sin(s*1.7),-.64+.05*math.cos(s*1.7),.435+.115+.01*math.sin(s*4)),(0,0,(PI if math.cos(s*1.7)>0 else 0)),1.6);h=P('Z',(X8-.28,-.60,0),.62,haut=-.17,pen=.12,tete=(-.05,.12,.10*math.sin(s*2)));[h.pied(i,(q*.13,-.34,.02),-.8) for i,q in enumerate((-1,1))];h.mine(ouv=.9*cl(t,.3),rx=.3 if s>1.6 else -.1,ry=.1 if s>1.6 else -.8,sou=.9,go=.12+.20*abs(math.sin(s*8)));met('liv',(X8-.10,-.86,.36),(.95,0,.62));[h.main(i,p,True) for i,p in enumerate(((X8-.25,-.86,.36),(X8+.04,-.70,.36)))];cadre((X8+.02,-2.85+.15*u,.85),(X8+.0,-.6,.58),43,f=7)
@plan_('donne',3.25,'p3 esc rampe',[(.1,'Elle pleure pour te donner'),(1.65,'une nuit.')],[(0,'nappe',1),(1.6,'cloche',1)])
def _(u,s,t):[voir(x,False) for x in G['rampe']];lum_palier('3',1.1,.7);eclaire(R,(-1.0,-2.0,2.4),(-1.8,-.6,1.6),'#ffd6a0',46*ss(.0,.7,u)+6,.6);d=P('D',(-1.81,-.66,.68),.18,sq=.62,pen=.06,tete=(.0,.02,.05+.03*math.sin(s)));d.mine(lar=1,t=t,ouv=.92*cl(t,.0),sa=-1,so=.45,sou=mix(-.5,.45,ss(.4,.7,u)));cadre((-1.62,-1.95+.15*u,1.72),(-1.79,-.6,1.72),32,f=5)
@plan_('manque',5.5,'c',[(.2,'Moi, ma nuit,'),(1.7,'je l’ai passée'),(3.0,'à tenir une chaise.')],[(0,'nappe',1),(3.0,'coeur_lent',1)])
def _(u,s,t):
    lum_cuis(1.05,.32);meubles(True);table();h=porte_mina(u,s,t,.8,tete=(-.12,.10,0));h.mine(ouv=.75*cl(t,.2),sa=.3,so=.1,sou=-.5,ry=-.3);y=TAB(tete=(.0,-.62+.05*math.sin(s*.9),.06));y.mine(ouv=.85*cl(t,1.),rx=-.6,sou=.55,sa=-.7);y.main(0,(-.16,-.30,.71));y.main(1,(.16,-.30,.71));e=ss(.10,.50,u);cadre((-2.0,CY-.72-.08*u,1.10),(mix(-1.02,-.60,e),CY+1.9,.86),mix(50,58,e),f=8,net=mix(2.2,3.9,ss(.12,.45,u)-ss(.55,.75,u)))
@plan_('savait',5.75,'c',[(.15,'Mamie le savait.'),(1.75,'Une tasse pour elle.'),(3.05,'Une pour moi.'),(4.3,'Une pour la dame.')],[(0,'nappe',1),(1.75,'tasse',1),(3.05,'tasse',1),(4.3,'tasse',1.2)])
def _(u,s,t):
    lum_cuis(mix(1.1,.72,ss(1.5,2.,s)),.35);meubles(True);table();y=TAB(tete=(-.02,-.10,.05));y.mine(ouv=.7*cl(t,1.),ry=-.5,sou=.5,sa=-.5);y.main(0,(-.24,-.22,.70));y.main(1,(.24,-.22,.70));C=[(TX_+.33*math.cos(a),TY+.30*math.sin(a),.72) for a in(2.75,4.60,.35)];c=np.array((TX_,TY+.45,.90))
    for q,p in zip((1.55,2.85,4.1),(C[1],C[0],C[2])):c=c*(1-ss(q,q+.35,s))+np.array(p)*ss(q,q+.35,s)
    e=ss(1.55,1.95,s);cadre((mix(TX_,c[0],.75)-.05,mix(TY-1.25,c[1]-.92,e),mix(1.32,1.22,e)),tuple(c),mix(42,27,e),f=mix(6,4,e))
@plan_('enleve',2.6,'c',[(.1,'Alors j’ai enlevé'),(1.2,'la chaise.')],[(.3,'racle',1)])
def _(u,s,t):
    lumiere(SOI);eclaire(K,(TX_,TY,1.71),(TX_,TY,0),'#ffc77a',26,.34);eclaire(F,(-.2,CY-2.0,2.4),(-1.2,CY+1.4,.7),'#a9c4f0',34,1.2);meubles();e=ss(.12,.70,u);x=mix(-1.33,-.62,e);h=porte_mina(u,s,t,1-.8*ss(.05,.2,u),x=x,tete=(-.05,.65,0));met('ch0',(x-.47,CY+1.42,0),(-.16*(1-ss(.05,.15,u)),0,PI/2));h.marche(s*10 if 0<e<1 else 0,.09 if 0<e<1 else 0,False);[h.main(i,(x-.37,CY+y,.50),True) for i,y in enumerate((1.26,1.54))];h.mine(ouv=.75,lar=.7,t=t,sa=-.9,so=.4,sou=-.5);cadre((-.95,CY-1.6,.98),(-.98,CY+1.4,.74),46,f=8)
@plan_('ouvre',3.1,'c',[(.9,'Et j’ai ouvert.')],[(.3,'porte_grince',1),(1.2,'nappe',1)])
def _(u,s,t):
    lumiere(SOI);eclaire(K,(TX_-.6,TY-.4,1.9),(-2.4,CY+1.1,1.0),'#ffc77a',30,.34);e=ss(.12,.62,u);PORTES['c'].rotation_euler[2]=-1.75*e;eclaire(R,(-3.5,CY+.3,2.5),(-2.6,CY+1.1,1.3),'#a9e4f4',42,.6);eclaire(F,(-.2,CY-1.6,2.2),(-1.6,CY+1.1,.8),'#a9c4f0',16,1.2);d=P('D',(-2.80,CY+1.13,0),PI/2-.35,pen=.05,tete=(-.22,-.05,.10));d.mine(lar=1,t=t,ouv=.95*cl(t,.4),sa=-1,so=.4,sou=-.5,ry=-.6);d.main(0,(-.10,-.27,1.02));d.main(1,(.10,-.27,1.00));h=P('M',(-1.52,CY+.98,0),-PI/2+.12,tete=(.36,.0,0));h.mine(ouv=.95,lar=.7,t=t,sa=-1,so=.5,sou=-.4,ry=.6);cadre((-.02,CY+.18,1.00),(-2.25,CY+1.08,1.04),50,f=9,net=2.3)
@plan_('avant',4.1,'c',[(.15,'Elle pleurait Mamie'),(2.0,'depuis plus longtemps'),(3.05,'que moi.')],[(0,'nappe',1),(0,'pleurs_doux',1)])
def _(u,s,t):lumiere(SOI);PORTES['c'].rotation_euler[2]=-1.75;eclaire(K,(-1.2,CY+.4,2.0),(-2.7,CY+1.13,1.5),'#ffd09a',34,.4);eclaire(R,(-3.6,CY+.4,2.6),(-2.7,CY+1.1,1.5),'#a9e4f4',34,.6);eclaire(F,(-1.2,CY+.4,2.0),(0,0,0),'#fff',0);d=P('D',(-2.72,CY+1.13,0),PI/2-.30,pen=.10+.02*sob(s),tete=(-.16,.0,.12));pleure(d,s,t,ry=-.45);d.main(0,(-.09,-.26,1.12));d.main(1,(.09,-.26,1.10));cadre((-1.36-.10*u,CY+.76,1.42),(-2.7,CY+1.13,1.53),36,f=5)
@plan_('calin',4.0,'c',[(1.3,'On a été deux.')],[(0,'nappe',1),(.7,'laine',1),(1.3,'cloche',.8)])
def _(u,s,t):
    lumiere(SOI);PORTES['c'].rotation_euler[2]=-3.02;eclaire(K,(-.5,CY-.4,2.1),(-1.8,CY+1.1,.7),'#ffcf96',62,.5);eclaire(R,(-3.5,CY+.6,2.4),(-1.9,CY+1.1,.9),'#a9e4f4',44,.6);eclaire(F,(-1.9,CY-1.6,1.4),(-1.8,CY+1.1,.7),'#c9b4f0',12,1.2);meubles();e=ss(.0,.24,u);d=P('D',(-1.98,CY+1.10,0),PI/2-.50,sq=.70,pen=.18+.06*e,tete=(-.26,-.10,.20*e));d.mine(lar=1,t=t,ouv=mix(.8,0,ss(.16,.26,u)),sa=-1,so=.4,sou=mix(-.4,.5,ss(.3,.5,u)));h=P('M',(mix(-1.38,-1.66,e),CY+mix(.92,.96,e),0),-PI/2-.55,pen=.10,cote=.04*math.sin(s*1.6),tete=(-.02,-.75*e,.10*e));h.mine(ouv=mix(.8,0,ss(.10,.2,u)),lar=.7,t=t,sa=-1,so=.4,sou=mix(-.4,.4,ss(.35,.5,u)));h.main(0,(-1.94,CY+.92,mix(.45,.66,e)),True);h.main(1,(-1.94,CY+1.20,mix(.45,.62,e)),True);d.main(1,(-1.52,CY+1.06,mix(.7,.50,e)),True);d.main(0,(-1.56,CY+.84,mix(.8,.44,e)),True);cadre((-.45,CY-.72+.12*u,1.16),(-1.80,CY+1.03,.84),38,f=7)
@plan_('apres',4.5,'p14',[(.1,'Maintenant, quand elle pleure'),(1.65,'devant une porte,'),(2.9,'je monte avec elle.')],[(0,'nappe',1),(0,'pleurs_doux',.7)])
def _(u,s,t):
    lum_palier('14',1.1,.9);met('lan',(X14-.25,-.80,.004),(0,0,.3),(1.4,1.1,1));e=ss(.30,.60,u);d=P('D',(X14-.26,-.76,0),PI-.55,pen=.07+.02*sob(s),tete=(mix(-.2,-.25,e),mix(.1,.40,e),0));d.mine(lar=1,t=t,ouv=.7*cl(t),sa=-1,so=.4,sou=-.3,ry=-.6*e,rx=.4*e);d.main(0,(.0,-.28,1.2));x=mix(X14+1.7,X14+.30,ss(0,.46,u));h=P('M',(x,-.95,0),mix(-PI/2,-PI+.75,ss(.40,.55,u)),tete=(.30*e,.15*e,0))
    if u<.46:h.marche(s*9,.11,False)
    h.mine(ouv=cl(t,1.),sou=.7,ry=.6*e,rx=-.2);q=h.root.rotation_euler[2];c,n=math.cos(q),math.sin(q);L=lambda a,b,z:(h.root.location[0]+a*c-b*n,h.root.location[1]+a*n+b*c,z);met('pla',L(0,-.30,.43),(0,0,q));[met('ta%d'%k,L(a,-.30,.462),(0,0,k*2.)) for k,a in enumerate((-.12,.0,.12))];[h.main(i,(w*.20,-.27,.42)) for i,w in enumerate((-1,1))];d.main(1,(X14+.12,-.98,mix(1.1,1.0,e)),True);cadre((X14+.95,-3.45+.2*u,1.12),(X14+.06,-.7,.98),44,f=8)
@plan_('frappe',4.25,'p14 dos',[(.55,'« Ouvrez. »'),(1.95,'« Il vous reste une nuit. »')],[(0,'toctoc',1),(.95,'porte_grince',.8),(1.9,'cloche',1)])
def _(u,s,t):
    lum_palier('14',.35,.6);e=ss(.22,.42,u);eclaire(R,(X14+.05,1.0,1.7),(X14,-1.1,.8),'#ffd08a',2+90*e,.5);PORTES['14'].rotation_euler[2]=1.6;D.objects['fond14'].hide_render=True;h=P('M',(X14+.10,-.62,0),PI-.08,tete=(.10,0,.05));h.mine(ouv=.95*cl(t,1.1),sou=.6,sa=-.4,so=.3,lar=.3,t=t,go=.25*abs(math.sin(s*9))*((.5<s<1.1)+(1.9<s<3.2)));met('pla',(X14+.10,-.32,.43));[met('ta%d'%k,(X14+.10+a,-.32,.462),(0,0,k*2.)) for k,a in enumerate((-.12,.0,.12))];[h.main(i,(w*.20,-.27,.42)) for i,w in enumerate((-1,1))];d=P('D',(X14-.36,-.98,0),PI+.12,pen=.10,tete=(-.12,.0,.10));d.mine(lar=1,t=t,ouv=.85*cl(t,.5),sa=-1,so=.35,sou=mix(-.4,.3,e));d.cad.hide_render=False;cadre((X14-.05,1.70-.15*u,1.12),(X14-.10,-.7,1.06),46,f=6,net=2.3)
@plan_('fin',7.5,'f',[(.4,'Chez toi, personne ne viendra'),(1.9,'pleurer devant la porte.'),(4.0,'Alors n’attends pas.'),(5.4,'Appelle-les ce soir.')],[(0,'vent',.7),(0,'nappe',1),(4.0,'cloche',1)])
def _(u,s,t):lumiere(dict(NUI,ciel=['#8a86b4','#4f62a0','#2a3f7c','#16234f'],etoiles=1.2,amb=1.25));e=ss(0,.95,u);fenetres(lambda a,k:((a*7+k*3)%11)/11<mix(.12,1.05,ss(.05,.60,u)));NE.met(t,(0,FY-3.2,6.5),(18,6.0,14));cadre((0,mix(FY-9.5,FY-20.,e),mix(8.2,3.4,e)),(0,FY,mix(8.0,6.0,e)),42,f=16)
def temps():
    t=0
    for p in PLANS:p['f0']=round(t*FPS);t+=p['dur'];p['f1']=round(t*FPS)
    return round(t*FPS)
def monde(besoin):
    global K,F,R,NE
    H.update(creer());K,F,R=aire('k'),aire('f'),aire('r');NE=Neige(1500)
    for l in besoin:
        if l[0]=='p':palier(l[1:])
    if 'esc' in besoin:escalier()
    if 'f' in besoin:facade()
    O.update(cuisine());v=O['liv']=vide('liv');b=Bati();b.box(.17,.24,.018,mat('#c4323a',.5,'toile',3),(-.088,0,0),(0,.22,0),b=.004);b.box(.17,.24,.018,mat('#c4323a',.5,'toile',3),(.088,0,0),(0,-.22,0),b=.004);[b.box(.155,.225,.022,mat('#fff6e2',.8),(q*.080,0,.018),(0,-q*.22,0),b=.004) for q in(-1,1)];b.fin('liv_g',v);v=O['raie']=vide('raie');m=D.materials.new('raie');m.use_nodes=True;T=m.node_tree;e=T.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*lin('#a9ecff'),1);e.inputs[1].default_value=5;T.links.new(e.outputs[0],next(q for q in T.nodes if q.type=='OUTPUT_MATERIAL').inputs[0]);b=Bati();[b.box(.01,w,.075,m,(0,y,.04),v=0) for y,w in((-.36,.20),(-.02,.24),(.34,.22))];b.fin('raie_g',v)
def pose_(p,f):
    JI.seed(f*7+3);ciel_f(*{'matin':('#ffe9c0',1.6),'gagne':('#ffe9c0',1.6),**{k:('#3a5796',.8) for k in('fauteuil','seule','enleve','ouvre','avant','calin')}}.get(p['nom'],('#16305e',.8)));montre(*p['lieux'])
    for h in H.values():voir(h.root,False)
    for o in O.values():voir(o,False)
    NE.ob.hide_render='f' not in p['lieux'];R.hide_render=True;PORTES['c'].location=(0,0,0)
    for g in PORTES.values():g.rotation_euler[2]=0
    p['f'](min(1.,(f-p['f0'])/max(1,p['f1']-p['f0']-1)),(f-p['f0'])/FPS,f/FPS)
def main():
    N=temps();mode=sys.argv[1];json.dump(dict(fps=FPS,images=N,plans=[{k:v for k,v in p.items() if k!='f'} for p in PLANS]),open(f'{TMP}/i1.json','w'),ensure_ascii=False);print(len(PLANS),'plans',N,'images',N/FPS,'s',flush=True)
    if mode=='temps':return
    es=mode=='essai';E_=os.environ.get;W_={a.split(':')[0]:a for a in sys.argv[2:]};PS=[p for p in PLANS if not W_ or p['nom'] in W_];dos=f'{TMP}/i1e' if es else f'{TMP}/i1';os.makedirs(dos,exist_ok=True);monde({l for p in PS for l in p['lieux']});moteur(int(E_('LARG',360 if es else 612)),int(E_('HAUT',640 if es else 1088)),int(E_('ECH','4')),False);S.cycles.denoising_prefilter='FAST';S.cycles.denoising_quality='FAST';S.cycles.max_bounces=2;S.render.threads_mode='FIXED' if 'FILS' in os.environ else 'AUTO';S.render.threads=int(E_('FILS','4'));S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=97
    if E_('INV'):PS.reverse()          # un second processus part de la fin : ils se rejoignent
    for p in PS:
        f0,f1=p['f0'],p['f1'];a=W_.get(p['nom'],'');fs=[round(f0+float(x)*(f1-1-f0)) for x in(a.split(':')[1].split(',') if ':' in a else ['.7'])] if es else range(f0,f1)[::-1 if E_('INV') else 1]
        for f in fs:
            q=f'{dos}/{p["nom"]}_{f-f0:03d}.jpg' if es else f'{dos}/{f:04d}.jpg'
            if not es and os.path.exists(q):continue
            t0=time.time();pose_(p,f);S.render.filepath=q+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(q+'.tmp.jpg',q);print(p['nom'],f,round(time.time()-t0,1),flush=True)
if __name__=='__main__':main()
