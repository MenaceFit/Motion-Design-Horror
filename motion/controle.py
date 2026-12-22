"""python controle.py <film.mp4> [ips] [duree] : format, piste son, images noires, figees, planche horodatee a cote du fichier. Lecture en 90x160, environ 10 s."""
import sys,subprocess,json,numpy as np
f=sys.argv[1];j=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f],capture_output=True).stdout);v=[s for s in j['streams'] if s['codec_type']=='video'][0];son=any(s['codec_type']=='audio' for s in j['streams']);a,b=map(int,v['r_frame_rate'].split('/'));ips=a/b;D=float(j['format']['duration']);pb=[]
r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=90:160','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,160,90,3);n=len(r);d=np.array([np.abs(r[i].astype(np.int16)-r[i-1]).mean() for i in range(1,n)]);l=r.reshape(n,-1).mean(1)
def suites(m,mini):
    o=[];k=0
    for i,x in enumerate([*m,False]):
        if x:k+=1
        else:
            if k>=mini:o.append((round((i-k)/ips,2),round(k/ips,2)))
            k=0
    return o
print(f"{v['width']}x{v['height']} {ips:g} i/s, {n} images, {D:.2f} s, {int(j['format']['bit_rate'])/1e6:.1f} Mb/s, son : {'oui' if son else 'non'}")
if (v['width'],v['height'])!=(1080,1920):pb.append('format')
if len(sys.argv)>2 and abs(ips-float(sys.argv[2]))>.01:pb.append('ips')
if len(sys.argv)>3 and abs(n/ips-float(sys.argv[3]))>.06:pb.append('duree')
no,fi=suites(l<3,round(.15*ips)),suites(d<.02,round(.4*ips));print('noires (debut, duree)',no,'| figees',fi);pb+=['noires']*bool(no)+['figees']*bool(fi)
print('coupes franches',int(((d>25)).sum()));p=f.rsplit('.',1)[0]+'_planche.jpg';subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf',f'fps={32/D},scale=200:-1,tile=8x4','-frames:v','1','-q:v','3',p]);print('planche',p);print('A VERIFIER : '+', '.join(pb) if pb else 'CONTROLE OK');sys.exit(bool(pb))
