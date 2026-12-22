"""python controle/qa.py <video.mp4> <slug> [seuil_image_figee_%] : tient en moins d'une minute"""
import sys,json,re,subprocess as sp,numpy as np
from pathlib import Path
v,slug=sys.argv[1:3];lim=float(sys.argv[3]) if len(sys.argv)>3 else 1;H=Path(__file__).resolve().parents[1]/'histoires'/slug
q=json.loads(sp.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',v],capture_output=True,text=True).stdout);V=next(s for s in q['streams'] if s['codec_type']=='video');A=next(s for s in q['streams'] if s['codec_type']=='audio')
D=json.load(open(H/'mots.json'))['duree'];P=json.load(open(H/'plans.json'));fps=eval(V['r_frame_rate']);ok=True
def t(n,c,x):
    global ok;ok&=bool(c);print('PASS' if c else 'ECHEC',n,x)
w,h=108,192;b=sp.run(['ffmpeg','-v','error','-i',v,'-vf',f'scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout;I=np.frombuffer(b,np.uint8).reshape(-1,h,w).astype(np.int16)
d=np.abs(np.diff(I,axis=0)).mean((1,2));L=I.mean((1,2));T=np.arange(len(I))/fps
t('format',(V['width'],V['height'],V['codec_name'],V['pix_fmt'],A['codec_name'])==(1080,1920,'h264','yuv420p','aac'),(V['width'],V['height'],V['codec_name'],V['pix_fmt'],fps,A['codec_name'],A['sample_rate']))
t('duree',abs(float(q['format']['duration'])-D)<.1,f"{float(q['format']['duration']):.2f}s / {D:.2f}s ; {len(I)} images")
t('images figees',(d<.02).mean()*100<=lim,f'{(d<.02).mean()*100:.2f} %')
n=(L<4)&(T<D-.6);t('noir hors fin',n.sum()/fps<=.45*max(1,1),f'{n.sum()/fps:.2f} s')
S=[y-x for x,y,_ in P];t('rythme',np.median(S)<=2.2,f'{len(P)} plans, mediane {np.median(S):.2f} s, plus long {max(S):.2f} s')
c=[a for a,_,_ in P[1:]];pic=[d[max(0,int(a*fps)-2):int(a*fps)+3].max() for a in c];t('coupes visibles',min(pic)>2,f'ecart mini {min(pic):.1f}')
e=sp.run(['ffmpeg','-hide_banner','-i',v,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[-1];lu=float(re.search(r'I:\s+(-?[\d.]+)',e)[1]);pk=float(re.search(r'Peak:\s+(-?[\d.]+)',e)[1])
t('sonie',abs(lu+14)<=1,f'{lu} LUFS');t('crete vraie',pk<=-1,f'{pk} dBTP');t('poids',True,f"{int(q['format']['size'])/1e6:.1f} Mo, {int(q['format']['bit_rate'])/1e6:.1f} Mb/s");print(slug,'TOUT PASSE' if ok else 'A REPRENDRE')
