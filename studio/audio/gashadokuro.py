"""Bande-son de « Gashadokuro », entierement synthetisee (aucun echantillon, aucune voix). python gashadokuro.py sortie.wav"""
import numpy as np,json,sys,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;P=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../../motion/scenes/gasha-temps.json'));CL=P['claques'];MO=P['morsure'];D=P['duree'];N=int(D*SR);R=np.random.default_rng(4);sec=np.zeros((N+SR*4,2));loin=np.zeros((N+SR*4,2))
def filt(x,lo=None,hi=None,o=2):
    if lo and hi:s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo:s=butter(o,lo,'high',fs=SR,output='sos')
    else:s=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x,axis=0)
def T(d):return np.arange(int(d*SR))/SR
def pose(x,t,g=1.,pan=0.,rev=0.):
    i=int(t*SR);a=(pan+1)*np.pi/4;s=np.stack([x*np.cos(a),x*np.sin(a)],1)*1.414 if x.ndim==1 else x;n=min(len(s),len(sec)-i);sec[i:i+n]+=s[:n]*g;loin[i:i+n]+=s[:n]*g*rev
def claque(haut,gros=1.,g=0):
    """deux machoires d'os : attaque seche, resonances breves, coup sourd, gresillement des dents"""
    t=T(.34);r=np.random.default_rng(g);x=np.zeros_like(t);b=1.22 if haut else 1.
    for f,a,d in((620,.9,.020),(1130,1.,.016),(1870,.8,.012),(2740,.6,.009),(4100,.45,.006),(310,.7,.032)):x+=a*np.sin(2*np.pi*f*b*(1+.02*r.normal())/gros**.5*t+r.random()*6)*np.exp(-t/(d*gros))
    x+=1.3*filt(r.normal(size=len(t)),900,6500)*np.exp(-t/.005);x+=.9*np.sin(2*np.pi*(95/gros*t+2.2*(1-np.exp(-t/.02))))*np.exp(-t/(.055*gros))
    for k in range(7):                                                          # les autres dents suivent
        s=.012+.10*r.random()**1.4;i=int(s*SR);q=t[:len(t)-i];x[i:]+=.28*r.random()*np.sin(2*np.pi*(1500+2600*r.random())*q)*np.exp(-q/.007)
    return np.tanh(x*.9)
def taiko(f=62,d=1.6,dur=1.):t=T(d);return (np.sin(2*np.pi*(f*t+f*.9*.05*(1-np.exp(-t/.05))))*np.exp(-t/.42)+.5*np.sin(2*np.pi*f*1.59*t)*np.exp(-t/.16)+.5*filt(R.normal(size=len(t)),200,1800)*np.exp(-t/.018))*dur
def pince(f,d=2.6,br=.5):
    """corde pincee grave (Karplus-Strong), facon biwa : attaque de bois et frise"""
    n=int(SR/f);b=filt(R.uniform(-1,1,n*2),None,3800)[n:];o=np.zeros(int(d*SR));o[:n]=b
    for i in range(n,len(o),n):
        k=min(n,len(o)-i);p=o[i-n:i];q=.5*(p+np.roll(p,1));q[0]=.5*(p[0]+(o[i-n-1] if i>n else 0));o[i:i+k]=(.996*q)[:k]
    t=T(d);return np.tanh(o*(1+br*np.exp(-t*3)))*1.0+.35*filt(R.normal(size=len(t)),500,2500)*np.exp(-t/.012)
def souffle(f0,f1,d,v=5.2):
    """flute de bambou : sinus instable + air"""
    t=T(d);f=np.interp(t/d,[0,.12,.6,1],[f0*.94,f0,f0,f1])*(1+.012*np.sin(2*np.pi*v*t)*np.clip(t/d*2-.4,0,1));p=2*np.pi*np.cumsum(f)/SR;e=np.clip(t/.16,0,1)*np.clip((d-t)/.5,0,1)*(.8+.2*np.sin(2*np.pi*3.1*t));a=filt(R.normal(size=len(t)),f0*.9,f0*2.6)
    return e*(np.sin(p)+.28*np.sin(2*p)+.10*np.sin(3*p)+.55*a)
def env(x,pts):t=np.arange(len(x))/SR;e=np.interp(t,*zip(*pts));return x*(e[:,None] if x.ndim>1 else e)
# --- nuit : vent et grillons, coupes net au silence
v=filt(R.normal(size=(N,2)),90,520,1);t=np.arange(N)/SR;v*=(.55+.45*np.sin(2*np.pi*.13*t)*np.sin(2*np.pi*.047*t+1))[:,None]
nuit=[(0,1),(6.3,1),(6.5,.35),(14.3,.35),(14.5,1),(21.55,1),(21.62,0),(D,0)];sec[:N]+=env(v,nuit)*.10
for k,(f,p,ph) in enumerate(((4150,-.6,0),(4480,.7,.37))):
    s=np.sin(2*np.pi*f*t)*(np.clip(np.sin(2*np.pi*17*t+k),0,1)**2)*(np.clip(np.sin(2*np.pi*.62*t+ph*6),0,1)**.7);a=(p+1)*np.pi/4;sec[:N]+=env(np.stack([s*np.cos(a),s*np.sin(a)],1),nuit)*.020
