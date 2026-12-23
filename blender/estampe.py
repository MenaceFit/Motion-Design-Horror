"""Planche « estampe » du film : la 3D est rendue en passes (lumiere, normales) puis encree comme une gravure sur bois.
python estampe.py essai f,f | rendu   -> TMP/est/%04d.png (RVBA, 12 i/s, 6.4 s a 14.4 s)"""
from squelette import *
import cv2
FPS=24;T0,T1,TC=6.4,14.4,11.2
def passe():
    """une seule matiere : R lumiere x creux, V et B normales ; rien sous le sol"""
    m=D.materials.new('passe');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;[n.remove(q) for q in list(n) if q.type=='BSDF_PRINCIPLED'];out=next(q for q in n if q.type=='OUTPUT_MATERIAL');g=n.new('ShaderNodeNewGeometry');d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';l(g.outputs['Normal'],d.inputs[0]);d.inputs[1].default_value=Vector((-.62,-.48,.62)).normalized()
    a=n.new('ShaderNodeAttribute');a.attribute_name='v';f=lambda op,x,y:(lambda q:(setattr(q,'operation',op),[l(z,q.inputs[i]) if not isinstance(z,(int,float)) else setattr(q.inputs[i],'default_value',z) for i,z in enumerate((x,y))],q.outputs[0])[-1])(n.new('ShaderNodeMath'))
    r=f('MULTIPLY',f('ADD',f('MULTIPLY',d.outputs['Value'],.5),.5),a.outputs['Fac']);s=n.new('ShaderNodeSeparateXYZ');l(g.outputs['Normal'],s.inputs[0]);c=n.new('ShaderNodeCombineColor');l(r,c.inputs[0]);l(f('ADD',f('MULTIPLY',s.outputs[0],.5),.5),c.inputs[1]);l(f('ADD',f('MULTIPLY',s.outputs[2],.5),.5),c.inputs[2]);e=n.new('ShaderNodeEmission');l(c.outputs[0],e.inputs[0]);p=n.new('ShaderNodeSeparateXYZ');l(g.outputs['Position'],p.inputs[0]);x=n.new('ShaderNodeMixShader');t=n.new('ShaderNodeBsdfTransparent');l(f('GREATER_THAN',p.outputs[2],0.),x.inputs[0]);l(t.outputs[0],x.inputs[1]);l(e.outputs[0],x.inputs[2]);l(x.outputs[0],out.inputs[0]);return m
def grave(p,q,f):
    """traits epais au contour, fins dans les plis, tailles dans l'ombre"""
    I=cv2.imread(p,-1).astype(np.float32)/255;a=I[...,3];C=I[...,:3];b=cv2.GaussianBlur(C,(0,0),1.6);ed=sum(np.hypot(cv2.Sobel(b[...,i],5,1,0),cv2.Sobel(b[...,i],5,0,1)) for i in(0,1))/8
    pli=np.clip((ed-.045)/.05,0,1);h,w=a.shape;br=_br(h,w);ga=cv2.GaussianBlur(a,(0,0),2.2+0);bord=np.clip((cv2.dilate(a,np.ones((7,7)))-cv2.erode(a,np.ones((3,3))))*1.0,0,1)*np.clip(.55+br*1.6,0,1);L=cv2.GaussianBlur(C[...,2],(0,0),2.0);y,x=np.mgrid[0:h,0:w].astype(np.float32);ph=(x*.55+y*1.0+26*br+40*(C[...,1]-.5))/8.2;tr=.5+.5*np.cos(ph*2*PI);om=np.clip((.40-L)/.34,0,1);ta=(tr>1-om*.86).astype(np.float32)*a;ta=cv2.GaussianBlur(ta,(0,0),.8);plein=np.clip((.12-L)/.05,0,1)*a
    en=np.clip(np.maximum.reduce([pli*a,bord,ta*.92,plein]),0,1)*np.clip(.90+br*.5,0,1);pap=np.array([.66,.85,.93],np.float32);omb=np.array([.60,.62,.60],np.float32);z=np.clip((.52-L)/.05,0,1)[...,None];col=pap*(1-z)+omb*z;col*=1+.05*br[...,None];nk=np.array([.20,.10,.07],np.float32);o=np.zeros((h,w,4),np.float32);o[...,:3]=col*(1-en[...,None])+nk*en[...,None];o[...,3]=np.maximum(a,bord);cv2.imwrite(q,(np.clip(o,0,1)*255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,3])
