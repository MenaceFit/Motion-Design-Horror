"""Bande-son de « La vitrine n° 5 », entierement synthetisee (ni voix humaine, ni echantillon). python vitrine5.py temps.json sortie.wav"""
from bruitages import *
from bruitages import ev as ev0
def eau_masse(d,f0=180,f1=2600):return filt(bru(d),f0,f1)*(.75+.25*filt(bru(d),None,9)*8)
def resonne(f,d,t0):q=T(d);return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q/(t0/k**.6)) for k,a in((1,1),(2.76,.5),(5.4,.28),(8.9,.12)))
def gorge(d,f0,f1,am=24):
    """monstre : dents de scie tres graves, formants mobiles, souffle"""
    n=int(d*SR);q=np.arange(n)/SR;f=np.linspace(f0,f1,n)*(1+.05*np.sin(2*np.pi*5.1*q)+.03*filt(bru(d),None,20)*10);p=np.cumsum(f)/SR;x=2*(p%1)-1+.7*(2*((p*.5)%1)-1)+.4*(2*((p*1.012)%1)-1);x=x*(.6+.4*np.sin(2*np.pi*am*q+3*np.sin(2*np.pi*1.7*q)));y=filt(x,60,300)+.8*filt(x,380,760)*(.5+.5*np.sin(2*np.pi*1.9*q))+.35*filt(x,1100,1900);return np.tanh(2.2*(y+.25*filt(bru(d),200,2400)))
def ev(k,t,g,p):
    d=p['f1']/FPS-t
    if k=='cascade':n=max(.9,min(d+.5,2.6));x=eau_masse(n);pose(doux(x*np.exp(-T(n)/1.3),.05,.4),t,.50*g,-.25,.25);pose(doux(eau_masse(n,900,7000)*np.exp(-T(n)/.9),.03,.4),t,.22*g,.35,.3)
    elif k=='grondement':n=max(1.,min(d+.2,2.2));pose(doux(gorge(n,38,31),.25,.4),t,.42*g,0,.45);pose(doux(np.sin(2*np.pi*np.cumsum(rampe(n,34,44,30))/SR),.2,.4),t,.55*g,0,.2)
    elif k=='grave':n=.85;pose(doux(gorge(n,58,43,31),.04,.25),t,.80*g,0,.5);pose(doux(gorge(n,87,64,17),.05,.25),t+.02,.35*g,.2,.6);pose(boum(38,1.1),t,.6*g)
    elif k=='rugit':
        n=1.35;pose(doux(gorge(n,95,52,37),.02,.35),t,1.0*g,0,.55);pose(doux(gorge(n,142,70,29),.02,.35),t,.55*g,-.4,.5);pose(doux(gorge(n,211,99,41),.02,.35),t+.01,.35*g,.4,.5);pose(whoosh(n,300,1400),t,.5*g,0,.3)
    elif k=='baleine':
        n=1.5;f=rampe(n,92,150,118,70)*(1+.02*np.sin(2*np.pi*4*T(n)));q=np.cumsum(f)/SR;pose(doux(sum(np.sin(2*np.pi*q*h)/h**1.3 for h in(1,2,3,4,6)),.35,.6),t,.40*g,0,.95);pose(boum(33,1.8),t,.8*g,0,.4)
    elif k=='bois':[pose(resonne(f,.35,.05)*.5+filt(bru(.35),300,3000)*np.exp(-T(.35)/.02),t+a,.6*g,(-1)**i*.4,.3) for i,(f,a) in enumerate(((180,0),(240,.05),(150,.11),(310,.19),(200,.3)))]
    elif k=='vent':n=max(1.2,min(d+.3,2.6));q=T(n);pose(doux(filt(bru(n),220,900)*(.6+.4*np.sin(2*np.pi*.7*q))+.35*filt(bru(n),1200,2600)*np.sin(np.pi*q/n)**2,.3,.5),t,.26*g,.3,.4)
    elif k=='cloche':[pose(resonne(f,2.6,.9),t,.16*g*a,-.3,.8) for f,a in((392,1),(466,.5))]
    elif k=='gouttes':
        for i in range(9):q=T(.11);f=R.uniform(700,1700);pose(np.sin(2*np.pi*(f*q+f*3.5*q*q*2))*np.exp(-q/.022),t+R.uniform(0,max(.4,d-.2)),.24*g,R.uniform(-.7,.7),.75)
    elif k=='goutte1':q=T(.18);pose(np.sin(2*np.pi*(880*q+5200*q*q))*np.exp(-q/.035),t,.85*g,0,.95);pose(filt(bru(.1),1500,7000)*np.exp(-T(.1)/.012),t+.01,.25*g)
    elif k=='zinc':[pose(resonne(f,.9,.16),t+a,.26*g*b,.2,.35) for f,a,b in((523,0,1),(587,.09,.6),(540,.17,.35))]
    elif k=='tampon':pose(boum(64,.8),t,1.0*g,0,.25);pose(filt(bru(.16),500,5000)*np.exp(-T(.16)/.022),t,.75*g,0,.35)
    elif k=='frotte':
        for i,c in enumerate(np.arange(0,max(.4,min(d,1.0))-.05,.33)):q=T(.26);pose(filt(bru(.26),700,3400)*np.sin(np.pi*q/.26)**2*(1+.5*np.sin(2*np.pi*46*q)),t+c,.30*g,.35*(-1)**i,.15);pose(filt(np.sin(2*np.pi*rampe(.12,900,1250)*T(.12)),300)*np.sin(np.pi*T(.12)/.12),t+c+.1,.045*g,.35*(-1)**i,.2)
    elif k=='vagues':n=max(1.6,min(d+.5,2.8));q=T(n);pose(doux(filt(bru(n),250,1800)*np.sin(np.pi*q/n)**2+.4*filt(bru(n),2200,7000)*np.sin(np.pi*np.clip(q/n-.25,0,1))**3,.2,.4),t,.34*g,-.3,.3)
    elif k=='rame':q=T(.5);pose(filt(bru(.5),350,2600)*np.sin(np.pi*q/.5)**1.5,t+.12,.34*g,-.4,.2);pose(fric(.3,240,170,26),t,.38*g,.2,.25);pose(resonne(150,.2,.03),t+.05,.35*g)
    elif k=='tic':
        c=0;i=0
        while c<d-.1:pose(resonne(1900 if i%2 else 1500,.08,.012),t+c,.34*g,.15*(-1)**i,.2);c+=.25-.05*c/d*2.4;i+=1
    elif k=='aube':[pose(doux(violon(f,min(d+1.4,3.4),4.6),1.0,1.2),t+a,.26*g,b,.8) for f,a,b in((196,0,-.3),(246.9,.1,.1),(293.7,.25,.35),(392,.5,-.1),(493.9,.9,.2))];[pose(boite(f,2),t+.9+i*.16,.10*g,.2,.7) for i,f in enumerate((784,988,1175,1568))]
    elif k=='mouettes':
        for c,f in((.35,1500),(.6,1420),(.85,1350),(1.6,1650),(1.8,1540)):q=T(.2);x=sum(np.sin(2*np.pi*h*np.cumsum(rampe(.2,f*.8,f*1.15,f*.7))/SR)/h for h in(1,2,3));pose(doux(x,.02,.06),t+c,.075*g,.5,.7)
    elif k=='vapeur':n=min(d,1.9);pose(doux(filt(bru(n),2500,9000)*(.7+.3*np.sin(2*np.pi*13*T(n))),.1,.6),t,.20*g,.1,.2)
    elif k=='degonfle':n=1.55;q=T(n);f=rampe(n,130,190,320,620,980);x=np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*17*q)))/SR))*(.6+.4*np.sin(2*np.pi*22*q));pose(doux(filt(x,300,2600),.03,.12),t,.26*g,0,.25)
    elif k=='couine':
        for a,f0,f1,n in((0,520,760,.16),(.2,640,560,.13),(.36,600,920,.26)):q=T(n);x=sum(np.sin(2*np.pi*h*np.cumsum(rampe(n,f0,f1)*(1+.02*np.sin(2*np.pi*14*q)))/SR)/h**1.4 for h in(1,2,3,4));pose(doux(x,.02,.05),t+a,.26*g,0,.3)
    elif k in('toc','toc3'):
        for c in((0,) if k=='toc' else (0,.17,.34)):pose(resonne(118,.4,.07)+.6*filt(bru(.4),200,1800)*np.exp(-T(.4)/.012),t+c,.95*g,.25,.6);pose(boum(52,.7),t+c,.6*g)
    elif k!='musique':ev0(k,t,g,p)
