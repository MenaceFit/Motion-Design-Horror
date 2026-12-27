"""Bande-son de « Chut », synthetisee, sans voix. python chut.py temps.json sortie.wav
Le film est un jeu de volume : on chuchote (pizzicati, souffle du geant), la chute s'emballe, la sonnerie sature, puis plus rien. Le silence fait la peur."""
from evenements import *
D_=DEB;Fi=FIN;B=.30
def corde(f,d=1.,am=.996):
    n=int(d*SR);p=max(2,int(SR/f));y=np.zeros(n);y[:p]=R.uniform(-1,1,p)
    for i in range(p,n,p):m=min(p,n-i);a=y[i-p:i];y[i:i+m]=(am*(.5*a+.5*np.roll(a,1)))[:m]
    return doux(filt(y,90,5000),.001,.05)
def dort(t,d,g,k=1.):
    """souffle du geant : inspiration grave puis expiration plus longue"""
    q=T(d);e=np.sin(np.pi*np.clip(q/d,0,1))**1.5;pose((filt(bru(d),70*k,330*k)*(1+.35*np.sin(2*np.pi*23*q))+.6*np.sin(2*np.pi*41*k*q))*e,t,g,0,.45)
def nappe(t0,t1,L,g,v=4):
    for i,f in enumerate(L):pose(doux(violon(f,t1-t0,v),min(.5,(t1-t0)/3),.25),t0,g,(-1)**i*.5,.6,mus)
def marimba(f,t,g=.3,pan=0.):q=T(.5);pose((np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*3.93*f*q)*np.exp(-q/.03))*np.exp(-q/.13),t,g,pan,.3,mus)
def taiko(t,g=1.,f=62):pose(boum(f,.9),t,g,0,.35);pose(filt(bru(.12),250,2600)*np.exp(-T(.12)/.016),t,.45*g,0,.3)
def cuivre(f,d,g,t,b=1.):q=T(d);p=2*np.pi*np.cumsum(f*(1-.06*np.exp(-q/.05)))/SR;c=np.clip(q/(.25*d),0,1);x=sum(np.sin(h*p)/h**(1.7-.7*c*b) for h in range(1,16));pose(doux(np.tanh(1.4*x),.04,.25),t,g,0,.5,mus)
def chute_(t,d,a,b,g):q=T(d);p=2*np.pi*np.cumsum(np.geomspace(a,b,len(q))*(1+.012*np.sin(2*np.pi*7*q)))/SR;pose(doux(np.sin(p)+.25*np.sin(2*p),.03,.06),t,g,0,.35)
def voix(t,d,f0,g):
    """le geant : grondement formantique sans mot"""
    q=T(d);f=f0*np.interp(q/d,[0,.2,1],[.8,1.12,.7]);p=2*np.pi*np.cumsum(f)/SR;src=np.sign(np.sin(p))*.6+np.sin(p*.5)+.35*bru(d)[:len(q)];m=np.interp(q/d,[0,.4,1],[0,1,.15]);x=filt(src,60,330)*1.6+filt(src,350,620)*(1-m)+filt(src,700,1500)*m*.9
    pose(doux(np.tanh(1.8*x)*(1+.25*np.sin(2*np.pi*19*q)),.07,.35),t,g,0,.6)
def pierre(t,d,g):
    pose(doux(filt(bru(d),35,190),.15,.5),t,1.5*g,0,.4);pose(fric(d,120,70,42),t,.40*g,-.2,.5)
    for i in range(int(d*9)):c=t+R.uniform(0,d*.9);f=R.uniform(180,900);pose(resonne(f,.12,.018)+.5*filt(bru(.12),500,3500)*np.exp(-T(.12)/.012),c,.13*g*R.uniform(.4,1),R.uniform(-.8,.8),.5)
