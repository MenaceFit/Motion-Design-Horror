"""Bande-son de « La mauvaise plonge », synthetisee. python okiku.py temps.json sortie.wav
Le crochet est un compte : chaque assiette sonne un ton plus haut, et la neuvieme laisse la gamme en suspens. « Dix » la resout."""
from evenements import *
from evenements import ev as ev1
G=[294,330,349,392,440,466,523,587,622,587*2]   # la 9e note est fausse expres ; la 10e la resout
def ting(f,d=1.5):q=T(d);return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*z) for k,a,z in((2,1,4),(5.4,.45,8),(9.2,.25,14),(13.1,.12,22)))*np.clip(q/.001,0,1)+.2*filt(bru(d),2500,9000)*np.exp(-q/.006)
def pizz(f):q=T(.5);return (np.sin(2*np.pi*f*q)+.5*np.sin(4*np.pi*f*q)+.2*np.sin(6*np.pi*f*q))*np.exp(-q/.10)*np.clip(q/.003,0,1)
def cri(d):
    q=T(d);f=np.interp(q,[0,.12,d],[420,1150,760])*(1+.03*np.sin(2*np.pi*31*q));p=2*np.pi*np.cumsum(f)/SR;return doux(np.tanh(2.2*(np.sin(p)+.6*np.sin(1.503*p)+.5*np.sin(2.02*p)+.5*filt(bru(d)[:len(q)],900,5000))),.02,.35)*.5
def nappe(t0,t1,L,g,v=4):
    for i,f in enumerate(L):pose(doux(violon(f,t1-t0,v),.35,.35),t0,g,(-1)**i*.5,.5,mus)
def frotte(t0,t1,g):
    for c in np.arange(t0,t1-.2,.35):pose(doux(filt(bru(.2),1800,6500),.06,.08),c,.07*g,-.1,.1)