# --- claquements : proches ou lointains selon le plan
for i,c in enumerate(CL):
    h=i%2;x=claque(h,1.5 if c<3.2 else 1.25,i)
    if c<3.2:g,rv,pan=.62,.50,(-.25,.25)[h]
    elif c<6.4:g,rv,pan=.95,.32,(-.3,.3)[h]
    elif c<18.2:g,rv,pan=.60,.55,np.interp(c,[14.4,18.2],[-.6,.5])
    else:g,rv,pan=.56,.70,-.45;x=filt(x,None,3800)
    pose(x,c-.004,g,pan,rv);pose(filt(x,None,1500),c+.37,g*.20,-pan,rv*.5)       # echo sur la montagne
# --- musique : tambour, corde, flute (gamme miyako-bushi sur re)
for c,g in((0.0,.8),(3.2,1.),(6.4,1.1),(11.2,1.),(14.4,1.1),(18.2,.8)):pose(taiko(56),c,g*.75,0,.35)
for c,n in((6.75,73.4),(7.35,110),(7.95,116.5),(8.45,146.8),(9.05,110),(9.5,77.8),(9.95,73.4),(10.4,146.8),(10.8,155.6)):pose(pince(n),c,.34,.25 if n>100 else -.2,.35)
for c,d,a,b in((3.5,2.4,587.3,554),(7.2,1.9,440,466),(9.3,1.8,622,587),(15.2,2.6,587,622),(18.6,2.5,440,415)):pose(souffle(a,b,d),c,.075,.2,.9)
for k in range(12):c=11.35+k*.2-.004*k*k;pose(taiko(74+k*2.4,.6),c,.20+.045*k,.3*(-1)**k,.25)
r=np.random.default_rng(9)
for k in range(95):                                                             # os qui volent et s'emboitent
    u=k/95;c=11.4+2.35*u;q=T(.09);f=900+2600*r.random();pose(np.sin(2*np.pi*f*q)*np.exp(-q/.010)+.4*np.sin(2*np.pi*f*1.63*q)*np.exp(-q/.006),c+.05*r.random(),.05+.10*r.random(),r.uniform(-.9,.9),.35)
q=T(.75);pose(filt(r.normal(size=len(q)),400,3800)*(q/.75)**3,13.65,.42,0,.4);pose(pince(311),13.88,.3,0,.6)
for c in np.arange(14.95,18.2,1/.84):pose(taiko(34,1.4),c,1.05,np.interp(c,[14.4,18.2],[-.5,.4]),.45);pose(filt(R.normal(size=int(.4*SR)),60,900)*np.exp(-T(.4)/.09),c+.01,.35,0,.4)
# --- le silence tombe a 21,6 s ; il ne reste qu'un coeur
for c in(22.35,23.35,24.3,25.15,25.9):
    for d,g in((0,.40),(.24,.27)):q=T(.4);pose(np.sin(2*np.pi*(44*q+1.1*(1-np.exp(-q/.02))))*np.exp(-q/.075),c+d,g)
q=T(1.5);pose(np.sin(2*np.pi*np.cumsum(np.interp(q,[0,1.5],[58,31]))/SR)*np.exp(-q/.5)*np.clip(q/.02,0,1),24.65,.85);pose(filt(R.normal(size=len(q)),1200,5200)*np.exp(-q/.10),24.65,.10,0,.5)
# --- la gueule descend : montee, puis une seule morsure
d=MO-.07-26.2;q=T(d);u=q/d;y=np.zeros_like(q)
for f in(146.8,155.6,220,233.1,311,329.6):y+=np.sin(2*np.pi*np.cumsum(f*(1+.55*u**2.4+.006*np.sin(2*np.pi*(4+f/90)*q)))/SR+f)
y=y/6*u**2.2*.75;a=filt(R.normal(size=len(q)),300,2600)*u**3*.55;b=np.sin(2*np.pi*np.cumsum(36+16*u)/SR)*u**1.2*.55;e=np.clip((d-q)/.012,0,1);pose((np.tanh(y*1.6)+a+b)*e,26.2,.62,0,.12)
x=claque(0,2.6,77);pose(x,MO-.004,2.2,0,.30);pose(claque(1,1.7,78),MO+.012,1.3,.1,.2);pose(taiko(38,1.8),MO,1.6,0,.15)
# --- reverberation de vallee, limiteur
q=T(2.6);ir=np.stack([filt(R.normal(size=len(q)),180,3600,1) for _ in(0,1)],1)*(np.exp(-q/.55)*np.clip(q/.03,0,1))[:,None];ir/=np.sqrt((ir**2).sum(0));w=np.stack([fftconvolve(loin[:,k],ir[:,k])[:len(sec)] for k in(0,1)],1)
g=np.interp(np.arange(len(w))/SR,[0,21.55,21.75,24.6,24.65,MO+.5,MO+1.0],[1,1,0,0,1,1,0]);m=(sec+w*.9*g[:,None])[:N];m=filt(m,28)
i=int(.004*SR);m[:i]*=np.linspace(0,1,i)[:,None];z=int((MO+1.05)*SR);m[z:]*=0
m*=float(os.environ.get('GAIN','.62'));e=np.abs(m).max(1);from scipy.ndimage import maximum_filter1d,uniform_filter1d
gn=np.minimum(1,.84/np.maximum(maximum_filter1d(e,481),1e-6));gn=uniform_filter1d(gn,481);m=np.clip(m*gn[:,None],-.88,.88)
from scipy.io import wavfile;wavfile.write(sys.argv[1],SR,(m*32767).astype(np.int16))
