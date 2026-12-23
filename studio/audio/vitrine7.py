"""Bande-son de « La vitrine n° 7 », entierement synthetisee (ni voix, ni echantillon). python vitrine7.py temps.json sortie.wav"""
import numpy as np,json,sys
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;P=json.load(open(sys.argv[1]));PL=P['plans'];FPS=P['fps'];D=P['images']/FPS;N=int(D*SR);R=np.random.default_rng(7);sec=np.zeros((N+SR*5,2));rev=np.zeros_like(sec);mus=np.zeros_like(sec);DEB={p['nom']:p['f0']/FPS for p in PL};FIN={p['nom']:p['f1']/FPS for p in PL}
def filt(x,lo=None,hi=None,o=2):s=butter(o,[lo,hi],'band',fs=SR,output='sos') if lo and hi else butter(o,lo or hi,'high' if lo else 'low',fs=SR,output='sos');return sosfilt(s,x,axis=0)
T=lambda d:np.arange(int(d*SR))/SR
bru=lambda d:R.normal(size=int(d*SR))
def pose(x,t,g=1.,pan=0.,r=.15,ou=None):
    i=int(max(0,t)*SR);a=(pan+1)*np.pi/4;s=np.stack([x*np.cos(a),x*np.sin(a)],1)*1.414;n=min(len(s),len(sec)-i)
    if n>0:(sec if ou is None else ou)[i:i+n]+=s[:n]*g;rev[i:i+n]+=s[:n]*g*r
osc=lambda f,d:np.sin(2*np.pi*np.cumsum(np.broadcast_to(f,int(d*SR)))/SR)
rampe=lambda d,*p:np.interp(np.linspace(0,1,int(d*SR)),np.linspace(0,1,len(p)),p)
def doux(x,a=.01,b=.05):n=len(x);t=np.arange(n)/SR;return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/b,0,1)
def pizz(f,d=.5,g=1):t=T(d);return g*sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(5+3.2*k)) for k,a in((1,1),(2,.55),(3,.30),(4,.18),(5,.1)))+.12*g*filt(bru(d),900,3500)*np.exp(-t/.006)
def boite(f,d=1.6):t=T(d);return np.sin(2*np.pi*f*t)*np.exp(-t/.5)+.4*np.sin(2*np.pi*f*3.01*t)*np.exp(-t/.14)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.05)
def basse(f,d=.4):t=T(d);return np.tanh(1.6*np.sin(2*np.pi*f*t)*np.exp(-t/.16)+.5*np.sin(4*np.pi*f*t)*np.exp(-t/.08))
def boum(f=48,d=1.6):t=T(d);return np.sin(2*np.pi*(f*t+3*(1-np.exp(-t/.04))))*np.exp(-t/.4)
def violon(f,d,v=5.6,g=1.):
    t=T(d);f=np.broadcast_to(f,len(t))*(1+.010*np.sin(2*np.pi*v*t)*np.clip(t/.3,0,1));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(k*p)/k**1.05*(1.5 if k in(2,3,5) else .8) for k in range(1,15));return doux(filt(x+.25*filt(bru(d),2000,7000),220,6500),.05,.10)*g*.3
def fric(d,f0,f1,n,g=1.):
    """craquement de corde tendue : suite de petits claquements resonants dont la cadence glisse"""
    x=np.zeros(int(d*SR));t=0
    while t<d-.05:
        u=t/d;f=f0+(f1-f0)*u;q=T(.045);k=f*R.uniform(.85,1.2);i=int(t*SR);x[i:i+len(q)]+=(np.sin(2*np.pi*k*q)+.5*np.sin(2*np.pi*k*2.3*q))*np.exp(-q/.007)*R.uniform(.4,1);t+=1/(n*(.6+.9*np.sin(np.pi*u))*R.uniform(.7,1.3))
    return doux(x,.02,.1)*g
