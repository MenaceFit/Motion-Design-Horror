"""Bande-son de « La dame du troisieme », entierement synthetisee (ni voix, ni echantillon). python troisieme.py temps.json sortie.wav
Fil conducteur : la plainte de la dame est jouee par une scie musicale ; le meme air revient, console, a la boite a musique."""
from bruitages import *
from bruitages import ev as ev0
AIRD=[(0,.7,659),(.75,.45,784),(1.2,.9,740),(2.2,.5,622),(2.75,1.1,659)]          # mi sol fa# re# mi
def resonne(f,d,t0):q=T(d);return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q/(t0/k**.6)) for k,a in((1,1),(2.76,.5),(5.4,.28),(8.9,.12)))
def scie(f0,f1,d,v=5.4):
    """scie musicale : sinus glisse, vibrato large qui s'installe, souffle d'archet"""
    n=int(d*SR);q=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-q/.09);f=f*(1+.016*np.sin(2*np.pi*v*q)*np.clip(q/.25,0,1))*(1-.05*np.clip((q-d+.25)/.25,0,1));p=2*np.pi*np.cumsum(f)/SR;return doux(np.sin(p)+.16*np.sin(2*p)+.05*np.sin(3*p)+.05*filt(bru(d)[:n],700,2600),.09,.22)
def plainte(t,fin,g,k=1.,lent=1.):
    a0=622*k
    while t<fin-.3:
        for a,d,f in AIRD:
            c=t+a*lent
            if c<fin-.25:pose(scie(a0,f*k,min(d*lent+.12,fin-c+.25)),c,.20*g,.15,.9);a0=f*k
        t+=4.3*lent
