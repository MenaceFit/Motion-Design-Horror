"""python synth.py <sortie> : effets de cinema entierement synthetises (aucun droit de tiers)."""
import sys,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;R=np.random.default_rng(7);O=sys.argv[1]+'/07_cinema';os.makedirs(O,exist_ok=True)
t_=lambda d:np.arange(int(d*SR))/SR
def bp(x,a=None,b=None,o=2):
    if a:x=sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
    if b:x=sosfilt(butter(o,b,'low',fs=SR,output='sos'),x)
    return x
br=lambda d:R.standard_normal(int(d*SR));sig=lambda f:np.sin(2*np.pi*np.cumsum(np.broadcast_to(f,f.shape))/SR);sat=lambda x,k:np.tanh(x*k)/np.tanh(k)
def balaye(x,f0,f1,q=.5):
    """filtre passe-bande glissant, par blocs recouverts"""
    n=2048;h=n//2;w=np.hanning(n);y=np.zeros(len(x)+n);X=np.pad(x,(0,n));fr=np.fft.rfftfreq(n,1/SR)+1
    for i in range(0,len(x),h):c=f0*(f1/f0)**(i/len(x));g=np.exp(-.5*(np.log2(fr/c)/q)**2);y[i:i+n]+=np.fft.irfft(np.fft.rfft(X[i:i+n]*w)*g,n)
    return y[:len(x)]
def salle(x,d=1.8,m=.35,b=5200,pre=.02):
    """reverberation stereo, queue filtree"""
    n=int(d*SR);e=10**(-3*np.arange(n)/n);C=[]
    for k in(0,1):ir=bp(np.random.default_rng(20+k).standard_normal(n)*e,120,b);ir/=np.sqrt((ir**2).sum());y=fftconvolve(np.r_[np.zeros(int((pre+.004*k)*SR)),x],ir);z=np.zeros(max(len(y),len(x)));z[:len(x)]+=x;z[:len(y)]+=m*y;C.append(z)
    n=max(map(len,C));return np.stack([np.pad(c,(0,n-len(c))) for c in C],1)
