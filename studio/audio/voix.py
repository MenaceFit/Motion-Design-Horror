"""Texte -> voix ElevenLabs + horodatage des mots.   python voix.py <histoire> <voice_id> <modele> <debit> [silence_max]
Coupe les silences trop longs, accelere sans changer la hauteur, ecrit voix.wav et words.json."""
import sys,json,base64,subprocess,urllib.request,re,pathlib,wave
import numpy as np
slug,vid,model,rate=sys.argv[1:5];rate=float(rate);SM=float(sys.argv[5]) if len(sys.argv)>5 else .18
d=pathlib.Path(__file__).resolve().parents[1]/'histoires'/slug;txt=(d/'script.txt').read_text().strip()
raw=d/'voix_brute.json'
if not raw.exists():
    b=json.dumps(dict(text=txt,model_id=model,voice_settings=dict(stability=.45,similarity_boost=.8))).encode()
    q=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128',b,{'Content-Type':'application/json'})
    try:raw.write_bytes(urllib.request.urlopen(q,timeout=110).read())
    except urllib.error.HTTPError as e:sys.exit(e.read().decode()[:600])
j=json.loads(raw.read_text());a=j['alignment']
(d/'v.mp3').write_bytes(base64.b64decode(j['audio_base64']))
C,S,E=a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']
W=[];cur=None
for c,s,e in zip(C,S,E):
    if c.isspace():cur=None;continue
    if cur is None:cur=dict(mot='',debut=s,fin=e);W.append(cur)
    cur['mot']+=c;cur['fin']=e
W=[w for w in W if re.search(r'\w',w['mot'])]
pcm=lambda f,*x:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(f),*x,'-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
y=pcm(d/'v.mp3');sr=48000;h=480
r=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);sil=r<max(.004,.035*np.percentile(r,95))
keep=np.ones(len(y),bool);i=0
while i<len(sil):
    if sil[i]:
        k=i
        while k<len(sil) and sil[k]:k+=1
        n=(k-i)*h;m=int(SM*sr)
        if n>m:
            c0=i*h+m//2;keep[c0:c0+n-m]=False
        i=k
    else:i+=1
cum=np.r_[0,np.cumsum(keep)];f=lambda t:float(cum[min(len(y),int(t*sr))])/sr/rate
z=y[keep]
def save(p,x):
    with wave.open(str(p),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes())
save(d/'t.wav',z);save(d/'voix.wav',pcm(d/'t.wav','-af',f'rubberband=tempo={rate}:formant=preserved'))
out=[dict(mot=w['mot'],debut=round(f(w['debut']),3),fin=round(f(w['fin']),3)) for w in W]
(d/'words.json').write_text(json.dumps(out,ensure_ascii=False,indent=0))
(d/'t.wav').unlink();(d/'v.mp3').unlink()
T=len(z)/sr/rate;print(slug,'duree',round(T,1),'mots',len(W),'debit',round(len(W)/T*60),'brut',round(len(y)/sr,1))