# 1. la ville qui chuchote : plongee, puis pizzicati de souris
h=D_['hook'];pose(whoosh(1.5,150,2600),h,.55,0,.3);pose(whoosh(1.1,2600,240),h+.95,.40,.1,.4);taiko(h+.02,.55);cuivre(73.4,1.35,.13,h);taiko(h+1.35,1.05,48);cuivre(55,1.6,.24,h+1.35);nappe(h+1.35,h+2.6,(220,261.6,329.6),.10)
dort(h+1.5,1.9,.42);dort(D_['dort']+.35,1.7,.50,.85);[marimba(f,D_['dort']+i*B,.22,(-1)**i*.3) for i,f in enumerate((440,523,659,523,440,392))]
MEL=(440,None,523,None,494,440,None,392,440,None,659,None,587,523,None,494);a,b=D_['chut'],D_['colis'];i=0
while a+i*B/2*1.5<b-.05:
    t=a+i*B*.75;f=MEL[i%16]
    if f:pose(pizz(f,.45),t,.30,.15*(-1)**i,.3,mus)
    if i%4==0:pose(pizz(110 if i%8 else 146.8,.6),t,.40,-.1,.25,mus)
    i+=1
c=D_['chut'];pose(doux(filt(bru(.55),2600,8500)*rampe(.55,.2,1,.7,.1),.05,.2),c+.85,.24,0,.35)
c=D_['chaussettes'];[pose(filt(bru(.09),200,1300)*np.exp(-T(.09)/.02),c+.05+j*.21,.42,(-1)**j*.25,.15) for j in range(6)]
c=D_['coq'];q=T(.42);x=np.sign(np.sin(2*np.pi*np.cumsum(rampe(.42,330,520,470,300))/SR));pose(doux(filt(x,140,520),.03,.08),c+.62,.30,.1,.15);pose(filt(bru(.10),300,2200)*np.exp(-T(.10)/.015),c+1.02,.35,.1,.2)
c=D_['colis'];pose(filt(bru(.35),500,3600)*rampe(.35,.2,1,.3,.8,0),c,.16,0,.2);[pose(pizz(f,.9),c+.80,.34,p_,.5,mus) for f,p_ in((392,-.3),(466,.0),(554,.3))];pose(boum(52,1.2),c+.80,.7,0,.4);nappe(c+.8,Fi['colis'],(277,311,415),.14,6)
# 2. l'horloge avance
def tic(t,g,f):pose(resonne(f,.10,.012)+.3*filt(bru(.10),2500,8000)*np.exp(-T(.10)/.003),t,g,0,.35)
[tic(D_['colis']+1.0+j*.45,.30+.1*j,(1500,1150)[j%2]) for j in range(2)]
c=D_['tic'];tic(c+.02,.85,1500);tic(c+.46,.85,1150);pose(boum(58,.4),c+.02,.5);pose(boum(58,.4),c+.46,.5)
c=D_['glisse']
for j,f in enumerate((523,622,740,880,1047)):pose(pizz(f,.3),c+.03+j*.19-.008*j*j,.36,(-1)**j*.4,.2,mus);pose(whoosh(.14,500,2200),c+j*.19,.20,(-1)**j*.4)
chute_(c+.80,.40,950,520,.18)
# 3. la chute : taikos en accelere, cordes qui montent, sifflet qui descend
c=D_['chute'];f_=D_['attrape'];chute_(c,1.3,1500,330,.20);pose(whoosh(1.35,300,1500),c,.55,0,.2)
t=c
while t<f_-.05:
    u=(t-c)/(f_-c);taiko(t,.55+.3*u,64);pose(filt(bru(.05),5000,11000)*np.exp(-T(.05)/.012),t+.10,.20,.3);t+=.30-.13*u