for p in PL:
    for a,k,g in p['son']:ev(k,p['f0']/FPS+a,g,p)
# --- musique : le pizzicato du gardien, coupe net quand le geant arrive ; boite a musique pendant la nuit
jour(DEB['cinqvide']+.05,FIN['regard']-1.35,.85,.40);jour(DEB['range']+.05,FIN['monseau']-.7,.95,.40)
for i,(a,f) in enumerate(AIR+[(x+16,y) for x,y in AIR]):
    c=DEB['nuit']+.05+a*.20*(1-.012*i)
    if c<FIN['nuit']-.15:pose(boite(f,1.1),c,.12,.1,.6,mus);pose(pizz(f/4,.3),c,.12,-.2,.2,mus)
# tension : cordes tenues sous le face-a-face
def nappe(t0,t1,fs,g):
    n=t1-t0;q=T(n)
    for i,f in enumerate(fs):pose(doux(violon(f,n,4.2)*np.linspace(.35,1,int(n*SR)),.5,.12),t0,g,(-1)**i*.5,.5,mus)
nappe(0,DEB['retour']-.05,(65.4,69.3,98,103.8),.24);nappe(DEB['dessous']+1.2,FIN['exige'],(61.7,65.4,92.5,98,185),.22);nappe(DEB['mieux'],FIN['ploc']-.9,(73.4,110,116.5),.13)
for a in np.arange(0,DEB['retour']-.4,.95):pose(boum(41,1.),a,.5,0,.3)
for n,b in(('geant',.95),('exige',.85)):
    for a in np.arange(DEB[n],FIN[n]-.1,b):pose(boum(43,1.),a,.55,0,.3)
# fond : mer dehors, silence de salle dedans
q=np.arange(N)/SR;mer=np.zeros(N);sal=np.zeros(N)
for p in PL:
    e=np.clip((q-p['f0']/FPS)/.06,0,1)*np.clip((p['f1']/FPS+.10-q)/.10,0,1)*(.45 if any(s[1]=='silence' for s in p['son']) else 1);(mer if p['lieu']=='P' else sal)[:]=np.maximum(mer if p['lieu']=='P' else sal,e)
v=filt(R.normal(size=(N,2)),160,1300,1)*(.55+.45*np.sin(2*np.pi*.31*q+.6*np.sin(2*np.pi*.11*q)))[:,None]+.35*filt(R.normal(size=(N,2)),1800,6000,1)*(np.clip(np.sin(2*np.pi*.31*q-.9),0,1)**2)[:,None]
sec[:N]+=v*(mer*.115)[:,None]+filt(R.normal(size=(N,2)),80,420,1)*(sal*.05)[:,None]
mixe()
