// node scenes/corde-textures.mjs <dossier> : iris de la creature, pupille verticale qui se ferme (8 etats)
import fs from 'node:fs';import {createCanvas,mix,hache,TAU,alea} from '../moteur.mjs'
const o=process.argv[2];fs.mkdirSync(o,{recursive:true});const N=1536,C=N/2
for(let e=0;e<8;e++){const c=createCanvas(N,N),x=c.getContext('2d'),r=alea(9);x.fillStyle='#b9a98c';x.fillRect(0,0,N,N);
 let g=x.createRadialGradient(C,C,N*.2,C,C,N*.5);g.addColorStop(0,'#d8c9a0');g.addColorStop(.5,'#8d5a3c');g.addColorStop(1,'#2a0d0b');x.fillStyle=g;x.fillRect(0,0,N,N)
 // veines
 for(let i=0;i<90;i++){let a=r()*TAU,q=N*.49,X=C+Math.cos(a)*q,Y=C+Math.sin(a)*q;x.beginPath();x.moveTo(X,Y);for(let k=0;k<16;k++){q-=N*.013;a+=(r()-.5)*.10;x.lineTo(C+Math.cos(a)*q,C+Math.sin(a)*q)}x.strokeStyle=`rgba(120,16,14,${.25+.4*r()})`;x.lineWidth=1.5+3.5*r();x.stroke()}
 const R=N*.285;x.save();x.beginPath();x.arc(C,C,R,0,TAU);x.clip();g=x.createRadialGradient(C,C,0,C,C,R);g.addColorStop(0,'#ffe98a');g.addColorStop(.35,'#f3b21c');g.addColorStop(.72,'#c25708');g.addColorStop(.93,'#4a1504');g.addColorStop(1,'#120302');x.fillStyle=g;x.fillRect(0,0,N,N)
 for(let i=0;i<900;i++){const a=r()*TAU,p=r(),q0=R*mix(.12,.45,r()),q1=R*mix(.6,1,r());x.beginPath();x.moveTo(C+Math.cos(a)*q0,C+Math.sin(a)*q0);x.quadraticCurveTo(C+Math.cos(a+.05*(r()-.5))*(q0+q1)/2,C+Math.sin(a+.05*(r()-.5))*(q0+q1)/2,C+Math.cos(a+.03*(r()-.5))*q1,C+Math.sin(a+.03*(r()-.5))*q1);x.strokeStyle=p<.5?`rgba(255,226,120,${.10+.3*r()})`:`rgba(70,18,2,${.12+.35*r()})`;x.lineWidth=1+4*r();x.stroke()}
 x.restore();const w=mix(R*.52,R*.13,e/7),h=R*.86;x.filter='blur(5px)';x.fillStyle='#050202';x.beginPath();x.moveTo(C,C-h);x.bezierCurveTo(C+w*1.35,C-h*.35,C+w*1.35,C+h*.35,C,C+h);x.bezierCurveTo(C-w*1.35,C+h*.35,C-w*1.35,C-h*.35,C,C-h);x.fill();x.filter='none';fs.writeFileSync(`${o}/iris${e}.png`,c.encodeSync('png'))}