for j in range(int((f_-c)/.10)):f=146.8*2**(((0,3,7,10)[j%4]+(j//8))/12);pose(violon(f*2,.13,7)*np.linspace(1,.4,int(.13*SR)),c+j*.10,.24+.10*j/40,(-1)**j*.3,.2,mus)
r=D_['rebond']
for k,(o,fs) in enumerate(((.12,(2093,3140)),(.55,(1760,2640)))):[pose(resonne(f,.9,.14),r+o,.36,(-1)**k*.2,.4) for f in fs];pose(filt(bru(.10),700,5000)*np.exp(-T(.10)/.012),r+o,.6);pose(boum(130,.2),r+o,.6)
s=D_['saut'];pose(whoosh(1.2,220,1100),s,.75,0,.2);pose(whoosh(.4,900,3500),s,.4,-.2);cuivre(220,1.25,.12,s);cuivre(293.7,1.25,.10,s)
a_=f_;pose(filt(bru(.14),300,3500)*np.exp(-T(.14)/.018),a_+.02,.9,0,.25);pose(boum(74,.8),a_+.02,1.,0,.3);pose(resonne(2350,.5,.05),a_+.02,.25,.1,.4);pose(doux(filt(bru(.7),500,1900),.2,.4),a_+.55,.10,0,.2);[pose(corde(f,1.2),a_+.45+j*.10,.22,.2,.5,mus) for j,f in enumerate((293.7,440,587))];tic(a_+1.20,.55,1500);tic(a_+1.42,.65,1150)
# 4. DRIIING, puis plus rien
z=D_['dring'];d=Fi['dring']-z;q=T(d);frap=.35+.65*(np.sin(2*np.pi*22*q)>0)*np.exp(-((q*22)%1)*1.4);x=sum(g*np.sin(2*np.pi*f*q+3*np.sin(2*np.pi*22*q)*.05) for f,g in((2480,1),(3110,.8),(4270,.45),(5630,.3),(1240,.3)))
fin=np.clip((d-q)/.004,0,1);pose((x*frap+.35*filt(bru(d),1800,9000)[:len(q)]*frap)*fin,z,.52,0,.0);pose(np.tanh(2*filt(bru(d),200,1200)[:len(q)]*frap)*fin,z,.25,0,0);pose(boum(60,.6),z,.8)
v=D_['silence'];pose(doux(np.sin(2*np.pi*7800*T(1.1)),.01,.8),v+.02,.022)                 # l'oreille qui siffle, seule
for t,g in((v+.62,.55),(v+.80,.34)):pose(boum(50,.4),t,g)
# 5. il se reveille
o=D_['oeil'];pierre(o,2.5,1.);pose(boum(34,2.6),o+.02,1.2,0,.4);cuivre(36.7,2.6,.42,o+.15);cuivre(55,2.4,.34,o+.35);cuivre(77.8,2.0,.22,o+.75);nappe(o+.4,Fi['oeil'],(110,116.5,155.6,233),.20,5);pose(whoosh(2.0,60,900),o+.2,.8,0,.5);pose(boum(40,1.4),o+1.55,1.2,0,.5);[pose(resonne(f,2.2,.7),o+1.55,.11,p_,.8) for f,p_ in((311,-.3),(466,.3),(659,0))]
g_=D_['regard'];pose(boum(38,1.5),g_,1.1,0,.5);voix(g_+.18,1.25,58,1.05);nappe(g_,Fi['regard'],(73.4,77.8,110),.24,5)
k=D_['cinq'];[pose(pizz(f,.5),k+t,g,0,.3,mus) for t,f,g in((.15,440,.34),(.42,392,.30),(.60,349,.34),(.82,329.6,.34),(1.10,440,.36))];dort(k+.2,1.5,.35,.9)
# 6. il n'etait pas seul
n=D_['autres'];nappe(n,Fi['autres']+.2,(73.4,103.8,110,155.6),.20,4);pose(doux(filt(bru(3),200,800),.4,.6),n,.10,.2,.5)
for t,f,g,p_ in((1.0,36.7,.85,-.6),(1.4,41.2,.75,.6),(1.75,34.6,.85,0),(2.05,46.2,.8,-.3)):pose(boum(f*1.15,1.6),n+t,1.1*g,p_,.5);cuivre(f*2,2.95-t,.26*g,n+t);voix(n+t+.04,min(1.1,2.9-t),f*1.5,.34*g);pose(resonne(233*f/36.7,1.2,.4),n+t,.12,p_,.8)
mixe()
