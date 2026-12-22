"""Banc d'essai Blender : personnage "cube" articule + rue stylisee + lumiere de fin du monde.

Teste avec bpy 5.3.1. Moteurs : BLENDER_EEVEE (GPU conseille) ou CYCLES.
    python blender_personnage.py CYCLES .
Rend <dossier>/<MOTEUR>.png. Le dossier doit contenir visage_effraye.png (decal du visage, fond transparent).
C'est un point de depart technique, PAS le niveau de finition final : voir la section 7 du prompt.
"""
import bpy,math,random,sys,time
from mathutils import Vector
random.seed(7);D=bpy.data;C=bpy.context
bpy.ops.wm.read_factory_settings(use_empty=True);S=C.scene
def mat(n,c,r=.55,e=0,noise=.06):
    m=D.materials.new(n);m.use_nodes=True;N=m.node_tree;b=next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value=r;b.inputs['Base Color'].default_value=(*c,1)
    if e:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=e
    elif noise:
        t=N.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=6;v=N.nodes.new('ShaderNodeHueSaturation');v.inputs['Color'].default_value=(*c,1)
        mr=N.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=1-noise*2;mr.inputs['To Max'].default_value=1+noise*2
        N.links.new(t.outputs[0],mr.inputs[0]);N.links.new(mr.outputs[0],v.inputs['Value']);N.links.new(v.outputs[0],b.inputs['Base Color'])
    return m
def box(n,loc,size,m,bev=.06,par=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);o=C.object;o.name=n;o.scale=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4
        for p in o.data.polygons:p.use_smooth=True
    o.data.materials.append(m)
    if par:o.parent=par
    return o
skin=mat('skin',(.86,.56,.42),.5);green=mat('jacket',(.20,.27,.07),.8,noise=.15);jean=mat('jean',(.10,.10,.14),.85,noise=.15);white=mat('w',(.8,.8,.78));hairm=mat('hair',(.055,.02,.012),.35);red=mat('red',(.65,.02,.02),.7);sole=mat('s',(.25,.09,.04))
def hero(x,y,rz):
    r=D.objects.new('hero',None);S.collection.objects.link(r)
    box('torso',(0,0,3),(2,1,2),green,.08,r);box('shirt',(0,-.51,3),(.55,.06,1.9),white,.02,r)
    for s in(-1,1):
        # pivot vide a l'epaule / hanche : tout membre tourne autour de son articulation
        for nm,px,pz,mt,a in(('arm',1.52,3.8,green,.5*s),('leg',.5,2,jean,-.4*s)):
            p=D.objects.new(nm+'_piv',None);S.collection.objects.link(p);p.parent=r;p.location=(px*s,0,pz);p.rotation_euler=(a,0,0)
            box(nm,(0,0,-.8 if nm=='arm' else -1),(.98,.98,2),mt,.08,p)
            box(nm+'end',(0,0,-1.72 if nm=='arm' else -1.9),(.9,.9,.3) if nm=='arm' else (1.02,1.04,.25),skin if nm=='arm' else sole,.06,p)
    box('head',(0,0,4.68),(1.3,1.2,1.22),skin,.2,r)
    box('scarf',(0,-.05,4.06),(1.5,1.25,.22),red,.1,r)
    for i in range(26):
        u=random.uniform(-.62,.62);v=random.uniform(-.5,.62)
        h=box('tuft',(u,v,5.28+random.uniform(0,.12)),(.42,.42,.34),hairm,.14,r,(random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(0,3)))
    box('hairback',(0,.42,4.95),(1.44,.62,.85),hairm,.16,r)
    # decal visage = plan image alpha 1 cm devant la tete
    bpy.ops.mesh.primitive_plane_add(size=1.15,location=(0,-.612,4.66),rotation=(math.pi/2,0,0));f=C.object;f.parent=r
    m=D.materials.new('face');m.use_nodes=True;N=m.node_tree;b=next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED');t=N.nodes.new('ShaderNodeTexImage');t.image=D.images.load(sys.argv[-1]+'/visage_effraye.png')
    N.links.new(t.outputs[0],b.inputs['Base Color']);N.links.new(t.outputs[1],b.inputs['Alpha']);f.data.materials.append(m)
    r.location=(x,y,0);r.rotation_euler=(0,0,rz);return r
