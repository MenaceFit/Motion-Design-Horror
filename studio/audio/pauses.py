"""Pose les silences dramatiques : voix.wav + rythme.json -> voix_finale.wav + mots.json (temps definitifs)."""
import sys,json,wave,pathlib,subprocess,numpy as np
d=pathlib.Path(__file__).resolve().parents[1]/'histoires'/sys.argv[1];R=json.loads((d/'rythme.json').read_text());W=json.loads((d/'words.json').read_text());sr=48000
k=R.get('tempo',1);raw=subprocess.run(['ffmpeg','-v','error','-i',str(d/'voix.wav'),'-af',f'rubberband=tempo={k}:formant=preserved','-f','s16le','-'],capture_output=True).stdout
y=np.frombuffer(raw,np.int16)
for w in W:w['debut']/=k;w['fin']/=k
out=[np.zeros(int(R.get('avant',0)*sr),np.int16)];off=R.get('avant',0);p=0;M=[]
env=np.abs(y.astype(float))
for i,w in enumerate(W):
    M.append(dict(mot=w['mot'],debut=round(w['debut']+off,3),fin=round(w['fin']+off,3)))
    s=R['apres'].get(w['mot']+'#'+str(i)) or R['apres'].get(w['mot'])
    if s and i+1<len(W):
        a,b=int((w['fin']-.05)*sr),int((W[i+1]['debut']+.02)*sr);b=max(b,a+2400)
        e=np.convolve(env[a:b],np.ones(960)/960,'same');c=a+int(e.argmin())   # coupe au point le plus calme
        out+=[y[p:c],np.zeros(int(s*sr),np.int16)];p=c;off+=s
out+=[y[p:],np.zeros(int(R['apres_fin']*sr),np.int16)];z=np.concatenate(out)
with wave.open(str(d/'voix_finale.wav'),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes(z.tobytes())
json.dump(dict(duree=round(len(z)/sr,3),mots=M),open(d/'mots.json','w'),ensure_ascii=False)
print(sys.argv[1],round(len(z)/sr,2),' '.join(f"{i}:{w['mot']}@{w['debut']:.2f}" for i,w in enumerate(M)))
