"""Bande-son de « Deux minutes », synthetisee. python deux_minutes.py temps.json sortie.wav
Deux themes qui se coupent la parole : le shamisen inquietant du monstre, la contrebasse et les doigts qui claquent de la plongeuse. C'est toujours elle qui coupe."""
from evenements import *
D=DEB;Fi=FIN
def corde(f,d=1.,am=.996):
    n=int(d*SR);p=max(2,int(SR/f));b=R.uniform(-1,1,p);y=np.zeros(n);y[:p]=b
    for i in range(p,n,p):
        m=min(p,n-i);a=y[i-p:i];y[i:i+m]=(am*(.5*a+.5*np.roll(a,1)))[:m]
    return doux(np.tanh(2.2*filt(y,120,6500)),.001,.05)
def sham(f,t,g=.3,d=1.):pose(corde(f,d,.992),t,g,-.2,.45,mus);pose(filt(bru(.05),900,4000)*np.exp(-T(.05)/.008),t,g*.9,-.2,.2)
def claque(t,g=.4):pose(filt(bru(.10),1700,5200)*np.exp(-T(.10)/.011),t,g,.25,.35);pose(resonne(2300,.06,.006),t,g*.5,.25,.2)
def cb(f,t,g=.55):pose(np.tanh(1.5*corde(f,.55,.990)+.8*np.sin(2*np.pi*f*T(.55))*np.exp(-T(.55)/.16)),t,g,0,.12,mus)
LI=[73.4,None,87.3,92.5,110,None,98,87.3];B=.30
def groove(t0,t1,g=1.):
    i=0
    while t0+i*B<t1-.1:
        f=LI[i%8];f and cb(f,t0+i*B,.50*g)
        if i%2:claque(t0+i*B,.30*g)
        pose(filt(bru(.05),6500,12000)*np.exp(-T(.05)/.012),t0+i*B,.06*g,-.3);i+=1
def nappe(t0,t1,L,g,v=4):
    for i,f in enumerate(L):pose(doux(violon(f,t1-t0,v),min(.35,(t1-t0)/3),.25),t0,g,(-1)**i*.5,.5,mus)
def cri(d,k=1.):
    q=T(d);f=k*np.interp(q,[0,.12,d],[460,1250,820])*(1+.03*np.sin(2*np.pi*29*q));p=2*np.pi*np.cumsum(f)/SR;return doux(np.tanh(2.2*(np.sin(p)+.6*np.sin(1.503*p)+.5*np.sin(2.02*p)+.5*filt(bru(d)[:len(q)],900,5000))),.02,.3)*.5
def parle(t,n,f,g=.2,pas=.12,v=.0):
    """charabia muet : petites syllabes synthetiques, pas une voix"""
    for i in range(n):q=T(.10);a=f*(1+R.uniform(-.10,.10)+v*i);pose(doux(filt(np.sign(np.sin(2*np.pi*a*q))+.4*np.sin(4*np.pi*a*q),250,2300),.012,.04),t+i*pas,g,.0,.12)
