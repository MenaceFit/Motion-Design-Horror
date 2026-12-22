"""python audio/mix.py <slug>  ->  histoires/<slug>/mix.wav
Voix = reference. Musique et ambiances baissees automatiquement sous la voix, bruitages cales sur les coupes et les mots, silences ecrits, master -14 LUFS."""
import sys,json,subprocess as sp,numpy as np,re
from pathlib import Path
R=Path(__file__).resolve().parents[1];slug=sys.argv[1];H=R/'histoires'/slug;SR=48000
def lire(f,af=None):
    c=['ffmpeg','-v','error','-i',str(f)]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'];return np.frombuffer(sp.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
db=lambda g:10**(g/20)
def fenetre(x,n):
    e=np.concatenate([[0],np.cumsum((x**2).mean(1))]);i=np.arange(len(x));a=np.maximum(0,i-n//2);b=np.minimum(len(x),i+n//2);return np.sqrt((e[b]-e[a])/np.maximum(1,b-a))
J=json.load(open(H/'mots.json'));P=json.load(open(H/'plans.json'));D=J['duree'];N=int(D*SR);m=lambda i:J['mots'][i]['debut'];f=lambda i:J['mots'][i]['fin']
def plan(n): return next(a for a,b,k in P if k==n)
v=lire(H/'voix_finale.wav','highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2')[:N];v=np.pad(v,((0,N-len(v)),(0,0)))
e=fenetre(v,int(.05*SR));act=e>db(-40);v*=db(-17)/np.sqrt((v[act]**2).mean());vr=db(-17)
duck=np.convolve((fenetre(v,int(.12*SR))>db(-38)).astype(float)[::48],np.r_[np.ones(60),np.linspace(1,0,260)]/190,'same').clip(0,1);duck=np.interp(np.arange(N),np.arange(len(duck))*48,duck)
bus=np.zeros((N,2));lit=np.zeros((N,2));cache={}
def son(n):
    if n not in cache:
        x=lire(R/'audio/bibliotheque'/(n+'.mp3'));w=fenetre(x,int(.1*SR));k=np.argmax(w>w.max()*.12);x=x[max(0,k-240):];cache[n]=x/w.max()
    return cache[n].copy()
def fx(n,t,g,dur=None,pan=0,vit=1,fin=.08):      # g : dB par rapport a la voix, sur les 100 ms les plus fortes
    x=son(n)
    if vit!=1:i=np.arange(0,len(x)-1,vit);x=np.stack([np.interp(i,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    if dur:x=x[:int(dur*SR)]
    k=min(len(x),int(fin*SR));x[-k:]*=np.linspace(1,0,k)[:,None];x=x*vr*db(g)*np.array([1-max(0,pan),1+min(0,pan)]);a=int(t*SR)
    if a<0:x=x[-a:];a=0
    b=min(N,a+len(x))
    if b>a:bus[a:b]+=x[:b-a]
def env(pts):
    t,g=zip(*pts);return np.interp(np.arange(N)/SR,t,g)
def nappe(n,pts,sous=0,boucle=True):              # pts : (temps, dB rel. voix) ; sous : baisse sous la voix
    x=son(n);x=x/ (np.sqrt((x**2).mean())+1e-9)
    if boucle and len(x)<N:
        k=int(.25*SR);y=x.copy()
        while len(y)<N:y=np.concatenate([y[:-k],y[-k:]*np.linspace(1,0,k)[:,None]+x[:k]*np.linspace(0,1,k)[:,None],x[k:]])
        x=y
    x=np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N];lit[:]+=x*vr*(10**(env(pts)/20)*10**(-sous*duck/20))[:,None]
exec((H/'sons.py').read_text())
mix=v+lit+bus;k=int(.012*SR);mix[-k:]*=np.linspace(1,0,k)[:,None]
def ecrit(x,o):sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',str(o)],input=x.astype(np.float32).tobytes(),check=True)
def mesure(o):
    t=sp.run(['ffmpeg','-hide_banner','-i',str(o),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[-1];return float(re.search(r'I:\s+(-?[\d.]+)',t)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',t)[1])
g=0;o=H/'mix.wav';tmp=H/'_mix_brut.wav';ecrit(mix,tmp);g=-14-mesure(tmp)[0]
for _ in range(4):
    sp.run(['ffmpeg','-v','error','-y','-i',str(tmp),'-af',f'volume={g}dB,alimiter=limit=0.8:attack=3:release=60:level=false,aresample={SR}','-c:a','pcm_s24le',str(o)],check=True);L,T=mesure(o);g+=-14-L
a=np.sqrt(((lit+bus)[act]**2).mean());print(slug,f'{D:.2f}s  {L} LUFS  crete {T} dBTP  voix/reste sous la voix : {20*np.log10(vr/a):.1f} dB');tmp.unlink()
