"""python chrome.py <dossier> [f0 f1 pas] [taille] [ech] : boule liquide qui se herisse en masse de chrome, fond transparent, pour incrustation dans motion/."""
import bpy,sys,math,os,time,numpy as np
from mathutils import Vector
D=sys.argv[1];f0,f1,pas=[int(v) for v in (sys.argv[2:5] or (0,150,1))];TA=int(sys.argv[5]) if len(sys.argv)>5 else 800;EC=int(sys.argv[6]) if len(sys.argv)>6 else 16;os.makedirs(D,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles;c.samples=EC;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.glossy_bounces=5;c.use_adaptive_sampling=False
r=sc.render;r.resolution_x=r.resolution_y=TA;r.film_transparent=True;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.use_persistent_data=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - High Contrast';sc.view_settings.exposure=.25
w=bpy.data.worlds.new('m');sc.world=w;w.use_nodes=True;NT=w.node_tree;_c=NT.nodes.new('ShaderNodeTexCoord');_s=NT.nodes.new('ShaderNodeSeparateXYZ');_m=NT.nodes.new('ShaderNodeMapRange');_m.inputs[1].default_value=-1;_r=NT.nodes.new('ShaderNodeValToRGB');NT.links.new(_c.outputs['Generated'],_s.inputs[0]);NT.links.new(_s.outputs['Z'],_m.inputs[0]);NT.links.new(_m.outputs[0],_r.inputs[0]);NT.links.new(_r.outputs[0],NT.nodes['Background'].inputs[0]);_e=_r.color_ramp.elements
_e[0].position=0;_e[0].color=(.75,.07,.012,1);_e[1].position=1;_e[1].color=(1.3,1.25,1.35,1)
for _p,_k in((.30,(.10,.012,.02)),(.46,(.012,.008,.02)),(.52,(.03,.02,.06)),(.58,(.55,.50,.72)),(.70,(.10,.08,.2)),(.80,(.05,.04,.09)),(.88,(.9,.88,1.))):_q=_e.new(_p);_q.color=(*_k,1)
def mat(n,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m
def pan(p,t,co,f):
    bpy.ops.mesh.primitive_plane_add(size=1,location=p);o=bpy.context.object;o.scale=(*t,1);o.rotation_euler=(-Vector(p)).to_track_quat('Z','Y').to_euler();o.data.materials.append(mat('p',Base_Color=(0,0,0,1),Emission_Color=(*co,1),Emission_Strength=f));o.visible_camera=False
pan((0,-1,6),(5,2.2),(1,.97,.92),9);pan((-6,-2,1),(.7,7),(1,1,1),13);pan((-4.6,-4.6,-1),(.25,6),(1,1,1),10);pan((6,-1,.5),(1.6,6),(.42,.28,1),9);pan((3.2,-6.5,3.4),(1.6,1.0),(1,1,1),9);pan((0,1,-6),(7,3),(1,.09,.012),.9);pan((2,6,2),(6,.7),(1,.5,.3),8)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7,radius=1);o=bpy.context.object;me=o.data;me.shade_smooth();me.materials.append(mat('chrome',Base_Color=(.93,.93,.96,1),Metallic=1.,Roughness=.045))
n=len(me.vertices);P=np.empty(n*3,np.float32);me.vertices.foreach_get('co',P);P=P.reshape(-1,3);P/=np.linalg.norm(P,axis=1,keepdims=True);g=(1+5**.5)/2;V=np.array([(0,a,b*g) for a in(-1,1) for b in(-1,1)]+[(a,b*g,0) for a in(-1,1) for b in(-1,1)]+[(b*g,0,a) for a in(-1,1) for b in(-1,1)],float);V/=np.linalg.norm(V,axis=1,keepdims=True);DV=P@V.T
bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=.13);pt=bpy.context.object;pt.data.shade_smooth();pt.data.materials.append(mat('point',Base_Color=(1,.1,.02,1),Emission_Color=(1,.075,.012,1),Emission_Strength=.62))
ca=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',ca);sc.collection.objects.link(co);sc.camera=co;ca.lens=70;co.location=(0,-9.6,1.1);co.rotation_euler=(-Vector(co.location)).to_track_quat('-Z','Y').to_euler()
def res(s,f,z):
    if s<=0:return 0.
    q=math.sqrt(1-z*z);return 1-math.exp(-z*6.2832*f*s)*(math.cos(6.2832*f*q*s)+z/q*math.sin(6.2832*f*q*s))
for f in range(f0,f1,pas):
    p=f'{D}/{f:04d}.png'
    if os.path.exists(p):continue
    t=f/60;R=np.full(n,1.0);liq=max(0,1-t*1.6);R+=.10*liq*(np.sin(P[:,0]*4+t*9)+np.sin(P[:,1]*5-t*8)+np.sin(P[:,2]*4.4+t*7))
    for i in range(12):k=res(t-.32-.05*((i*5)%12),2.1,.42);R+=k*(1.0*np.exp((DV[:,i]-1)*21)-.02)
    R*=1.0-.10*res(t-.35,2,.6);me.vertices.foreach_set('co',(P*R[:,None]).astype(np.float32).ravel());me.update();o.rotation_euler=(.35+t*.75,.2*math.sin(t*2),t*1.5)
    a=t*3.0-1.9;pt.location=(2.35*math.cos(a),2.35*math.sin(a),.55*math.sin(a*1.3));r.filepath=p+'.tmp.png';t0=time.time();bpy.ops.render.render(write_still=True);os.replace(p+'.tmp.png',p);print('chrome',f,round(time.time()-t0,1),flush=True)