def glisse(t,d,a,b,g=.25):q=T(d);p=2*np.pi*np.cumsum(np.interp(q,[0,d],[a,b])*(1+.02*np.sin(2*np.pi*6*q)))/SR;pose(doux(np.sin(p)+.3*np.sin(2*p),.03,.08),t,g,.3,.35)
def tap(t):pose(resonne(1700,.04,.005),t,.10,-.2,.1)
sec[:N]+=filt(R.normal(size=(N,2)),90,420,1)*.02
# 1. accroche
nappe(0,1.42,(73.4,77.8,110),.26);sham(147,.02,.42);sham(155.6,.45,.34);pose(doux(fric(1.2,60,130,18),.1,.2),.05,.25,.4,.4);parle(.12,4,82,.30,.27,-.05);pose(boum(44,1.2),.02,.8,0,.4)
pose(filt(bru(.05),900,6000)*np.exp(-T(.05)/.006),1.45,.5);groove(1.5,Fi['hook'],1);parle(1.56,4,310,.13);[tap(t) for t in(.35,.8,1.15,2.45,2.65)]
# 2. la legende
a=D['toits'];pose(whoosh(1.6,120,900),a,.35,0,.6);nappe(a,Fi['dorment'],(73.4,110,146.8),.13)
for i,f in enumerate((294,311,440,392,311,294,220,233)):sham(f,a+.15+i*.33,.30)
glisse(a+.1,2.4,180,420,.10);n_=D['nom'];pose(whoosh(.7,200,1800),n_,.4,.3,.4);pose(boum(42,1.4),n_+.65,.95,0,.5);sham(147,n_+.65,.5);sham(155.6,n_+.95,.4);sham(294,n_+1.2,.34)
u=D['huile'];[pose(doux(filt(bru(.16),400,2600)*np.exp(-T(.16)/.05),.01,.04),u+t,.40,-.4,.2) for t in np.arange(.2,2.1,.45)];[glisse(u+t,.16,500,900,.10) for t in np.arange(.2,2.1,.45)];pose(doux(filt(bru(2.2),200,900),.3,.3),u,.05,-.5);sham(233,u+.05,.3);sham(220,u+.75,.34);sham(311,u+1.4,.3)
o=D['dorment'];nappe(o,Fi['dorment'],(155.6,164.8,233),.18,5);pose(whoosh(1.6,150,3500),o+.3,.45,0,.4);pose(boum(46,1.),o+.95,.8,0,.4)
# 3. elle s'en moque
c=D['cinq'];groove(c,Fi['cinq'],1)
for i in range(7):t=c+.10+i/2.3;t<Fi['cinq']-.1 and pose(filt(bru(.14),1500,8000)*np.repeat(R.random(20),int(.14*SR)//20+1)[:int(.14*SR)]*np.exp(-T(.14)/.05),t+.08,.36,-.1,.05)
# 4. « regarde-moi ! »
m=D['moi'];pose(whoosh(.35,200,3000),m,.5,0,.3);pose(cri(1.55),m+.28,.60,0,.5);pose(boum(38,1.4),m+.3,1.1,0,.5);nappe(m+.25,Fi['moi'],(69.3,73.4,77.8,164.8),.32,5);[sham(155.6,m+.3+i*.09,.35,.4) for i in range(8)]
f=D['friture'];[tap(f+t) for t in(.15,.4)];parle(f+1.05,6,300,.14,.13);cb(73.4,f+1.05,.5);claque(f+1.35,.3);cb(87.3,f+1.5,.5);claque(f+1.8,.35);[pose(whoosh(.09,500,1800),f+1.05+i*.143,.10,.2) for i in range(10)]
p_=D['pardon'];glisse(p_+.35,.45,420,210,.20);parle(p_+.75,2,190,.18,.22,.18)
b=D['bonbon'];groove(b,b+.9,.9);parle(b+.28,2,330,.15,.17,.12);pose(resonne(1400,.2,.03),b+.95,.4,.1,.2);glisse(b+.97,.22,600,1500,.16);pose(resonne(2350,.9,.16),b+1.22,.45,.3,.5);pose(boum(170,.1),b+1.22,.4,.3);pose(boum(90,.16),b+1.6,.35,.3)
# 5. huit metres
h_=D['huit'];nappe(h_,Fi['huit'],(73.4,103.8,110,155.6),.24,5);pose(doux(fric(2.1,70,170,26),.1,.2),h_,.30,0,.3);parle(h_+.15,5,95,.26,.16);parle(h_+1.0,4,130,.32,.16);pose(boum(46,1.),h_+1.0,.8,0,.4);[sham(147*2**(i/12),h_+.1+i*.17,.28,.4) for i in range(12)]
e=D['personne'];parle(e+.5,4,300,.13,.14);parle(e+1.9,6,285,.14,.135);cb(110,e+.5,.45);claque(e+.95,.28);cb(98,e+1.15,.45);cb(73.4,e+1.9,.55);pose(boum(60,.7),e+2.72,.6,0,.3);claque(e+2.95,.45)
z=D['aie'];pose(doux(filt(bru(1.8),250,900),.4,.6),z,.05,0,.5);pose(resonne(3100,.4,.05),z+.45,.12,.2,.6);[pose(violon(f,.9,6.5)*np.linspace(1,.6,int(.9*SR))[:len(violon(f,.9,6.5))],z+.5+i*.42,.30,.1,.6,mus) for i,f in enumerate((440,415,370))]
# 6. bouge pas
g=D['bouge'];groove(g,g+2.4,.75);parle(g+.25,3,300,.14,.13)
for t in(.68,1.3):pose(resonne(900,.12,.018)+.6*filt(bru(.12),1500,7000)*np.exp(-T(.12)/.008),g+t,.60,-.3 if t<1 else 0,.2)
glisse(g+1.32,.35,700,300,.14)
# 7. fin heureuse, pour elle
w=D['etendoir'];groove(w,D['selfie']+2.0,1.05);[pose(boite(k*2,1.2),w+i*B*2,.18,.2,.5,mus) for i,k in enumerate((294,370,440,349,294,440,392,370))]
s_=D['selfie'];parle(s_+1.2,2,310,.15,.16,.1);pose(resonne(1900,.10,.012),s_+1.96,.5,.2,.2);pose(filt(bru(.14),900,7000)*np.exp(-T(.14)/.02),s_+1.99,.6,.2,.3);glisse(s_+2.0,.5,2500,5200,.05)
x=D['photo'];pose(resonne(660,1.2,.2),x+.05,.10,0,.6);parle(x+1.0,4,320,.14,.14,.05);pose(doux(filt(bru(.32),2500,7000),.03,.08),x+.95,.12,.2);nappe(x+1.2,Fi['photo']+.1,(73.4,77.8),.18)
y=D['neuf'];nappe(y,Fi['neuf'],(69.3,73.4,110),.24);pose(resonne(622,1.4,.35),y+.05,.40,.1,.7);pose(boum(42,1.2),y+.35,.8,0,.4);parle(y+.4,5,88,.26,.2)
v=D['lavage'];glisse(v+.12,.5,380,250,.12);parle(v+.8,4,300,.15,.13);cb(73.4,v+.8,.6);claque(v+1.1,.35);cb(87.3,v+1.25,.5);claque(v+1.55,.4)
q=T(.72);pose(doux(filt(bru(.72),500,1600)*np.linspace(.2,1,len(q)),.2,.02),v+1.5,.04);pose(filt(bru(.09),400,5000)*np.exp(-T(.09)/.014),v+2.22,.85,0,.25);pose(boum(150,.14),v+2.22,.4)
mixe()