def whoosh(d,a,b,g=1.):
    t=np.linspace(0,1,int(d*SR));n=bru(d);return (filt(n,a,a*3)*(1-t)+filt(n,b,b*2.2)*t)*np.sin(np.pi*t)**1.6*g
def ev(k,t,g,p):
    d=p['f1']/FPS-t
    if k=='impact':pose(boum(44,2.2),t,1.0*g,0,.4);pose(filt(bru(.9),120,2600)*np.exp(-T(.9)/.13),t,.35*g,0,.6)
    elif k=='coup':pose(boum(56,1.),t,.7*g,0,.3)
    elif k=='drone':
        q=T(3.2);pose(doux(sum(np.sin(2*np.pi*f*q+i) for i,f in enumerate((55,58.3,82.4,87.3)))*.25*(1+.3*np.sin(2*np.pi*.7*q)),.3,1.2),t,.34*g,0,.5)
    elif k=='cou':pose(fric(min(d+.2,1.5),190,330,34),t,.42*g,R.uniform(-.4,.4),.45);pose(whoosh(min(d,1.2),260,520),t,.10*g,0,.4)
    elif k=='rembobine':q=T(.45);pose(doux(osc(rampe(.45,300,2600,500),.45)*.3+filt(bru(.45),1500,6000)*.25,.01,.03),t-.12,.5*g,0,.1);pose(boite(1568,.8),t+.3,.16*g,.2,.4)
    elif k=='ting':pose(boite(2093,1.4)+.6*boite(3136,1.4),t,.20*g,.2,.5)
    elif k in('poc','pince2'):q=T(.14);pose(np.sin(2*np.pi*np.cumsum(rampe(.14,900,420))/SR)*np.exp(-q/.028),t,.55*g,0,.12);pose(pizz(196,.5),t+.02,.3*g,.1,.2)
    elif k=='whoosh':pose(whoosh(.55,400,1300),t-.06,.32*g,0,.2)
    elif k=='tam':pose(boum(92,.7),t,.6*g,-.1,.25);pose(filt(bru(.12),1200,5000)*np.exp(-T(.12)/.02),t,.25*g,.1,.2);pose(boum(92,.5),t+.14,.35*g,.1,.25)
    elif k=='grenouille':
        for i in(0,.26):q=T(.2);pose(np.sign(np.sin(2*np.pi*rampe(.2,95,130,90)*q))*np.abs(np.sin(2*np.pi*31*q))*np.sin(np.pi*q/.2)*.4,t+i,.4*g,-.2,.15)
    elif k in('glisse1','glisse2'):s_=1 if k=='glisse1' else 1.35;pose(doux(osc(rampe(.42,620*s_,330*s_),.42)+.3*osc(rampe(.42,1240*s_,660*s_),.42),.02,.08),t,.22*g,.3 if s_==1 else -.3,.2)
    elif k=='eau':
        n=.75;x=filt(bru(n),700,5200)*rampe(n,.1,1,.8,.25,0);pose(x,t+.05,.32*g,.2,.25)
        for i in range(16):q=T(.09);f=R.uniform(500,1500);pose(np.sin(2*np.pi*(f*q+f*2.2*q*q*3))*np.exp(-q/.025),t+.1+R.uniform(0,.75),.20*g,R.uniform(-.1,.5),.25)
    elif k=='violon':
        for f,a,b in((587,0,.5),(698,.45,.28),(659,.7,.3),(587,.95,.3),(554,1.22,.75)):pose(violon(f,b+.06),t+a,.42*g,.25,.6)
    elif k=='lala':                                              # le violon grince, le gardien couvre (cuivre bouche, pas de voix)
        for i,f in enumerate((392,392,440,392,349,392)):
            q=T(.22);fm=np.interp(q,[0,.05,.22],[700,1300,800]);x=sum(np.sin(2*np.pi*f*h*q)*np.exp(-((f*h-1050)/600)**2) for h in range(1,9));pose(doux(x,.02,.05),t+.05+i*.235,.30*g,-.1,.2)
        pose(violon(np.linspace(560,540,int(1.3*SR)),1.3),t,.10*g,.6,.5)
    elif k=='pieces':
        for i in range(16):f=R.uniform(3200,7200);q=T(.25);pose((np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.47*q))*np.exp(-q/.045),t+R.uniform(0,.8),.055*g,R.uniform(-.5,.5),.35)
    elif k=='grogne':n=.85;x=np.sign(osc(rampe(n,62,78,54),n))*(.6+.4*np.sin(2*np.pi*27*T(n)));pose(doux(filt(x,70,620),.1,.25),t,.62*g,-.3,.35)
    elif k=='grave':q=T(1.7);pose(doux(violon(98,1.7)+violon(103.8,1.7),.4,.4),t,.40*g,0,.5)
    elif k=='boite':[pose(boite(f),t+i*.2,.15*g,.2-.1*i,.6) for i,f in enumerate((1318,1046,880,987,784))]
    elif k=='papier':pose(filt(bru(.3),2200,8000)*rampe(.3,0,1,.2,.7,0),t,.12*g,.2,.1)
    elif k=='pince':[pose(pizz(f,.5),t+i*.13,.42*g,.1,.25) for i,f in enumerate((330,415,523))]
    elif k=='clac':pose(boum(70,1.),t,.8*g,0,.7);pose(filt(bru(.2),500,4200)*np.exp(-T(.2)/.02),t,.6*g,0,.8)
    elif k=='clic':[pose(filt(bru(.03),1500,7000)*np.exp(-T(.03)/.005),t+i,.6*g,-.3,.15) for i in(0,.47,.67,.8,.88)]
    elif k=='gresille':pose(np.sign(osc(118,.55))*(R.random(int(.55*SR))>.4)*rampe(.55,.2,1,.4,.9,0)*.12+filt(bru(.55),3000,9000)*rampe(.55,0,.12,0,.1,0),t,.6*g,-.3,.2)
    elif k=='meurt':pose(doux(osc(rampe(.55,440,70),.55)+.4*osc(rampe(.55,880,140),.55),.01,.1),t,.26*g,-.1,.3)
    elif k=='allumette':pose(filt(bru(.34),1800,8500)*rampe(.34,.1,.4,1,.5,.1),t,.42*g,.3,.15)
    elif k=='flamme':q=T(1.3);pose(filt(bru(1.3),90,700)*np.interp(q,[0,.08,.4,1.3],[0,1,.3,.15]),t,.55*g,.3,.2);[pose(boite(f,1.2),t+.1+i*.11,.10*g,.2,.6) for i,f in enumerate((784,988,1175))]
    elif k=='coche':pose(pizz(294*(1+.12*(t-p['f0']/FPS)),.35),t,.40*g,0,.2);pose(filt(bru(.05),1800,6000)*np.exp(-T(.05)/.008),t,.3*g)
    elif k=='sifflote':
        for f,a,b in((1318,0,.22),(1568,.24,.2),(1760,.46,.36),(1568,.86,.2),(1318,1.08,.4)):q=T(b);pose(doux(np.sin(2*np.pi*f*q+.8*np.sin(2*np.pi*6*q))+.12*filt(bru(b),f*.8,f*1.3),.03,.06),t+a,.14*g,0,.5)
    elif k=='coeur':
        for c in np.arange(0,max(.9,d),.52):
            for e,h in((0,1),(.17,.65)):q=T(.3);pose(np.sin(2*np.pi*(46*q+1.2*(1-np.exp(-q/.02))))*np.exp(-q/.06),t+c+e,.85*g*h)
    elif k=='monte':q=T(.95);pose(doux(sum(violon(np.linspace(a,a*1.5,len(q)),.95) for a in(220,233,247))*np.linspace(.1,1,len(q))**1.5,.1,.03),t,.42*g,0,.4)
    elif k=='cristal':
        for i in range(22):f=R.uniform(3500,8500);q=T(.4);pose(np.sin(2*np.pi*f*q)*np.exp(-q/.09),t+R.uniform(0,.9),.030*g,R.uniform(-.7,.7),.7)
    elif k=='souffle':q=T(1.1);pose(filt(bru(1.1),350,2300)*np.sin(np.pi*q/1.1)**2*(1+.5*np.sin(2*np.pi*23*q)),t,.42*g,.75,.15)
    elif k=='dents':
        pose(fric(.36,520,900,46),t-.05,.5*g,0,.2);q=T(.7);pose(doux(sum(violon(f,.7) for f in(622,659,932,988)),.005,.3),t+.10,.62*g,0,.4);pose(boum(40,.9),t+.10,.8*g)
    elif k=='cri':n=.85;f=rampe(n,560,980,900,620)*(1+.03*np.sin(2*np.pi*11*T(n)));x=sum(np.sin(2*np.pi*np.cumsum(f*h)/SR)*np.exp(-((h*800-1700)/1200)**2) for h in range(1,7));pose(doux(np.tanh(1.8*x),.01,.12),t,.42*g,0,.35);pose(whoosh(.5,500,1800),t+.15,.3*g)
    elif k=='course':
        for i,c in enumerate(np.arange(0,d-.03,.2)):q=T(.16);pose((np.sin(2*np.pi*(120-12*(i%2))*q)*np.exp(-q/.03)+.6*filt(bru(.16),400,2600)*np.exp(-q/.018)),t+c,.62*g,.15*(-1)**i,.3)
    elif k=='poursuite':
        b=.2
        for i in range(int(d/b*2)):
            c=i*b/2;f=(110,110,116.5,110,130.8,110,116.5,98)[i%8];pose(pizz(f*2,.22),t+c,.36*g,.25*(-1)**i,.15)
            if i%2==0:pose(basse(f/2 if i%4 else 55,.22),t+c,.55*g)
            if i%4==2:pose(filt(bru(.1),1500,6000)*np.exp(-T(.1)/.025),t+c,.35*g,0,.25)
        pose(doux(violon(np.linspace(440,622,int(d*SR)),d),.3,.05),t,.18*g,.4,.4)
    elif k=='zip':pose(whoosh(.3,500,2400),t,.42*g,(-1)**int(t*5)*.6,.2);pose(fric(.25,300,700,60),t,.35*g,0,.2)
    elif k=='tendu':q=T(1.1);pose(doux(np.sin(2*np.pi*np.cumsum(155+28*np.exp(-q*5)*np.sin(2*np.pi*19*q))/SR)*np.exp(-q/.35)+.5*np.sin(2*np.pi*np.cumsum(312+60*np.exp(-q*5)*np.sin(2*np.pi*19*q))/SR)*np.exp(-q/.2),.004,.1),t,.85*g,0,.3)
    elif k=='glou':q=T(.22);pose(np.sin(2*np.pi*np.cumsum(rampe(.22,170,420,240))/SR)*np.sin(np.pi*q/.22)**.7,t,.72*g,-.1,.15);pose(filt(bru(.12),300,1200)*np.exp(-T(.12)/.03),t+.12,.25*g)
    elif k=='slurp':pose(filt(bru(.45),900,4200)*(np.sin(2*np.pi*rampe(.45,24,60)*T(.45))>0)*rampe(.45,0,1,.9,0),t,.26*g,-.2,.1)
    elif k=='soupir':pose(filt(bru(.7),300,1500)*rampe(.7,0,1,.5,.2,0),t,.30*g,0,.2)
    elif k=='oiseaux':
        for i in range(13):
            f=R.uniform(2600,4300);c=R.uniform(0,4.6)
            for j in range(R.integers(2,5)):q=T(.08);pose(np.sin(2*np.pi*(f*q+R.uniform(-1,1)*6000*q*q))*np.sin(np.pi*q/.08),t+c+j*.1,.055*g,R.uniform(-.8,.8),.4)
    elif k=='drap':pose(filt(bru(1.),200,2600)*rampe(1.,0,.5,1,.35,.1,0),t,.36*g,-.5,.3);pose(boum(70,.5),t+.72,.4*g,-.4,.3)