hero(0,0,math.radians(26))
road=mat('road',(.045,.045,.055),.9,noise=.2);side=mat('side',(.42,.38,.36),.9,noise=.1);line=mat('line',(.7,.45,.05))
box('road',(0,40,-.1),(14,140,.2),road,0)
for i in range(14):box('l',(0,-4+i*7,.01),(.25,3,.02),line,0)
wall=[mat('wa%d'%i,c,.85,noise=.12) for i,c in enumerate([(.45,.27,.18),(.55,.45,.33),(.30,.09,.06),(.28,.36,.26)])]
glass=mat('gl',(.03,.04,.06),.15,noise=0);lit=mat('lit',(1,.62,.25),.5,4);aw=[mat('a0',(.62,.03,.03)),white]
for s in(-1,1):
    box('sw',(s*9.5,40,.1),(5,140,.4),side,.04)
    for i in range(8):
        h=random.choice([12,15,19,23]);y=6+i*10;w=box('bld',(s*17,y,h/2),(10,9.7,h),random.choice(wall),.1)
        box('cor',(s*16.9,y,h),(10.6,10,.6),white,.08);box('shop',(s*11.98,y,2),(.1,7,3.4),glass,0)
        for k in range(7):box('aw',(s*11,y-3.5+k*1.15,4.3),(2.4,1.12,.12),aw[k%2],.02,None,(0,s*.45,0))
        for z in range(7,int(h)-1,4):
            for q in(-3,0,3):
                box('wf',(s*11.98,y+q,z),(.16,1.9,2.4),white,.03);box('wg',(s*11.9,y+q,z),(.1,1.5,2),lit if random.random()<.25 else glass,0)
W=D.worlds.new('w');S.world=W;W.use_nodes=True;N=W.node_tree;bg=next(x for x in N.nodes if x.type=='BACKGROUND')
tc=N.nodes.new('ShaderNodeTexCoord');sp=N.nodes.new('ShaderNodeSeparateXYZ');cr=N.nodes.new('ShaderNodeValToRGB')
cr.color_ramp.elements[0].color=(.95,.33,.12,1);cr.color_ramp.elements[1].color=(.22,.10,.22,1);cr.color_ramp.elements[1].position=.75
N.links.new(tc.outputs['Generated'],sp.inputs[0]);N.links.new(sp.outputs[2],cr.inputs[0]);N.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.9
def sun(rot,e,c,a):
    l=D.lights.new('sun','SUN');l.energy=e;l.color=c;l.angle=a;o=D.objects.new('sun',l);o.rotation_euler=[math.radians(q) for q in rot];S.collection.objects.link(o)
sun((52,0,-32),4.2,(1,.80,.62),.03);sun((-60,0,20),2.2,(1,.42,.22),.1)
cd=D.cameras.new('c');cam=D.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam
cd.sensor_fit='VERTICAL';cd.lens=24;cam.location=(3.4,-13.5,3.0);cam.rotation_euler=(Vector((.5,0,4.6))-cam.location).to_track_quat('-Z','Y').to_euler()
cd.dof.use_dof=True;cd.dof.focus_distance=14;cd.dof.aperture_fstop=1.2
S.render.resolution_x,S.render.resolution_y=540,960;S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
print('engines',[e.identifier for e in S.render.bl_rna.properties['engine'].enum_items])
S.render.engine=sys.argv[-2]
if S.render.engine=='CYCLES':S.cycles.samples=24;S.cycles.use_denoising=True;S.cycles.max_bounces=4
else:S.eevee.taa_render_samples=16
S.render.filepath=f'{sys.argv[-1]}/{sys.argv[-2]}.png';t=time.time();bpy.ops.render.render(write_still=True);print('render s',round(time.time()-t,1))