def goutte(t,g):q=T(.09);pose(np.sin(2*np.pi*np.cumsum(rampe(.09,900,2100,1500))/SR)*np.exp(-q/.02),t,.10*g,.3,.6)
D=DEB;Fi=FIN
sec[:N]+=filt(R.normal(size=(N,2)),90,420,1)*.03
frotte(0,1.1,1);frotte(D['plonge'],D['plonge']+2.0,1)
for c in np.arange(.6,Fi['manque'],2.3):goutte(c,1)
# 1. le compte : sept, huit, NEUF
for t,k in((.10,6),(.65,7),(1.27,8)):pose(ting(G[k],2.),t,.40 if k<8 else .62,.2,.6)
pose(boum(46,1.4),1.27,.9,0,.5);nappe(0,1.25,(73.4,110),.16);nappe(1.27,Fi['neuf0'],(73.4,77.8,116.5),.26)
# 2. legende : le compte continue dessous
nappe(D['regle'],Fi['manque'],(73.4,110,146.8),.15);t=D['regle']+.2
for i in range(6):pose(pizz(G[i%7]/2),t+i*.4,.22,-.3,.4,mus)
pose(boum(50,1.2),D['regle']+1.3,.8,0,.5);pose(ting(G[8],1.6),D['regle']+1.3,.22,.3,.7)
pose(whoosh(1.5,120,900),D['nom'],.40,0,.5);pose(boum(40,1.6),D['nom']+.75,.95,0,.5);pose(doux(fric(1.2,60,120,20),.2,.4),D['nom'],.16,.2,.5)
for i in range(9):pose(ting(G[i],1.2),D['compte']+i*.24+.14,.30,-.2+.05*i,.5)
pose(doux(violon(155.6,2.2,6),.05,.3),D['manque']+.05,.30,0,.6,mus);[pose(resonne(f,.10,.02),D['manque']+.3+i*.24,.16,.3,.4) for i,f in enumerate((900,980,900,1050,900))]
# 3. la plongeuse s'en moque : contrebasse pincee, bulle
for i,f in enumerate((147,None,220,None,175,147)):f and pose(pizz(f),D['plonge']+i*.36,.55,0,.2,mus)
b=D['plonge'];q=T(1.7);pose(doux(filt(bru(1.7),500,1600)*np.linspace(.2,1,len(q)),.3,.02),b+.4,.05,0,.1);pose(filt(bru(.09),400,5000)*np.exp(-T(.09)/.014),b+2.15,.75,0,.25);pose(boum(150,.14),b+2.15,.35,0,.1)
# 4. NEUF !
c=D['neufx'];pose(whoosh(.4,200,3000),c,.5,0,.3);pose(cri(1.5),c+.33,.62,0,.5);pose(boum(38,1.5),c+.35,1.1,0,.5);nappe(c+.3,Fi['neufx'],(69.3,73.4,77.8,155.6,164.8),.34,5)
# silence, puis « Dix. »
x=D['dix'];[pose(resonne(1100,.08,.012),x+a,.12,.3,.4) for a in(.12,.42)];goutte(x+.5,1);pose(ting(G[9],2.2),x+.78,.40,0,.7);pose(pizz(147),x+.78,.4,0,.3,mus)
# elle bugue
g=D['bug'];pose(doux(cri(.5)*.5,.01,.3),g,.14,0,.3);[pose(resonne(1500+80*(i%2),.05,.008),g+.5+i*.07,.16,(-1)**i*.3,.2) for i in range(7)];pose(doux(fric(.35,130,210,14),.05,.08),g+1.0,.22,.1,.3);pose(pizz(208),g+1.15,.45,0,.3,mus);pose(pizz(196),g+1.45,.35,0,.3,mus)
# la dixieme
m=D['montre'];pose(whoosh(.3,400,2600),m+.1,.35,0,.2);pose(ting(G[9],1.8),m+.38,.38,.1,.6);[pose(pizz(f),m+.35+i*.33,.42,-.1,.25,mus) for i,f in enumerate((147,220,175,220,147,220,175))]
l=D['lavage'];nappe(l,Fi['lavage'],(147,220,294),.15);[pose(ting(f,1.8),l+1.65+i*.09,.20,-.3+.2*i,.8) for i,f in enumerate((587,740,880,1175))]
# D... dix : la gamme se resout, tendre
z=D['dixg'];nappe(z,Fi['dixg']+.2,(147,185,220,294),.20);[pose(boite(f*2,1.8),z+a,.26,.1,.6,mus) for a,f in((.1,294),(.5,370),(.9,440),(1.3,587),(1.8,554))]
# les piles
p_=D['pile'];[pose(pizz(f),p_+.2+i*.3,.42,0,.25,mus) for i,f in enumerate((147,220,175))]
for i in range(7):[pose(ting(G[(i+j)%8],.5),p_+1.0+i*.07+j*.02,.17,-.6+.2*i,.4) for j in range(3)];pose(boum(90,.3),p_+1.02+i*.07,.35,-.5+.17*i,.2)
pose(boum(52,.8),p_+1.5,.7,0,.4)
# fermeture : petite chanson ; elle est coupee net par la casse
fe=D['ferme'];K=D['crash']+.35
for i,(a,f) in enumerate(((0,294),(.5,370),(.75,392),(1,440),(1.5,494),(2,440),(2.5,370),(3,330),(3.25,294))):
    if fe+.1+a<K-.05:pose(boite(f*2,1.4)*1.,fe+.1+a,.28,.1,.5,mus)
for i in range(7):
    t=fe+.1+i*.5
    if t<K-.05:pose(pizz((147,220)[i%2]),t,.42,-.1,.2,mus);pose(pizz((294,370)[i%2]),t+.25,.18,.2,.3,mus) if t+.25<K else 0
frotte(fe,K,1.2)
pose(filt(bru(.5),1500,9000)*np.exp(-T(.5)/.05),K,.9,-.3,.4);[pose(ting(R.uniform(500,1500),.7),K+R.uniform(0,.45),.26,R.uniform(-.8,.4),.5) for _ in range(13)];pose(boum(120,.2),K,.5,-.3,.2)
goutte(K+.9,1.2);pose(doux(fric(.35,90,150,14),.05,.1),K+.92,.18,.2,.4)
# fin
f=D['fin'];nappe(f,f+2.05,(69.3,73.4,77.8),.34);pose(doux(filt(bru(1.),200,1200),.6,.1),f,.10,0,.4);pose(ting(G[8],1.4),f+.65,.62,0,.6);pose(boum(40,1.3),f+.65,1.0,0,.4);pose(doux(whoosh(.55,300,4000),.4,.01),f+1.5,.5,0,.2);i0=int((f+2.07)*SR)
sec[i0:]*=.0;mus[i0:]*=.0
mixe()