for p in PL:
    for a,k,g in p['son']:ev(k,p['f0']/FPS+a,g,p)
# --- musique : pas de deux en pizzicato le jour, meme air a la boite a musique la nuit
AIR=[(0,659),(1,523),(1.5,587),(2,659),(3,784),(4,740),(5,622),(5.5,659),(6,740),(7,494),(8,659),(9,523),(9.5,587),(10,659),(11,880),(12,784),(12.5,740),(13,659),(14,494),(15,523)];BAS=(110,165,130.8,165,98,146.8,123.5,146.8)*2
def jour(t0,t1,g=1.,b=.40):
    n=0
    while t0+n*16*b<t1:
        for a,f in AIR:
            c=t0+(n*16+a)*b
            if c<t1-.05:pose(pizz(f*(1 if n%2==0 else .5),.5),c,.34*g,.2,.25,mus);n%2 and pose(boite(f*2,.6),c,.05*g,-.3,.4,mus)
        for a,f in enumerate(BAS):
            c=t0+(n*16+a)*b
            if c<t1-.05:
                pose(pizz(f,.5)*1.2,c,.42*g,-.15,.2,mus)
                if a%2:[pose(pizz(f*k,.22),c,.13*g,-.35,.2,mus) for k in(2.4,3)]
                pose(filt(bru(.05),4500,10000)*np.exp(-T(.05)/.010),c+b/2,.07*g,.35,.1,mus)
        n+=1
