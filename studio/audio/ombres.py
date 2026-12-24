"""Bande-son de « L'ombre de maman », entierement synthetisee. python ombres.py temps.json sortie.wav
Une seule berceuse originale : deux octaves plus bas et deux fois plus lente, c'est le monstre ; a sa vraie hauteur, c'est maman."""
from evenements import *
from evenements import ev as ev1
BER=[(0,1,440),(1,1,370),(2,1,294),(3,1,330),(4,1,370),(5,1,440),(6,1,494),(7,1,440),(8,1,370),(9,3,330),(12,1,440),(13,1,370),(14,1,294),(15,1,330),(16,1,370),(17,1,392),(18,1,370),(19,1,330),(20,1,277),(21,3,294)]
def piano(f,d=2.4,g=1.):
    q=T(d);return g*(sum(a*np.sin(2*np.pi*f*k*(1+.0004*k*k)*q)*np.exp(-q*(1.3+.75*k)) for k,a in((1,1),(2,.42),(3,.20),(4,.10),(5,.05)))*np.clip(q/.004,0,1)+.05*filt(bru(d),300,1800)*np.exp(-q/.012))
def fredon(f,d,f0=None):
    """bouche fermee : son doux, vibrato lent, glisse depuis la note d'avant"""
    q=T(d);f0=f0 or f;h_=(f+(f0-f)*np.exp(-q/.05))*(1+.006*np.sin(2*np.pi*4.8*q)*np.clip(q/.35,0,1));p=2*np.pi*np.cumsum(h_)/SR;return doux(np.sin(p)+.34*np.sin(2*p)+.10*np.sin(3*p)+.05*filt(bru(d)[:len(q)],200,900),.09,.16)
def berceuse(t0,t1,b,g,k=1.,qui='boite',deb=0):
    av=None
    for a,d,f in BER:
        if a<deb:continue
        t=t0+(a-deb)*b
        if t>t1-.25:break
        n=min(d*b,t1-t);f*=k
        if qui=='boite':pose(boite(f*2,1.8),t,g,.1,.6,mus)
        elif qui=='piano':pose(piano(f,2.6),t,g,-.1,.45,mus)
        elif qui=='fredon':pose(fredon(f,n+.12,av),t,g,.05,.45,mus)
        else:pose(doux(np.tanh(1.6*violon(f,n+.3,3.2))+.5*osc(f,n+.3),.12,.3),t,g,0,.6,mus)
        av=f
def accords(t0,t1,b,g,L):
    m=0
    while t0+m*3*b<t1-.4:
        A=L[m%len(L)];t=t0+m*3*b;pose(piano(A[0]/2,3.2),t,g*1.2,-.3,.4,mus)
        for i in range(1,3):t+i*b<t1-.2 and [pose(piano(f,2.),t+i*b,g*.42,.25,.45,mus) for f in A[1:]]
        for i,f in enumerate(A):n=min(3*b+.8,t1-t+.4);n>.9 and pose(doux(violon(f,n,4.4),.7,.7),t,g*.38,(-1)**i*.45,.6,mus)
        m+=1
