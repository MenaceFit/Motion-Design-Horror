"""python capte.py <cc0.json> <travail> <sortie> : telecharge 3 candidats CC0 par son, garde celui que le detecteur reconnait le mieux, coupe, met au niveau."""
import sys,json,os,numpy as np,soundfile as sf,librosa,torch
from huggingface_hub import hf_hub_download as g
from concurrent.futures import ThreadPoolExecutor as TP
from liste import L
D=json.load(open(sys.argv[1]));W,O=sys.argv[2:4];os.makedirs(W,exist_ok=True)
def ch(q,lab,n=3):
    w=q.lower().split();R=[]
    for k,v in D.items():
        if lab and lab.lower() not in v['l'].lower().split(',') and lab.lower() not in v['l'].lower():continue
        T=v['t'].lower();G=' '.join(v['g']).lower();s=sum(3*(x in T)+1.5*(x in G)+.5*(x in v['l'].lower()) for x in w)
        if s>0 and 'music' not in v['l'].lower():R.append((s-.12*len(v['l'].split(','))-.01*len(T),k))
    R.sort(reverse=True);return [k for _,k in R[:n]]
def dl(k):
    import time
    for e in(20,40,60,90,120,0):
        try:return k,g_(k)
        except Exception as x:print('attente',e,repr(x)[:80],flush=True);time.sleep(e)
    return k,None
def g_(k):return g('Fhrozen/FSD50k',f"clips/{D[k]['s']}/{k}.wav",repo_type='dataset')
# REFAIRE='nom=recherche@etiquette;...' : seconde passe, 6 candidats, seulement pour ces sons
X=dict(a.split('=') for a in os.environ.get('REFAIRE','').split(';') if a)
C={i:ch(*(X.get(r[1],r[2]).split('@')+[''])[:2],6 if X else 3) if not X or r[1] in X else [] for i,r in enumerate(L)}
# FIXE='nom=id;...' : choix manuel, passe avant tout
Y=dict(a.split('=') for a in os.environ.get('FIXE','').split(';') if a);X.update(Y)
if Y:C={i:[Y[r[1]]] if r[1] in Y else [] for i,r in enumerate(L)}
with TP(2) as p:F=dict(p.map(dl,sorted({k for c in C.values() for k in c})))
print('telecharges',len(F),flush=True)
def coupe(y,sr,d):
    m=np.abs(y).max(1);s=20*np.log10(np.maximum(librosa.util.frame(np.pad(m,(0,512)),frame_length=512,hop_length=256).max(0),1e-6)/m.max());on=np.where(s>-38)[0];a=max(0,on[0]*256-int(.008*sr));b=min(len(y),on[-1]*256+int(.12*sr));y=y[a:b]
    if d<=8 and len(y)>d*sr:                             # garde le passage le plus fort
        e=np.convolve((y**2).sum(1)[::64],np.ones(int(d*sr/64)),'valid');i=int(e.argmax())*64;lo=max(0,i-int(.05*sr));y=y[lo:lo+int(d*sr)]
    y=y[:int(d*sr)].copy();f=min(int(.004*sr),len(y)//8);q=min(int((.6 if d>8 else .12)*sr),len(y)//4);y[:f]*=np.linspace(0,1,f)[:,None];y[-q:]*=np.cos(np.linspace(0,np.pi/2,q))[:,None]**2;return y*(10**(-1/20)/np.abs(y).max())
from transformers import AutoFeatureExtractor,ASTForAudioClassification
torch.set_num_threads(3);n='MIT/ast-finetuned-audioset-10-10-0.4593';fe=AutoFeatureExtractor.from_pretrained(n);m=ASTForAudioClassification.from_pretrained(n).eval();A=[];B=[]
for i,r in enumerate(L):
    for k in [q for q in C[i] if F[q]]:
        y,sr=sf.read(F[k],always_2d=True);y=np.nan_to_num(y)
        if np.abs(y).max()<1e-4:continue
        y=coupe(y,sr,r[4]);A.append((i,k,y,sr));B.append(librosa.resample(y.mean(1),orig_sr=sr,target_sr=16000))
S={}
with torch.no_grad():
    for j in range(0,len(B),12):
        P=torch.sigmoid(m(**fe(B[j:j+12],sampling_rate=16000,return_tensors='pt')).logits).numpy()
        for (i,k,y,sr),q in zip(A[j:j+12],P):
            w=L[i][3].lower().split('|');v=max([float(q[c]) for c,l in m.config.id2label.items() if any(x in l.lower() for x in w)] or [0]);sp=float(q[0]);T=q.argsort()[::-1][:3];S.setdefault(i,[]).append((v-.8*sp*('speech' not in L[i][3].lower()),v,k,y,sr,[m.config.id2label[c] for c in T]))
        print(j,flush=True)
R=[]
for i,r in enumerate(L):
    if i not in S:
        if C[i] or not X:print('RIEN',r[1])
        continue
    _,v,k,y,sr,T=max(S[i],key=lambda a:a[0]);os.makedirs(f'{O}/{r[0]}',exist_ok=True);y=librosa.resample(y.T,orig_sr=sr,target_sr=48000).T if sr!=48000 else y;sf.write(f'{O}/{r[0]}/{r[1]}.wav',np.clip(y,-1,1),48000,subtype='PCM_16');R.append(dict(dossier=r[0],nom=r[1],id=k,titre=D[k]['t'],auteur=D[k]['u'],score=round(v,2),duree=round(len(y)/48000,2),vu=T))
if X:
    N={r['nom'] for r in R};R=[r for r in json.load(open(f'{W}/pack.json')) if r['nom'] not in N]+R
json.dump(R,open(f'{W}/pack.json','w'),ensure_ascii=False,indent=0);print('FIN',len(R))
