from perso import *
import time
t=time.time();h=Perso('noe',sac='#1f8f8a',taille=.82,expr=('sourire','effroi'));b2=Perso('boul',peau='#f3c09c',ch='#6b3316',coif='chignon',sc='brun',style='tablier',haut='#e4615c',bas='#5a4238',ch2='#f3ede0',chapeau='toque',g=3,expr=('coin',));d=Perso('dir',peau='#e2a079',ch='#3a3540',coif='couronne',sc='noir',style='costume',haut='#2c3272',bas='#22275c',ch2='#17141c',accent='#d8322f',moust='#2a2530',lun=True,g=5);m=Perso('maire',peau='#eeb08a',ch='#e6e0d4',coif='couronne',sc='gris',style='costume',haut='#2a2338',bas='#2a2338',ch2='#120f16',accent='#c79a26',moust='#ece6da',chapeau='haut',g=6,expr=('fier',));f=Perso('dame',peau='#8d5535',ch='#1d120e',coif='carre',sc='noir',style='robe',haut='#7d4fc0',bas='#5a3590',ch2='#e8b53a',accent='#ffe9a8',g=8)
for i,(q,x) in enumerate(((h,-1.55),(b2,-.75),(d,.05),(m,.85),(f,1.65))):q.pose((x,0,0),-.25+.1*i,1,br=((.2,.1),(.1,.1)));[setattr(o,'hide_render',n!=list(q.f)[0]) for n,o in q.f.items()]
h2=Monstre();h2.pose((0,6,0),0,.75,br=((.2,.25),(.1,.2)),coude=.5,tete=(-.2,0,.2))
g=Bati();g.box(40,40,.2,mat('#b9a58c',.8,'enduit',.4,.3),(0,0,-.1));g.fin('sol')
lumiere(dict(ciel=['#ffc48a','#ffb98a','#8fa6e0','#4a6bd0'],sol=((-.6,-.7,.55),'#ffd9a0',4.2,2),halo=('#ffcf8a',.4,.5),brume=('#f0b890',12,.03,.7),contre=((.5,.9,.5),'#ff9a5a',2),amb=.8,expo=0))
cadre((0,-6.2,1.7),(0,0,1.5),40,f=4);moteur(1280,960,24,False);print('construction',round(time.time()-t,1),flush=True)
S.render.filepath=TMP+'/perso.png';t=time.time();bpy.ops.render.render(write_still=True);print('rendu',round(time.time()-t,1))
h.pose((0,0,0),.5,1,br=((0,.1),(.3,2.4)));h2.root.location=(0,60,0)
for q,x in((b2,9),(d,9),(m,9),(f,9)):q.root.location=(x,-9,0)
cadre((.3,-2.9,1.25),(0,0,.95),32,f=3);S.render.resolution_x=720;S.render.filepath=TMP+'/perso2.png';bpy.ops.render.render(write_still=True)