RE,LA_,SI,SOL,MI=(147,220,294,370),(139,220,277,330),(123,247,294,370),(98,247,294,392),(165,247,330,392)
def ev(k,t,g,p):
    d=p['f1']/FPS-t
    if k=='chaise':pose(fric(1.3,150,230,16),t,.10*g,-.3,.3)
    elif k=='souffle':pose(doux(filt(bru(1.5),900,5000)*np.exp(-T(1.5)/.5),.25,.4),t,.10*g,-.2,.7);[pose(boite(f,1.5),t+i*.09,.07*g,-.3+.12*i,.8) for i,f in enumerate((1175,1480,1760,2217,2349))]
    elif k=='glisse':pose(whoosh(min(d,2.2),180,420),t,.28*g,.1,.5)
    elif k=='queue':
        for c in np.arange(0,d-.1,.196):pose(boum(110,.12),t+c,.20*g,.3,.1)
    elif k=='ouaf':q=T(.17);pose(doux(np.sign(np.sin(2*np.pi*np.cumsum(rampe(.17,330,520,240))/SR))*.3+.4*np.sin(2*np.pi*np.cumsum(rampe(.17,330,520,240))/SR),.01,.05),t,.34*g,.3,.25)
    elif k=='grillons':
        for c in np.arange(0,d-.2,.52):q=T(.24);pose(np.sin(2*np.pi*4200*q)*(np.sin(2*np.pi*27*q)>0)*np.clip(q/.03,0,1)*np.clip((.24-q)/.05,0,1),t+c,.030*g,.5,.3)
    elif k=='pluie':
        n=d+.25;pose(doux(filt(bru(n),700,7000),.25,.25),t,.075*g,0,.2)
        for c in R.uniform(0,d,34):q=T(.05);pose(np.sin(2*np.pi*R.uniform(1500,3400)*q)*np.exp(-q/.008),t+c,.05*g,R.uniform(-.7,.7),.3)
    elif k=='oiseaux':
        for c in R.uniform(0,d-.4,7):
            for i in range(3):q=T(.09);pose(np.sin(2*np.pi*np.cumsum(rampe(.09,3000,4300,3500))/SR)*np.sin(np.pi*q/.09),t+c+i*.12,.045*g,.6,.4)
    elif k=='sourd':n=min(1.4,d+.4);pose(doux(sum(np.sin(2*np.pi*f*T(n)) for f in(55,58.3))*.4,.5,.4),t,.40*g,0,.5);pose(boum(42,1.4),t,.6*g,0,.4)
    elif k=='souffle_nuit':
        for c in np.arange(0,d-.8,2.0):pose(doux(filt(bru(1.),500,2200),.5,.4),t+c,.028*g,.1,.2)
    elif k=='tictac':[pose(resonne((1250,980)[i%2],.12,.014),t+c,.26*g,.3,.5) for i,c in enumerate(np.arange(0,d-.05,.5))]
    else:ev1(k,t,g,p)
for p in PL:
    for a,k,g in p['son']:ev(k,p['f0']/FPS+a,g,p)
# --- la ville : la berceuse au piano, tendre et un peu boiteuse
b=.42;berceuse(.1,FIN['chien']-.1,b,.30,1,'piano');berceuse(.1+24*b,FIN['chien']-.1,b,.28,1,'piano');accords(.1,FIN['chien']-.1,b,.20,(RE,LA_,SOL,LA_))
berceuse(DEB['attend']+.2,FIN['jamais']-.3,.60,.24,1,'piano');accords(DEB['attend']+.2,FIN['jamais']-.2,.60,.15,(SI,SOL,MI,LA_))
for i,f in enumerate((123.5,185)):pose(doux(violon(f,3.4,4),.6,.6),DEB['photo']+.1,.18,(-1)**i*.4,.6,mus)
# --- le monstre : la meme berceuse, deux octaves plus bas, deux fois plus lente
berceuse(DEB['monstre']+.2,DEB['allume']+.98,.84,.46,.25,'grave')
for i,f in enumerate((73.4,77.8,110)):pose(doux(violon(f,DEB['allume']+1-DEB['monstre'],3.6)*np.linspace(.25,1,int((DEB['allume']+1-DEB['monstre'])*SR)),1.2,.06),DEB['monstre'],.16,(-1)**i*.5,.5,mus)
for i in range(0,8,2):berceuse(DEB['cent']+i*.3,DEB['cent']+i*.3+.31,.15,.26,.25,'grave',i)
# --- cuisine : rien que deux notes, puis le silence avant « quelle couverture »
berceuse(DEB['matin']+.2,FIN['matin']-.2,.42,.17,1,'boite')
# --- quelqu'un me bordait : fredonnee, une octave plus bas ; puis le soir ou il n'allume pas : une note tenue
berceuse(DEB['borde']+.25,FIN['borde'],.52,.26,.5,'fredon')
for i,f in enumerate((146.8,220)):n=FIN['hesite']-DEB['hesite']+.5;pose(doux(violon(f,n,4),.7,.7),DEB['hesite'],.12,(-1)**i*.4,.6,mus)
# --- c'est elle : meme air, vraie hauteur, les accords s'ouvrent
t0,t1=DEB['chignon']+1.0,FIN['bras'];b=(t1-t0-2.2)/24
berceuse(t0,t1,b,.30,1,'fredon');berceuse(t0,t1,b,.13,1,'boite');berceuse(DEB['chasse'],t1,b,.16,1,'piano',max(0,int((DEB['chasse']-t0)/b))) if 0 else None
accords(t0,t1-.3,b,.24,(RE,LA_,SOL,LA_,RE,SOL,LA_,RE))
sec[:N]+=filt(R.normal(size=(N,2)),80,380,1)*.03
mixe()
