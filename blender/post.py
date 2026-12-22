"""python post.py <dossier im> <sortie.mp4> [f0 f1] : agrandissement, halo, aberration legere, vignette, grain, sous-titres. Aucun son."""
import sys,json,math,os,subprocess,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
ICI=os.path.dirname(os.path.abspath(__file__));D,O=sys.argv[1:3];M=json.load(open(ICI+'/../studio/histoires/ombre/mots.json'));mots=M['mots'];W,H,FPS=1080,1920,24;N=round(M['duree']*FPS);f0,f1=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,N);cv2.setNumThreads(1)
P=ICI+'/../studio/polices/outfit-800.ttf';F=ImageFont.truetype(P,118)
def vignette_mot(t):
    w=F.getlength(t);k=min(1,930/w);f=F if k==1 else ImageFont.truetype(P,int(118*k));w=int(f.getlength(t))+90;im=Image.new('RGBA',(w,220));s=Image.new('L',(w,220),0);ImageDraw.Draw(s).text((w/2,117),t,font=f,anchor='mm',fill=235,stroke_width=13,stroke_fill=235);s=cv2.GaussianBlur(np.array(s),(0,0),9)
    ImageDraw.Draw(im).text((w/2,110),t,font=f,anchor='mm',fill='#E3FF0B',stroke_width=11,stroke_fill='#0b0b0f');a=np.array(im).astype(np.float32)/255;A=a[...,3:];sh=s[...,None].astype(np.float32)/255*.55;al=A+sh*(1-A);return a[...,:3]*A,al
C={};T=[]
for i,m in enumerate(mots):T.append((m['debut'],mots[i+1]['debut'] if i+1<len(mots) else M['duree']+1,m['mot'] if 'mot' in m else m['texte']))
for *_,t in T:C.setdefault(t,vignette_mot(t))
y,x=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot((x-W/2)/W*1.05,(y-H/2)/H*1.25);VIG=(1-.34*np.clip(r-.33,0,1)**1.5*2.2)[...,None].astype(np.float32);R=np.random.default_rng(1);GR=[cv2.GaussianBlur(R.normal(0,1,(H,W)).astype(np.float32),(0,0),.7)[...,None]*.0125 for _ in range(8)]
def image(f):
    p=f'{D}/{f:04d}.png';a=cv2.imread(p)
    if a is None:raise SystemExit('manque '+p)
    a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4)[...,::-1].astype(np.float32)/255
    if f<82:l=a.max(2,keepdims=True);a=a*(np.maximum(l,1e-3)**(-.30*(1-l)))  # deux premiers plans a contre-jour : ombres relevees, hautes lumieres intactes
    a=a+.45*(a-cv2.GaussianBlur(a,(0,0),1.3));a=np.clip(a,0,1);q=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);l=q.max(2,keepdims=True);h=q*np.clip((l-.74)/.26,0,1)**1.5;b=.5*cv2.GaussianBlur(h,(0,0),5)+.5*cv2.GaussianBlur(h,(0,0),22);b=cv2.resize(b,(W,H));a=1-(1-a)*(1-.34*np.clip(b,0,1))
    g=a.mean(2,keepdims=True);a=g+(a-g)*1.07;a=a*VIG+GR[f*5%8]*(1.1-g);t=f/FPS
    for d,e,m in T:
        if d-1e-6<=t<e:
            c,al=C[m];u=(t-d)/.17;k=1 if u>=1 else .72+.28*(1+2.2*(u-1)**3+1.2*(u-1)**2)*1.0;k=min(k,1.12);h,w=c.shape[:2];A=cv2.warpAffine(np.dstack([c,al]),np.float32([[k,0,W/2-k*w/2],[0,k,H*.695-k*h/2]]),(W,H),flags=cv2.INTER_LINEAR);a=a*(1-A[...,3:])+A[...,:3];break
    return (np.clip(a,0,1)*255+.5).astype(np.uint8).tobytes()
if __name__=='__main__':
    if O.endswith('.png'):Image.frombytes('RGB',(W,H),image(f0)).save(O);sys.exit()
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','15','-maxrate','22M','-bufsize','44M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',O],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(3) as x:
        for a in range(f0,f1,12):
            for z in x.map(image,range(a,min(a+12,f1))):e.stdin.write(z)
    e.stdin.close();sys.exit(e.wait())