jour(DEB['entree']+.1,DEB['eteint']+.45);jour(DEB['matin']+.05,DEB['cinq']+.95,.9)
for a,f in AIR[:15]:
    c=DEB['torche']+.6+a*.62
    if c<DEB['oeil']-.1:pose(boite(f*1.0,1.5),c,.085,.1,.8,mus)
q=np.arange(N)/SR;nu=lambda a,b:np.clip((q-a)/.25,0,1)*np.clip((b-q)/.06,0,1)
v=filt(R.normal(size=(N,2)),80,480,1);e=nu(0,DEB['entree']-.15)+nu(DEB['eteint']+1.4,DEB['oeil']+.02)+nu(DEB['monte'],DEB['derriere'])+nu(DEB['derriere'],DEB['sourit']+.02)*.5+nu(DEB['coince']+.4,DEB['matin']);sec[:N]+=v*(e*.10*(.7+.3*np.sin(2*np.pi*.23*q)))[:,None]
b_=sum(np.sin(2*np.pi*f*q+f) for f in(41.2,43.6,61.7))*.10;e=nu(DEB['suit1'],DEB['sourit']+.02)+nu(DEB['ras'],DEB['oeil'])*.6;sec[:N]+=np.stack([b_,b_],1)*e[:,None]*.8
# --- salle, mixage, limiteur
t=T(1.9);ir=np.stack([filt(R.normal(size=len(t)),180,5200)*np.exp(-t/.34)*np.clip(t/.012,0,1) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));w=np.stack([fftconvolve(rev[:,k],ir[:,k])[:len(sec)] for k in(0,1)],1)
x=(sec+mus*.82+w*.75)[:N];x=filt(x,28);x*=.9/np.percentile(np.abs(x),99.7);x=np.tanh(x*1.12)/1.05;e=np.abs(x).max(1);x[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None];x*=.86/np.abs(x).max();wavfile.write(sys.argv[2],SR,(x*32767).astype('i2'));print('son',round(N/SR,3),'s')
