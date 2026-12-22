"""python ombre.py <decor> essai [plan:u,u] | rendu [plans]   (variables STUDIO_TMP, LARG, HAUT, ECH)"""
import glob
from commun import *
from rue import rue
from lieux import *
DECORS=dict(rue=rue,ecole=ecole,mairie=mairie,maison=maison)
def main():
    d,mode,*a=sys.argv[1:];t0=time.time();objs,plans=DECORS[d]();w,h,sp=(270,480,10) if mode=='essai' else (int(os.environ.get('LARG','1080')),int(os.environ.get('HAUT','1920')),int(os.environ.get('ECH','14')));moteur(w,h,sp,mode!='essai');objs=[*objs,CAM];print('construit',round(time.time()-t0,1),flush=True)
    for nom,ta,tb,L,on,an in plans:
        if a and mode!='essai' and nom not in a:continue
        f0=math.ceil(ta*FPS-1e-6);f1=min(math.ceil(tb*FPS-1e-6),round(DU*FPS));on();fr=range(f0,f1);U=lambda f:min(1,max(0,(f/FPS-ta)/(tb-ta)))
        if mode=='essai':
            us=[.55] if not a else ([float(x) for q in a if q.startswith(nom+':') for x in q.split(':')[1].split(',')]);fr=[round(f0+u*(f1-1-f0)) for u in us]
        else:
            if all(os.path.exists(f'{TMP}/im/{f:04d}.png') for f in fr):continue
            for o in[*objs,*[c for q in objs for c in q.children]]:o.animation_data_clear()
            _cd=CAM.data;_cd.animation_data_clear()
            for f in range(f0-1,f1+1):
                an(U(f) if f0<=f<f1 else (f/FPS-ta)/(tb-ta),f/FPS-ta,f/FPS,f);cle(objs,f);_cd.keyframe_insert('lens',frame=f);_cd.dof.keyframe_insert('focus_distance',frame=f)
            lineaire()
        prec=None
        for f in fr:
            p=f'{TMP}/im/{f:04d}.png' if mode!='essai' else f'{TMP}/essai/{nom}_{f:04d}.png'
            if mode!='essai' and os.path.exists(p):continue
            l=L(f/FPS) if callable(L) else L
            if l is not prec:lumiere(l);prec=l
            if mode=='essai':an(U(f),f/FPS-ta,f/FPS,f)
            S.frame_set(f)
            t=time.time();S.render.filepath=p+'.tmp.png';bpy.ops.render.render(write_still=True);os.replace(p+'.tmp.png',p);print(nom,f,round(time.time()-t,1),flush=True)
if __name__=='__main__':os.makedirs(TMP+'/im',exist_ok=True);os.makedirs(TMP+'/essai',exist_ok=True);main()
