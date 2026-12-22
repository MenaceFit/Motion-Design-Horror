"""Dans cette ville, plus tu as de secrets, plus ton ombre est grande. Reperes communs : textes, lumieres."""
from decor import *
from perso import *
import json,time
M=json.load(open(ICI+'/../studio/histoires/ombre/mots.json'));DU=M['duree'];m=lambda i:M['mots'][i]['debut'];FPS=24
JOUR=dict(ciel=['#d9ecff','#a9d4fa','#5fa5ee','#2f74d6'],sol=((-.55,-.62,.72),'#ffedcf',4.6,1.2),halo=('#fff3d0',.25,.5),brume=('#bfdcf5',14,.9,.75),amb=.75,expo=.1)
SOIR=dict(ciel=['#ffc182','#ffb07a','#b9a0c8','#5872c4'],sol=((-.12,.86,.5),'#ffc27a',5.2,1.),halo=('#ffb95e',.8,2.),brume=('#f2b48a',10,1.5,.85),brume_s='#ffd08a',amb=1.05,expo=.4,contre=((.3,-.8,.6),'#ffd9c0',1.5))
NUIT=dict(ciel=['#33478f','#1b2a6b','#0d1546','#070b2a'],sol=((.5,-.5,.7),'#7f9bff',.55,2),halo=('#6f8cff',.05,.0),brume=('#22306e',12,1.6,.8),amb=.7,expo=.9,etoiles=2.2)
AUBE=dict(ciel=['#ffb27a','#ff9f7d','#a58ac4','#4d5fb4'],sol=((.05,-1,.105),'#ffbe80',5.6,.7),astre=(.6,-1,.1),halo=('#ffc27a',.5,1.),brume=('#f0a588',14,.7,.7),amb=.75,expo=.35,contre=((-.6,.5,.7),'#8ea2ff',.5))
CREP=dict(ciel=['#ffa04a','#ff7430','#d23c30','#33164f'],sol=((.42,.6,.85),'#ffdcc4',2.6,4),astre=(.02,-1,.06),halo=('#ff9a40',.8,3.),brume=('#e27a45',9,2.4,.85),brume_s='#ffb062',amb=.85,expo=.55,contre=((.12,-1,.28),'#ff8436',4.5),etoiles=.5,lampes=1.6)