def ecrit(nom,x,pic=-1.,fin=.05):
    x=x if x.ndim==2 else np.stack([x,x],1);m=np.abs(x).max(1);k=np.where(m>m.max()*10**(-52/20))[0][-1]+1;x=x[:k].copy();f=min(int(fin*SR),k//3);x[-f:]*=np.linspace(1,0,f)[:,None];x[:48]*=np.linspace(0,1,48)[:,None];sf.write(f'{O}/{nom}.wav',x*10**(pic/20)/np.abs(x).max(),SR,subtype='PCM_16');print(nom,round(k/SR,2))
def coup(f0=150,f1=38,d=1.4,k=9,cl=.5):t=t_(d);return sat(sig(f1+(f0-f1)*np.exp(-t*22))*np.exp(-t*k*.35),2.2)+cl*bp(br(d),900,7000)*np.exp(-t*60)
t=t_(2.6);ecrit('sub_drop',sat(sig(34+76*np.exp(-t*1.5))*np.exp(-t*1.2)*np.minimum(1,t/.01),1.8))
ecrit('impact_cinema',salle(coup(170,36,2.4,4)+.5*bp(br(2.4),60,1400)*np.exp(-t_(2.4)*7),3.2,.55,2600))
t=t_(3.2);en=np.minimum(1,t/.05)*np.exp(-t*.95);f=55.;x=sum(sum(np.sin(2*np.pi*f*h*(1+dt)*t+h*k)/h**(.75+.9*t/3.2) for h in range(1,22)) for k,dt in enumerate((-.004,0,.0045)));x+=.6*sum(np.sin(2*np.pi*f*1.5*h*t)/h for h in range(1,14));ecrit('braam',salle(sat(x*en/6,2.6)*np.exp(-t*.4),2.8,.40,3400))
for nom,d in(('riser_2s',2.),('riser_4s',4.)):
    t=t_(d);u=t/d;x=balaye(br(d),220,7800,.55)*u**2.2*1.2+.45*sig(110*2**(u*2.2))*u**1.6+.35*sig(111.3*2**(u*2.2))*u**1.6+.22*sig(220*2**(u*2.2)*(1+.004*np.sin(2*np.pi*(4+10*u)*t)))*u**2;ecrit(nom,salle(sat(x,1.4),.7,.18),fin=.02)
t=t_(1.6);u=t/1.6;x=sum(np.sin(2*np.pi*f*t+f) for f in R.uniform(2500,9500,60))/12+bp(br(1.6),3000)*.8;x=(x*u**3.4);ecrit('cymbale_inversee',np.stack([x,np.roll(x,90)],1),fin=.01)
t=t_(1.1);u=t/1.1;x=balaye(br(1.1),5200,90,.6)*(1-u)**.5*u**.35*1.3+.7*sig(300*(1-u)**1.6+28)*u**.5*(1-u)**.2;ecrit('aspiration_silence',x,fin=.03)
t=t_(.62);u=t/.62;e=np.exp(-((u-.42)/.17)**2);x=balaye(br(.62),500,4800,.7)*e;y=balaye(br(.62),420,4200,.7)*np.exp(-((u-.5)/.17)**2);ecrit('fouet_transition',np.stack([x*(1-u*.7)+y*.2,y*(.3+u*.7)],1))
x=np.zeros(int(2.8*SR));P=[1568,1976,2349,2637,3136,3951,4699,5274]
for i in range(26):a=int((i*.07+R.uniform(0,.03))*SR);f=P[R.integers(8)]*(1+R.uniform(-.002,.002));q=t_(.9);x[a:a+len(q)]+=(np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*f*2.76*q)*np.exp(-q*9))*np.exp(-q*6.5)[:len(q)]*R.uniform(.3,1) if a+len(q)<=len(x) else 0
ecrit('scintillement',salle(x,2.2,.5,9000))
t=t_(1.9);u=t/1.9;gr=np.repeat(R.uniform(.35,1,int(1.9*140)+2),SR//140+1)[:len(t)];x=balaye(br(1.9),1500,3600,.35)*gr*np.minimum(1,t/.02)*np.exp(-((u-.25)/.42)**4)+.8*(R.random(len(t))>.9988)*R.uniform(-3,3,len(t))*np.exp(-t*1.1)+.35*sig(70+0*t)*np.exp(-t*1.4);ecrit('trait_brulant',salle(x,.8,.15))
t=t_(4.);x=sum(np.r_[np.zeros(int(a*SR)),coup(72,40,1.1,16,.02)*g][:len(t)] if True else 0 for a,g in()) if False else np.zeros(len(t))
for a,g in((0,1),(.34,.6),(1.6,1),(1.94,.6)):c=coup(72,40,1.0,16,.02)*g;i=int(a*SR);x[i:i+len(c)]+=c
ecrit('pulsation_grave',salle(bp(x,None,190),1.6,.3,500))
t=t_(4.5);ecrit('acouphene',(np.sin(2*np.pi*6100*t)+.5*np.sin(2*np.pi*6113*t)+.25*np.sin(2*np.pi*9140*t))*np.minimum(1,t/.02)*np.exp(-t*.95),-9.)
t=t_(16.);x=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*r*t+f))*g for f,r,g in((41.2,.07,1),(41.5,.11,.8),(61.7,.05,.5),(82.6,.09,.35),(123.8,.06,.14)));x=x*(1+.25*np.sin(2*np.pi*.125*t))+.35*balaye(br(16.),180,320,.5)*(1+.5*np.sin(2*np.pi*.1875*t));e=np.minimum(1,np.minimum(t/2,(16-t)/2));ecrit('bourdon_sombre',np.stack([x*e,np.roll(x,700)*e],1),-6.)
a=coup(95,42,1.2,10,.35)+.35*bp(br(1.2),180,900)*np.exp(-t_(1.2)*34);x=np.zeros(int(2.0*SR));i=int(.44*SR);x[:len(a)]+=a;x[i:i+len(a)]+=1.1*a;ecrit('coup_double',salle(x,2.6,.5,1800))
t=t_(1.4);x=np.zeros(len(t));a=0.;d=.30;g=1.
while a<1.2 and d>.03:q=t_(min(.24,d));c=np.sin(2*np.pi*np.cumsum(190+520*np.exp(-q*26)*(1+.6*np.sin(2*np.pi*24*q)))/SR)*np.exp(-q*15)*g;i=int(a*SR);x[i:i+len(c)]+=c[:len(x)-i];a+=d;d*=.74;g*=.8
ecrit('rebond_cartoon',salle(x,.4,.12))
t=t_(.07);ecrit('tic_texte',np.sin(2*np.pi*(1500+900*np.exp(-t*260))*t)*np.exp(-t*95)+.35*bp(br(.07),4000)*np.exp(-t*300),-6.,.01)
t=t_(2.6);u=t/2.6;x=balaye(br(2.6),160,2600,.6)*np.sin(np.pi*u)**1.6+.5*sig(98*2**(u*.6))*np.sin(np.pi*u)**2+.3*sum(np.sin(2*np.pi*f*t+f)*np.exp(-((u-.55)/.22)**2) for f in(587,880,1175,1760))/2;ecrit('vague_lumiere',salle(x,2.4,.4))
x=np.zeros(int(3.6*SR))
for k in range(4):
    for a,g,f in((0,1,58),(.27,.7,68)):c=coup(f*1.7,f*.7,.5,34,0)*g;i=int((k*.86+a)*SR);x[i:i+len(c)]+=c[:len(x)-i]
ecrit('battement_coeur',salle(bp(x,30,240),.5,.12,300))
t=t_(.13);ecrit('pop',np.sin(2*np.pi*np.cumsum(380+900*(t/.13)**1.5)/SR)*np.minimum(1,t/.003)*np.exp(-t*34),-3.,.01)
t=t_(.05);x=bp(br(.05),1800,9000)*np.exp(-t*420)+.5*np.sin(2*np.pi*2400*t)*np.exp(-t*300);x=np.r_[x,np.zeros(int(.045*SR)),.55*x];ecrit('clic',x,-4.,.005)