def tasse(t,g=1.,f=2350):pose(resonne(f,.6,.09)*.5+filt(bru(.6),2500,8000)*np.exp(-T(.6)/.006)*.5,t,.34*g,.1,.35);pose(boum(120,.2),t,.25*g)
def ev(k,t,g,p):
    d=p['f1']/FPS-t
    if k=='pleurs':plainte(t,p['f1']/FPS+.15,1.0*g)
    elif k=='pleurs_loin':plainte(t+.3,p['f1']/FPS+.1,.45*g,.5)
    elif k=='pleurs_doux':plainte(t,p['f1']/FPS+.2,.42*g,.5,1.25)
    elif k=='nuit':pose(doux(sum(np.sin(2*np.pi*f*T(d+.6)) for f in(55,82.4,110.6))*.2,.3,.6),t,.42*g,0,.3)
    elif k=='gouttes':
        for i in range(int(3+d*2)):q=T(.11);f=R.uniform(800,1700);pose(np.sin(2*np.pi*(f*q+f*3.5*q*q*2))*np.exp(-q/.022),t+R.uniform(.05,max(.3,d-.15)),.19*g,R.uniform(-.7,.7),.7)
    elif k=='goutte':q=T(.18);pose(np.sin(2*np.pi*(880*q+5200*q*q))*np.exp(-q/.035),t,.7*g,0,.95)
    elif k=='craque':pose(fric(.75,150,260,30),t,.46*g,-.1,.4)
    elif k=='interrupteur':pose(filt(bru(.05),900,6000)*np.exp(-T(.05)/.004)+0,t,.9*g,0,.3);pose(boum(60,1.6),t,.75*g,0,.4)
    elif k=='vent':n=d+.3;q=T(n);pose(doux(filt(bru(n),200,800)*(.6+.4*np.sin(2*np.pi*.4*q))+.25*filt(bru(n),1200,2600)*np.sin(2*np.pi*.23*q)**2,.4,.5),t,.22*g,.2,.4)
    elif k=='cloche':[pose(resonne(f,3.,1.1),t,.11*g*a,-.2,.8) for f,a in((330,1),(495,.5))]
    elif k=='porte':pose(fric(.35,210,330,30),t,.26*g,-.4,.3);pose(resonne(140,.3,.04),t+.02,.4*g,-.3,.3)
    elif k=='porte_grince':pose(fric(1.25,170,420,24),t,.40*g,-.3,.5)
    elif k=='pouf':q=T(.3);pose(doux(np.sin(2*np.pi*np.cumsum(rampe(.3,700,180))/SR)*np.exp(-q/.09)+.5*filt(bru(.3),500,3000)*np.exp(-q/.05),.004,.05),t,.6*g,0,.2);pose(pizz(98,.8),t+.05,.5*g)
    elif k=='plouf':q=T(.25);pose(np.sin(2*np.pi*np.cumsum(rampe(.25,260,760))/SR)*np.exp(-q/.06),t,.5*g,.2,.25);pose(filt(bru(.25),900,5000)*np.exp(-q/.05),t,.14*g,.2,.2)
    elif k=='mouche':n=.62;x=np.sign(osc(rampe(n,155,190,150,120),n))*(.7+.3*np.sin(2*np.pi*31*T(n)));pose(doux(filt(x,160,1300),.03,.12),t,.34*g,.1,.2)
    elif k=='tampon':pose(boum(66,.8),t,.9*g,0,.25);pose(filt(bru(.16),500,5000)*np.exp(-T(.16)/.022),t,.6*g,0,.3)
    elif k=='basse':
        for i,c in enumerate(np.arange(0,d-.05,.25)):
            pose(basse((55,55,65.4,49)[i//2%4],.24),t+c,.5*g);pose(filt(bru(.06),5000,12000)*np.exp(-T(.06)/.012),t+c+.125,.16*g,.3);
            if i%2:pose(filt(bru(.12),900,6000)*np.exp(-T(.12)/.03),t+c,.30*g,-.1)
    elif k=='bouilloire':n=min(d,1.8);pose(doux(filt(bru(n),1800,7000)*(.7+.3*np.sin(2*np.pi*11*T(n))),.4,.6),t,.09*g,.3,.2)
    elif k=='pas':
        for i,c in enumerate(np.arange(.05,min(d,2.75),.365)):pose(resonne(170-14*(i%2),.16,.025)+.5*filt(bru(.16),500,2600)*np.exp(-T(.16)/.012),t+c,.42*g,.2-.12*i,.35)
    elif k=='pouet':n=.42;x=np.sign(osc(rampe(n,300,360,240),n));pose(doux(filt(x,250,1500),.01,.06),t,.26*g,0,.15);pose(pizz(784,.3),t+.38,.3*g)
    elif k in('horloge','horloge_lente'):
        b=.5 if k=='horloge' else 1.
        for i,c in enumerate(np.arange(.05,d-.05,b)):pose(resonne((1250,980)[i%2],.12,.014),t+c,(.24 if b<1 else .34)*g,.3,.25 if b<1 else .8)
    elif k=='racle':pose(fric(1.05,95,150,48),t,.62*g,-.2,.25);pose(filt(bru(1.05),200,1500)*rampe(1.05,0,1,.7,.9,0),t,.14*g,-.2,.2)
    elif k=='tasse':tasse(t,g,2100+260*(int(t*10)%3))
    elif k=='toctoc':
        for c in(0,.17,.34):pose(resonne(150,.4,.05)+.5*filt(bru(.4),200,1800)*np.exp(-T(.4)/.010),t+c,.75*g,.1,.4)
    elif k=='fanfare':
        for i,(a,f) in enumerate(((0,523),(.14,659),(.28,784),(.46,1046))):q=T(.45 if i==3 else .16);pose(doux(filt(sum(np.sin(2*np.pi*f*h*q)/h for h in range(1,7)),300,5000),.01,.06),t+a,.17*g,.1*i,.3);pose(boite(f*2,1.),t+a,.10*g)
    elif k=='telephone':[pose(np.sin(2*np.pi*440*T(.55))*np.clip(T(.55)/.02,0,1)*np.clip((.55-T(.55))/.02,0,1),t+a,.055*g,.4,.05) for a in(.1,)];pose(filt(bru(.05),900,5000)*np.exp(-T(.05)/.006),t+1.0,.4*g,.4)
    elif k=='laine':pose(filt(bru(.7),180,1500)*rampe(.7,0,1,.5,.15,0),t-.35,.34*g,0,.15)
    elif k=='coeur_lent':
        for c in np.arange(0,d-.2,.95):
            for e,h in((0,1),(.2,.6)):q=T(.3);pose(np.sin(2*np.pi*(46*q+1.2*(1-np.exp(-q/.02))))*np.exp(-q/.07),t+c+e,.60*g*h)
    elif k=='boite':[pose(boite(f),t+i*.21,.20*g,.2-.1*i,.6) for i,f in enumerate((1318,1568,1480,1318))]
    elif k not in('silence','nappe'):ev0(k,t,g,p)
for p in PL:
    for a,k,g in p['son']:ev(k,p['f0']/FPS+a,g,p)
# --- la vie de l'immeuble : petite valse boiteuse en pizzicato, coupee net des qu'on pleure
def valse(t0,t1,g):
    B=.27;A=((165,494,587),(147,440,554),(131,392,494),(123,370,466));M=((0,659),(2,784),(3,740),(5,622),(6,659),(9,494),(10,523),(11,554));n=0
    while t0+n*12*B<t1:
        for m in range(4):
            for k in range(3):
                c=t0+(n*12+m*3+k)*B
                if c<t1-.05:pose(pizz(A[m][0] if k==0 else A[m][1],.5),c,(.46 if k==0 else .15)*g,-.2 if k==0 else .25,.2,mus);k and pose(pizz(A[m][2],.4),c,.13*g,.3,.2,mus)
        for a,f in M:
            c=t0+(n*12+a)*B
            if c<t1-.05:pose(pizz(f,.6),c,.27*g,.1,.25,mus);pose(boite(f*2,.7),c,.045*g,-.3,.4,mus)
        n+=1
valse(DEB['pons'],FIN['pons']-.95,1.);valse(DEB['tapis'],FIN['tapis'],.95);valse(DEB['mina']+.9,FIN['langue'],.80)
# --- tension a la porte
def tenue(t0,t1,fs,g,a=.5):
    n=t1-t0
    for i,f in enumerate(fs):pose(doux(violon(f,n,4.4)*np.linspace(.4,1,int(n*SR)),min(a,n/3),.15),t0,g,(-1)**i*.5,.5,mus)
tenue(DEB['dessous'],DEB['tasses'],(82.4,87.3,123.5),.17);tenue(DEB['pasmaint'],DEB['pardon']-.05,(82.4,87.3,123.5,174.6),.21)
for a in np.arange(DEB['chaise'],DEB['pardon']-.3,.72):
    if not DEB['tasses']-.1<a<DEB['pasmaint']:pose(boum(46,.8),a,.45,0,.2)
# --- apres le retournement : l'air de la dame, console, en accords, qui s'ouvre jusqu'a la derniere fenetre
t0,t1=DEB['previent'],FIN['fin'];CH=((82.4,247,330,392),(65.4,262,330,392),(98,247,294,392),(73.4,220,294,370));M=4.3;nb=int((t1-t0)/M)+1
for m in range(nb):
    c=t0+m*M;ou=m/nb;A=CH[m%4]
    if m>=nb-2:A=(82.4,247,330,415)              # fin en mi majeur : la lumiere revient
    for i,f in enumerate(A):n=min(M+.9,t1-c+.6);n>.8 and pose(doux(violon(f,n,4.2+.3*i),.9,.9),c,(.15+.15*ou)*(1.2 if i==0 else .8),(-1)**i*.45,.7,mus)
    for i in range(8):f=A[1+(0,1,2,1)[i%4]]*(2 if i>=4 else 1);x=c+i*M/8;x<t1-.6 and pose(boite(f,1.6),x,.075+.045*ou,.3*(-1)**i,.6,mus)
    if m%2==0 or ou>.55:
        for a,d,f in AIRD:
            f=831 if m>=nb-2 and f in(784,) else f;x=c+a;x<t1-.7 and pose(boite(f*(2 if ou>.5 else 1),2.),x,.17+.07*ou,.05,.7,mus)
# --- fond : silence de cage d'escalier
sec[:N]+=filt(R.normal(size=(N,2)),80,380,1)*.035
mixe()