_b={}
def _br(h,w):
    if h not in _b:q=cv2.resize(_tl(),(1024,4096))[:h,:];_b[h]=cv2.resize(q,(w,h)).astype(np.float32)-.5
    return _b[h]
def _tl():
    from base import _tuile
    return _tuile(1024,48,4,81)
def inst(o,m):q=D.objects.new('i',o.data);COL.objects.link(q);l,r,s=m.decompose();q.rotation_mode='QUATERNION';q.location,q.rotation_quaternion,q.scale=l,r,s;return q
def champ(G):
    r=random.Random(21);L=[];h=.150;o=G.o;E=Euler
    def pose(n,x,y,z,e,k=1):L.append(inst(o[n],Matrix.LocRotScale(Vector((x,y,z)),E(e),Vector((h*k,)*3))))
    P=[(r.uniform(-1.6-abs(y)*.45,1.6+abs(y)*.45),y) for y in np.linspace(-.75,13,64)]
    for i,(x,y) in enumerate(P):
        if abs(x)<.25 and y<1:x+=.6
        rz=r.uniform(-1.1,1.1);pose('crane',x,y,.05+.04*r.random(),(r.uniform(-.35,.25),r.uniform(-.7,.7),rz),1.25)
        if i%2==0:pose('thorax',x+r.uniform(.3,.7),y+r.uniform(.2,.5),r.uniform(-.10,.04),(r.choice([-1.35,1.2,-.9]),r.uniform(-.3,.3),r.uniform(-2,2)))
        if i%3==0:pose('bassin',x-r.uniform(.2,.6),y+.4,.03,(r.uniform(-.6,.6),.3,r.uniform(-2,2)))
        for n in r.sample(['hu0','fe1','ti0','av1','fe0','ma0'],3):pose(n,x+r.uniform(-.8,.8),y+r.uniform(-.4,.6),r.uniform(.03,.22),(PI/2+r.uniform(-.35,.25),0,r.uniform(-3,3)))
        if i%4==1:pose('av0',x+.3,y+.1,.42,(PI+r.uniform(-.35,.35),r.uniform(-.3,.3),0));pose('ma0',x+.3,y+.1,.40,(PI+r.uniform(-.3,.3),0,r.uniform(-1,1)),1.2)
    b=Bati()
    for i in range(15):
        x,y=r.uniform(-4,4.5),r.uniform(.8,13);G.lance(b,(x,y,-.2),(r.uniform(-.45,.45),r.uniform(-.3,.3),1),r.uniform(1.7,2.7))
    for x,y,a in[(-1.35,3.2,-.10),(1.75,5.2,.14),(-3.2,8,.05),(3.6,10,-.12)]:
        with b.pousse((x,y,0),(0,a,0)):b.met(cyl(.03,.025,3.6,8),mat('#4a2e1c',.7),(0,0,-.2));b.met(tube([(0,0,3.2),(.62,0,3.2)],.018,6),mat('#4a2e1c',.7));G.lambeau(b,(.33,0,3.2),2.3,.60,r)
    L.append(b.fin('lances'));return L
