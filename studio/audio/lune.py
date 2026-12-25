"""Bande-son du « Porteur de lune », synthetisee. python lune.py temps.json sortie.wav
Le crochet sonore : le pas lourd et la grosse voix grave de la lune, des la premiere image. Une seule melodie : seule a la boite a musique, puis reprise par toute la ville."""
from evenements import *
from evenements import ev as ev1
from math import pi
TH=[(0,1,294),(1,1,440),(2,2,587),(4,1,554),(5,1,494),(6,2,440),(8,1,494),(9,1,587),(10,2,440),(12,1,392),(13,1,370),(14,2,330),(16,1,294),(17,1,440),(18,2,587),(20,1,659),(21,1,740),(22,2,587),(24,1,494),(25,1,440),(26,1,370),(27,1,330),(28,4,294)]
RE,SOL,LA_,SI=(147,294,370,440),(98,247,294,392),(110,277,330,440),(123,247,294,370);AC=(RE,SI,SOL,RE,SI,SOL,SOL,LA_,RE,SI,LA_,SI,SOL,LA_,RE,RE)
def cor(f,d):q=T(d);b=np.clip(q/.18,0,1);return doux(np.tanh(1.3*sum(np.sin(2*np.pi*f*k*(1+.002*np.sin(2*np.pi*5*q)*b)*q)/k**(1.9-.5*b) for k in range(1,7))),.06,.18)*.7
def choeur(f,d):return doux(filt(sum(violon(f*m,d,5) for m in(.996,1.004)),200,1500)+.5*osc(f,d),.25,.45)*.6
def theme(t0,t1,b,qui,g,k=1.,deb=0):
    for a,d,f in TH:
        if a<deb:continue
        t=t0+(a-deb)*b
        if t>t1-.2:break
        n=min(d*b,t1-t);f*=k
        for w in qui:
            if w=='boite':pose(boite(f*2,1.9),t,g*.9,.15,.6,mus)
            elif w=='cor':pose(cor(f,n+.1),t,g*.9,-.2,.45,mus)
            elif w=='choeur':pose(choeur(f,n+.25),t,g,.25,.7,mus);pose(choeur(f/2,n+.25),t,g*.7,-.25,.7,mus)
            else:pose(doux(violon(f*2,n+.2,4.6),.08,.25),t,g*.7,.3,.5,mus);pose(doux(violon(f,n+.2,4.6),.08,.25),t,g*.7,-.3,.5,mus)
def fond(t0,t1,b,g,rythme=0,deb=0):
    for m in range(deb,64):
        t=t0+(m-deb)*2*b
        if t>t1-.3:break
        A=AC[m%16];n=min(2*b+.5,t1-t+.3)
        for i,f in enumerate(A):pose(doux(violon(f,n,4),.25,.45),t,g*(.7 if i else 1.2),(-1)**i*.45,.5,mus)
        if rythme:
            for i in range(8):t+i*b/4<t1-.1 and pose(violon(A[1+i%3],.16,5)*np.exp(-T(.16)/.06),t+i*b/4,g*1.3*rythme,(-1)**i*.5,.3,mus)
            for i,w in((0,1),(1.,.55)):t+i*b<t1-.1 and pose(boum(62,.6)+.25*filt(bru(.6),60,500)*np.exp(-T(.6)/.07),t+i*b,.62*w*rythme,0,.4,mus)