def main():
    mode,*a=sys.argv[1:];dos=f'{TMP}/est';os.makedirs(dos,exist_ok=True);G=Geant();CH=champ(G);r=random.Random(5);PA=[]
    for i in range(130):o=inst(G.o[r.choice(['crane','hu0','fe1','av1','ce0','lo0','bassin','ti0'])],Matrix());PA.append((o,r.uniform(0,2*PI),r.uniform(5,17),r.uniform(0,1),r.uniform(.16,.42),[r.uniform(-3,3) for _ in range(3)]))
    moteur(1080,1920,6,False);S.view_layers[0].material_override=passe();S.render.film_transparent=True;S.view_settings.view_transform='Raw';S.view_settings.look='None';S.view_settings.exposure=0;S.cycles.use_denoising=False;S.cycles.max_bounces=0;S.cycles.transparent_max_bounces=32;CAM.data.dof.use_dof=False;S.render.image_settings.color_mode='RGBA'
    rd=random.Random(3);dep={n:(rd.uniform(0,2*PI),rd.uniform(7,15),rd.uniform(-3,3),rd.uniform(-3,3)) for n in G.o}
    fr=[int(x) for x in a[0].split(',')] if mode=='essai' else list(range(round(T0*FPS),round(T1*FPS)+1,2))
    for f in fr:
        q=f'{dos}/{f:04d}.png'
        if mode!='essai' and os.path.exists(q):continue
        t=f/FPS
        if t<TC:
            u=(t-T0)/(TC-T0)
            for o in CH:o.hide_render=False
            for o in G.tous()+[p[0] for p in PA]:o.hide_render=True
            cadre((mix(-.75,.55,u),mix(-4.0,-3.2,u),mix(1.15,.95,u)),(mix(-.35,.35,u),6,mix(1.15,1.55,u)),50,tremble=0)
        else:
            u=(t-TC)/(T1-TC)
            for o in CH:o.hide_render=True
            e=ss(.62,1,u);G.pose(p=(0,6,-8.6+1.2*ss(0,1,u)),k=1.6,lomb=(mix(.40,.22,e),0,0),thor=(.15,0,.05),cou=(mix(.35,.08,e),0,0),tete=(.1,0,.10),mach=.55*ss(.80,.95,u),bras=(((-1.15,.30,-.55),(-1.15,0,0),(-.2,0,0)),((-1.35,-.30,.55),(-1.0,0,0),(-.2,0,0))),doigts=((.35,.55),(.30,.5)),etale=(.14,.14))
            for n,o in G.o.items():
                o.hide_render=False;z=o.location.z;c={'cr':.56,'ma':.60,'oe':.56,'th':.20,'ce':.40,'hu':.30,'av':.36,'d0':.44,'d1':.46}.get(n[:2] if n!='mach' else 'cr',.06)+.05*dep[n][0]/6.3+(.10 if n in('ma0','ma1') else 0)-(.18 if n in('ma0','ma1') else 0);v=min(1,max(0,(u-c)/.25));v=1-(1-v)**3;an,R,q1,q2=dep[n];p0=Vector((math.cos(an)*R,4+math.sin(an)*R*.6,.1));w=1-v;o.hide_render=v<=0;o.location=o.location.lerp(p0,w)+Vector((0,0,4.5*math.sin(PI*v)*(w>0)));o.rotation_quaternion=o.rotation_quaternion@Euler((q1*w,q2*w,q1*w)).to_quaternion()
            for o,an,R,c,k,s in PA:
                o.hide_render=False;v=((u*1.15-c*.8)/.42);on=0<v<1;v=min(1,max(0,v));o.scale=(k if on or v==0 else 0,)*3;w=1-v*v*(3-2*v);A=an+3.2*v;o.location=(math.cos(A)*R*w,6+math.sin(A)*R*.55*w,.12+15*v**1.5);o.rotation_quaternion=Euler([x*(1+2*v) for x in s]).to_quaternion()
            cadre((mix(-.8,.5,u),-13.5,1.0),(0,6,mix(7.2,8.4,u)),62,tremble=0)
        S.render.filepath=f'{TMP}/passe.png';bpy.ops.render.render(write_still=True);grave(f'{TMP}/passe.png',q,f);print('OK',f,flush=True)
main()