def ev(k,t,g,p):
    d=p['f1']/FPS-t
    if k=='pas_lourds':
        for i,c in enumerate(np.arange(.12,d if p['nom']!='tombe' else 1.,.748)):
            pose(boum(56,.55),t+c,.70*g,-.1,.3);pose(filt(bru(.10),200,1800)*np.exp(-T(.10)/.022),t+c,.40*g,-.1,.3);pose(fric(.34,70,120,18),t+c+.12,.085*g,.1,.3)
    elif k=='lune':n=d+.2;pose(doux(sum(np.sin(2*np.pi*f*T(n)+.7*np.sin(2*np.pi*.7*T(n)))/(i+1) for i,f in enumerate((73.4,110,146.8,293.7)))*.5,.12,.4),t,.34*g,0,.6)
    elif k=='mer':n=d+.2;q=T(n);pose(doux(filt(bru(n),90,1500)*(.55+.45*np.sin(2*np.pi*q/3.1)),.2,.3),t,.15*g,0,.2)
    elif k=='vague':n=d+.25;q=T(n);pose(doux((filt(bru(n),40,240)*1.6+filt(bru(n),240,3800)*.6)*(.25+.75*np.linspace(0,1,len(q))**1.5),.1,.2),t,.40*g,0,.3);pose(doux(np.sin(2*np.pi*np.cumsum(np.linspace(34,58,len(q)))/SR),.3,.2),t,.40*g)
    elif k=='retombe':n=2.4;pose(doux(filt(bru(n),120,5000)*np.exp(-T(n)/.8),.02,.4),t,.34*g,0,.6)
    elif k=='souffle_papi':
        for c in np.arange(.1,d-.5,.98):pose(doux(filt(bru(.55),400,1900),.2,.3),t+c,.055*g,0,.2)
    elif k=='bougies':
        for c in R.uniform(0,d,14):pose(filt(bru(.03),900,5000)*np.exp(-T(.03)/.005),t+c,.10*g,R.uniform(-.3,.3),.2)
    elif k=='horloge_lente':[pose(resonne((1150,900)[i%2],.12,.014),t+c,.26*g,.3,.5) for i,c in enumerate(np.arange(.1,d-.1,.75))]
    elif k=='glisse_pied':pose(fric(.22,300,900,10),t,.20*g,.1,.3);pose(whoosh(.3,300,900),t,.3*g)
    elif k=='impact':pose(boum(44,1.3),t,1.05*g,0,.5);pose(filt(bru(.5),60,2400)*np.exp(-T(.5)/.09),t,.55*g,0,.6)
    elif k=='roule':
        n=d;q=T(n);u=q/n;v=3+9*u;ph=np.cumsum(v)/SR;pose(doux(filt(bru(n),35,260)*(.4+.6*np.abs(np.sin(np.pi*ph)))*(.15+u**1.6)*2,.03,.03),t,.62*g,0,.3)
        c=0
        while c<n-.1:pose(boum(70,.35),t+c,(.25+.6*c/n)*g,(-1)**int(c*9)*.3,.3);c+=.34-.21*c/n
    elif k=='racle':pose(doux(fric(.9,48,82,14),.1,.2),t+.1,.20*g,0,.4)
    elif k=='paume':pose(filt(bru(.14),250,2600)*np.exp(-T(.14)/.02),t,.55*g,R.uniform(-.5,.5),.3);pose(boum(110,.35),t,.42*g,0,.3);pose(boite(R.choice([587,740,880,1175]),1.4),t+.01,.10*g,R.uniform(-.5,.5),.7)
    elif k=='marche':
        for c in np.arange(0,d-.1,.375):
            for _ in range(5):pose(boum(R.uniform(60,95),.25),t+max(0,c+R.normal(0,.018)),.14*g,R.uniform(-.7,.7),.4)
    elif k=='ting':[pose(boite(f,2.2),t+i*.10,.13*g,.2*i-.2,.8) for i,f in enumerate((1175,1480,1760,2349))]
    elif k=='cloche':pose(sum(a*np.sin(2*np.pi*f*T(3.))*np.exp(-T(3.)*z) for f,a,z in((147,.8,.9),(294,.6,1.2),(352,.35,1.8),(441,.3,2.2),(588,.22,3),(882,.1,4))),t,.34*g,.1,.8)
    elif k=='coup':pose(boum(52,.7),t,.8*g,0,.4)
    else:ev1(k,t,g,p)
for p in PL:
    for a,k,g in p['son']:ev(k,p['f0']/FPS+a,g,p)
theme(.1,FIN['papi']-.1,.374,('boite',),.26);fond(.1,DEB['gateau'],.374,.13)
theme(DEB['gateau']+.1,FIN['gateau']-.2,.46,('boite',),.15,1,8)
for i,f in enumerate((147,220)):pose(doux(violon(f,DEB['tombe']-DEB['regarde'],3.6),.8,.6),DEB['regarde'],.15,(-1)**i*.4,.6,mus)
theme(DEB['regarde']+.5,FIN['regarde'],.62,('boite',),.17,.5)
for i,f in enumerate((73.4,77.8,116.5)):n=FIN['vague']-DEB['tombe']-1.3;pose(doux(violon(f,n,4)*np.linspace(.25,1,int(n*SR))[:len(violon(f,n,4))],.1,.05),DEB['tombe']+1.3,.20,(-1)**i*.5,.4,mus)
# elle pousse seule : une seule voix ; une main, dix, toute la ville : l'orchestre entre par couches et gonfle jusqu'a minuit
b=.375;a0=DEB['pousse']+.1;m0=DEB['mains'];h0=DEB['montee'];z0=DEB['leve']+.55
theme(a0,m0,b,('boite',),.26);fond(m0,h0,b,.13,.35);theme(m0,h0,b,('boite','cordes'),.17,1,8);theme(m0+2.1,h0,b,('cor',),.18,1,14)
fond(h0,z0,b,.17,1.,4);theme(h0,z0-.12,b,('cor','cordes','choeur'),.20,1,16)
pose(doux(whoosh(1.1,300,4200),.5,.01),z0-1.1,.45,0,.4)
fond(z0,DEB['decouvre']-.1,b*1.25,.20,.8);theme(z0,DEB['decouvre']-.1,b*1.25,('cor','cordes','choeur','boite'),.23)
# la decouverte : presque rien, puis les mains, puis le theme entier et doux
e=.50;theme(DEB['decouvre']+.3,DEB['taches'],e,('boite',),.20,1,8);fond(DEB['decouvre'],FIN['fin']-.2,e,.14);theme(DEB['taches'],FIN['fin']-.4,e*.96,('boite','cordes'),.19,1,8)
sec[:N]+=filt(R.normal(size=(N,2)),80,380,1)*.025
mixe()
