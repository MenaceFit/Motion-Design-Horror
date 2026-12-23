// node scenes/case-textures.mjs <dossier> : illustration du calendrier et decors en papier decoupe (couches a fond transparent)
import fs from 'node:fs';import {createCanvas,loadImage,mix,hache,alea,TAU,PI,borne,mot,ecrit} from '../moteur.mjs'
const o=process.argv[2];fs.mkdirSync(o,{recursive:true})
// ---- papier : grain + tranche claire en haut a gauche, ombre en bas a droite : chaque couche parait decoupee
const GN=512,gr=createCanvas(GN,GN);{const x=gr.getContext('2d'),d=x.createImageData(GN,GN),r=alea(2);for(let i=0;i<GN*GN;i++){const v=118+20*(r()+r()-1);d.data.set([v,v,v,255],i*4)}x.putImageData(d,0,0)}
const papier=(c,f=.5)=>{const x=c.getContext('2d'),{width:w,height:h}=c;x.save();x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-atop';x.globalAlpha=f;x.filter='none';const q=x.createPattern(gr,'repeat');x.globalCompositeOperation='source-atop';x.globalAlpha=.16*f;x.fillStyle=q;x.fillRect(0,0,w,h);x.restore();return c}
const couche=(w,h,f,e=5)=>{const c=createCanvas(w,h);f(c.getContext('2d'));papier(c);if(e){const b=createCanvas(w,h),y=b.getContext('2d');y.drawImage(c,0,0);y.globalCompositeOperation='source-in';y.fillStyle='#fff4dc';y.fillRect(0,0,w,h);y.globalCompositeOperation='destination-out';y.drawImage(c,e*.7,e);const x=c.getContext('2d');x.save();x.setTransform(1,0,0,1,0,0);x.globalAlpha=.55;x.drawImage(b,0,0);x.restore()}return c}
const ecris=(n,c)=>fs.writeFileSync(`${o}/${n}.png`,c.encodeSync('png'))
const poly=(x,P,c)=>{x.fillStyle=c;x.beginPath();P.forEach((p,i)=>x[i?'lineTo':'moveTo'](p[0],p[1]));x.closePath();x.fill()}
const rect=(x,a,b,w,h,c,r=0)=>{x.fillStyle=c;x.beginPath();x.roundRect(a,b,w,h,r);x.fill()}
const rond=(x,a,b,r,c)=>{x.fillStyle=c;x.beginPath();x.arc(a,b,r,0,TAU);x.fill()}
const sapin=(x,a,b,h,c,n=5,neige='#dfe9f5')=>{rect(x,a-h*.035,b-h*.12,h*.07,h*.13,'#3a2418');for(let i=0;i<n;i++){const u=i/n,y=b-h*.1-h*.9*u*.82,w=h*.33*(1-u*.78),k=h*.30;poly(x,[[a-w,y],[a-w*.62,y-k*.18],[a,y-k*1.15],[a+w*.62,y-k*.18],[a+w,y],[a+w*.5,y+k*.07],[a,y+k*.02],[a-w*.5,y+k*.07]],c);if(neige)poly(x,[[a-w,y],[a-w*.4,y-k*.55],[a-w*.25,y-k*.35],[a,y-k*.5],[a-w*.3,y-k*.12]],neige)}}
const neigeSol=(x,w,h,y0,amp,c,g)=>{x.fillStyle=c;x.beginPath();x.moveTo(0,h);for(let i=0;i<=40;i++){const u=i/40;x.lineTo(u*w,y0+amp*(Math.sin(u*5+g)*.6+Math.sin(u*11+g*2)*.25))}x.lineTo(w,h);x.fill()}
const ciel=(x,w,h,a,b,g=1,n=70)=>{const q=x.createLinearGradient(0,0,0,h);q.addColorStop(0,a);q.addColorStop(1,b);x.fillStyle=q;x.fillRect(0,0,w,h);for(let i=0;i<n;i++)rond(x,hache(i,g)*w,hache(i,g+3)*h*.7,1+3*hache(i,g+5),'rgba(255,240,205,.8)')}
const maison=(x,a,b,w,h,mur,toit,lum=[],o={})=>{rect(x,a-w/2,b-h,w,h,mur);poly(x,[[a-w*.6,b-h],[a,b-h-w*(o.t||.55)],[a+w*.6,b-h]],toit);poly(x,[[a-w*.6,b-h],[a,b-h-w*(o.t||.55)],[a+w*.6,b-h],[a+w*.5,b-h-w*.01],[a,b-h-w*(o.t||.55)*.80],[a-w*.5,b-h-w*.01]],'#e6eef8');rect(x,a+w*.24,b-h-w*.45,w*.11,w*.28,mur);rect(x,a+w*.225,b-h-w*.47,w*.14,w*.05,'#e6eef8');for(const[u,v,L,H,al]of lum){const X=a-w/2+u*w,Y=b-h+v*h;rect(x,X-w*.012,Y-w*.012,L*w+w*.024,H*h+w*.024,'#2a1a22');rect(x,X,Y,L*w,H*h,al?'#ffcf6b':'#1b2340');rect(x,X+L*w/2-w*.006,Y,w*.012,H*h,'#2a1a22');rect(x,X,Y+H*h/2-w*.006,L*w,w*.012,'#2a1a22')}}
// ---- le visiteur : cape rouge pointue, visage de papier blanc sans bouche, deux trous
function visiteur(x,a,b,H,v=0,o={}){const k=H/1000;x.save();x.translate(a,b);x.scale(o.dir||1,1);x.rotate(o.pen||0);const j=(i,q)=>(hache(i,v,3)-.5)*q*k
 // bras longs
 if(o.bras){x.strokeStyle='#8f1420';x.lineWidth=46*k;x.lineCap='round';x.lineJoin='round';const[e,m]=o.bras;x.beginPath();x.moveTo(60*k,-600*k);x.lineTo(e[0]*k,e[1]*k);x.lineTo(m[0]*k,m[1]*k);x.stroke();x.strokeStyle='#efe6d2';x.lineWidth=11*k;const an=Math.atan2(m[1]-e[1],m[0]-e[0]);for(let i=0;i<5;i++){const t=an+(i-2)*.28;x.beginPath();x.moveTo(m[0]*k,m[1]*k);x.lineTo((m[0]+Math.cos(t)*62)*k,(m[1]+Math.sin(t)*62)*k);x.lineTo((m[0]+Math.cos(t+.25)*118)*k,(m[1]+Math.sin(t+.25)*118)*k);x.stroke()}}
 poly(x,[[-190*k+j(1,10),0],[-135*k,-380*k],[-105*k,-640*k],[-70*k,-790*k],[-10*k,-1000*k+j(2,8)],[26*k,-985*k],[72*k,-790*k],[108*k,-640*k],[140*k,-380*k],[200*k+j(3,10),0],[110*k,-22*k],[40*k,4*k],[-50*k,-20*k],[-120*k,6*k]],'#b81d2b')
 poly(x,[[20*k,-985*k],[72*k,-790*k],[108*k,-640*k],[140*k,-380*k],[200*k+j(3,10),0],[110*k,-22*k],[70*k,-420*k],[40*k,-700*k]],'#8f1420')
 for(const q of[-70,0,60])poly(x,[[q*k,-560*k],[(q*1.6-6)*k,-10*k],[(q*1.6+8)*k,-10*k]],'#8f1420')
 if(!o.dos){x.fillStyle='#4a0a12';x.beginPath();x.ellipse(2*k,-752*k,74*k,92*k,0,0,TAU);x.fill();x.fillStyle='#f4ecd9';x.beginPath();x.ellipse(4*k,-744*k,58*k,76*k,0,0,TAU);x.fill();x.fillStyle='#120608';const r=o.oeil||10;for(const s of[-1,1]){x.beginPath();x.ellipse((4+s*23+(o.vu||0)*4)*k,-756*k,r*k,r*1.25*k,0,0,TAU);x.fill()}}
 x.restore()}
const personne=(x,a,b,k,o={})=>{// de dos, pyjama bleu
 rect(x,a-92*k,b-330*k,184*k,330*k,'#38598f',70*k);rect(x,a-92*k,b-250*k,184*k,14*k,'#e9e0c8');rect(x,a-92*k,b-160*k,184*k,14*k,'#e9e0c8');rect(x,a-24*k,b-365*k,48*k,60*k,'#e3b48c');rond(x,a,b-430*k,84*k,'#4a2c1c');x.fillStyle='#4a2c1c';x.beginPath();for(let i=0;i<=22;i++){const u=-PI*1.08+i/22*PI*1.16,r=(i%2?112+10*hache(i,4):84)*k;x[i?'lineTo':'moveTo'](a+Math.cos(u)*r,b-430*k+Math.sin(u)*r)}x.closePath();x.fill();rond(x,a-84*k,b-424*k,17*k,'#e3b48c');rond(x,a+84*k,b-424*k,17*k,'#e3b48c')}
// ================= face du calendrier : 3.0 x 5.46 ; 4 colonnes, 7 rangees ; grande case 24 = colonnes 1-2, rangees 3-4
export const K=640,CL=3.0,CH=5.46,CW=.75,RH=.78
const W=CL*K,H=CH*K|0
export const CASES=(()=>{const L=[],dispo=[];for(let r=0;r<7;r++)for(let c=0;c<4;c++)if(!((r==3||r==4)&&(c==1||c==2))&&!(r==0&&c==3))dispo.push([c,r]);const fixe={20:[2,1],21:[0,2],22:[3,5],23:[1,6]};const pris=new Set(Object.values(fixe).map(String));const libre=dispo.filter(q=>!pris.has(String(q)));const r=alea(12);libre.sort(()=>0);for(let i=libre.length-1;i>0;i--){const j=r()*(i+1)|0;[libre[i],libre[j]]=[libre[j],libre[i]]}for(let n=1;n<24;n++){const[c,q]=fixe[n]||libre.shift();L.push({n,x:-CL/2+(c+.5)*CW,z:CH/2-(q+.5)*RH,w:.50,h:.60})}L.push({n:24,x:0,z:CH/2-4*RH,w:1.10,h:1.24});return L})()
const face=createCanvas(W,H);{const x=face.getContext('2d'),r=alea(5);const q=x.createLinearGradient(0,0,0,H);q.addColorStop(0,'#0e1a3f');q.addColorStop(.45,'#1d3570');q.addColorStop(.72,'#3b5c9a');q.addColorStop(1,'#cfdff0');x.fillStyle=q;x.fillRect(0,0,W,H)
 for(let i=0;i<240;i++)rond(x,r()*W,r()*H*.6,1+3.4*r(),`rgba(255,240,200,${.3+.6*r()})`)
 const lx=W*.86,ly=H*.075;for(let i=5;i>0;i--)rond(x,lx,ly,120+i*42,'rgba(255,236,190,.07)');rond(x,lx,ly,122,'#ffeec2');rond(x,lx-34,ly-18,22,'#f0d79c');rond(x,lx+36,ly+40,30,'#f0d79c')
 for(let i=0;i<9;i++)sapin(x,(i+.5)*W/9+30*(r()-.5),H*.56+20*r(),430+180*r(),'#17305a',5,null)
 neigeSol(x,W,H,H*.55,26,'#5f7fb5',1);for(const[a,w,h,l]of[[.10,300,250,1],[.31,240,200,0],[.92,290,260,1],[.70,220,190,0]])maison(x,a*W,H*.605,w,h,'#54395c','#38274a',[[.18,.3,.24,.34,l],[.58,.3,.24,.34,!l]])
 neigeSol(x,W,H,H*.60,30,'#9db7da',2.2);
 // la grande maison ; la case 24 est sa porte
 rect(x,W*.5-505,H*.385,1010,H*.36,'#7a3440');for(let j=0;j<22;j++)rect(x,W*.5-505,H*.385+j*58,1010,4,'rgba(40,10,24,.35)');poly(x,[[W*.5-640,H*.392],[W*.5,H*.215],[W*.5+640,H*.392]],'#402238');poly(x,[[W*.5-640,H*.392],[W*.5,H*.215],[W*.5+640,H*.392],[W*.5+540,H*.386],[W*.5,H*.238],[W*.5-540,H*.386]],'#eef4fb');for(let i=0;i<14;i++)poly(x,[[W*.5-600+i*92,H*.391],[W*.5-560+i*92,H*.391],[W*.5-580+i*92,H*.391+30+46*hache(i,2)]],'#eef4fb');rond(x,W*.5,H*.325,86,'#2a1624');rond(x,W*.5,H*.325,70,'#ffcf6b');rect(x,W*.5-5,H*.325-70,10,140,'#2a1624');rect(x,W*.5-70,H*.325-5,140,10,'#2a1624')
 neigeSol(x,W,H,H*.735,34,'#dbe7f5',.4);for(const[a,h]of[[.05,760],[.95,820],[.19,470],[.82,440]])sapin(x,a*W,H*.83,h,'#1f5148');neigeSol(x,W,H,H*.83,30,'#eef4fb',3);for(const[a,h]of[[.12,520],[.90,600],[.5,300]])sapin(x,a*W,H*.965,h,'#2b6b58');neigeSol(x,W,H,H*.965,16,'#ffffff',5)
 for(let i=0;i<330;i++)rond(x,r()*W,r()*H,2+6*r(),`rgba(255,255,255,${.35+.5*r()})`)
 x.strokeStyle='#e9c46a';x.lineWidth=12;x.strokeRect(26,26,W-52,H-52);x.lineWidth=4;x.strokeRect(46,46,W-92,H-92)
 papier(face,1);
 for(const c of CASES){const a=(c.x+CL/2)*K,b=(CH/2-c.z)*K,w=c.w*K,h=c.h*K;if(c.n==24){x.save();x.globalAlpha=.92;rect(x,a-w/2,b-h/2,w,h,'#2e6b54',6);x.restore();for(const[u,v,L,Q]of[[.08,.06,.38,.36],[.54,.06,.38,.36],[.08,.50,.38,.43],[.54,.50,.38,.43]]){rect(x,a-w/2+u*w,b-h/2+v*h,L*w,Q*h,'#24574490');x.strokeStyle='rgba(12,40,30,.7)';x.lineWidth=6;x.strokeRect(a-w/2+u*w,b-h/2+v*h,L*w,Q*h)}for(let i=0;i<26;i++){const t=i/26*TAU;rond(x,a+Math.cos(t)*118,b-60+Math.sin(t)*118,34,i%2?'#5fae6a':'#86c97f')}for(let i=0;i<9;i++){const t=i/9*TAU+.2;rond(x,a+Math.cos(t)*118,b-60+Math.sin(t)*118,13,'#d3231c')}mot(x,'24',a,b-60+52,{k:150,al:'c',wg:900,c:'#fff3d6'});rond(x,a+w*.42,b+h*.1,18,'#e9c46a')}
  else{x.save();x.shadowColor='rgba(8,10,30,.55)';x.shadowBlur=8;mot(x,String(c.n),a+(hache(c.n,1)-.5)*70,b+(hache(c.n,2)-.5)*90+36,{k:104,al:'c',wg:850,c:hache(c.n,5)>.6?'#ffe2a0':'#fff6e4'});x.restore()}
  x.setLineDash([13,8]);x.strokeStyle='rgba(10,14,34,.75)';x.lineWidth=4;x.strokeRect(a-w/2,b-h/2,w,h);x.setLineDash([])}
}
fs.writeFileSync(o+'/cases.json',JSON.stringify(CASES));ecris('face',face)
const kraft=createCanvas(1024,1024);{const x=kraft.getContext('2d'),r=alea(3);x.fillStyle='#b58a5c';x.fillRect(0,0,1024,1024);for(let i=0;i<5200;i++){x.strokeStyle=r()<.5?'rgba(80,48,22,.16)':'rgba(240,210,160,.16)';x.lineWidth=1+r();const a=r()*1024,b=r()*1024,t=r()*TAU;x.beginPath();x.moveTo(a,b);x.lineTo(a+Math.cos(t)*18,b+Math.sin(t)*18);x.stroke()}}ecris('kraft',kraft)
// ================= decors : couches 1000 x 1200 (0 = fond)
const L=(n,i,f,e,w=1000,h=1200)=>ecris(`c${n}_${i}`,couche(w,h,f,e))
// 20 ma rue
L(20,0,x=>{ciel(x,1000,1200,'#0c1838','#3d5c9c',2);rond(x,770,230,70,'#ffeec2')},0)
L(20,1,x=>{for(const[a,w,h,l]of[[90,260,420,1],[330,230,330,0],[560,250,460,1],[840,300,380,0]])maison(x,a,900,w,h,'#33305c','#221f42',[[.16,.2,.26,.2,l],[.58,.2,.26,.2,0],[.16,.6,.26,.2,0],[.58,.6,.26,.2,l]]);neigeSol(x,1000,1200,870,14,'#7f9bcb',1)})
L(20,2,x=>{maison(x,110,1010,400,520,'#6d3a4c','#3a2240',[[.2,.16,.24,.2,1],[.6,.16,.24,.2,0],[.2,.55,.24,.2,0]]);maison(x,930,1000,380,600,'#4a4a74','#2a2748',[[.14,.2,.24,.18,0],[.14,.6,.24,.18,1]]);neigeSol(x,1000,1200,980,20,'#b9cde8',2)})
L(20,3,x=>{rect(x,700,430,22,680,'#1b1a2c');rect(x,640,420,84,18,'#1b1a2c',8);poly(x,[[610,500],[690,500],[668,436],[632,436]],'#ffd98a');poly(x,[[600,440],[700,440],[650,400]],'#1b1a2c');neigeSol(x,1000,1200,1080,18,'#e6eff9',.5)})
L(20,4,x=>{sapin(x,40,1210,760,'#1d4a44');sapin(x,985,1215,560,'#235a4e');neigeSol(x,1000,1200,1140,16,'#ffffff',4)})
// 21 mon jardin
L(21,0,x=>ciel(x,1000,1200,'#101a3c','#46649f',7),0)
L(21,1,x=>{maison(x,500,880,760,520,'#7a3440','#402238',[[.10,.22,.2,.30,0],[.70,.22,.2,.30,1]],{t:.42});rect(x,432,640,136,240,'#2e6b54');rond(x,545,765,8,'#e9c46a');rond(x,500,700,34,'#3f9157');rond(x,500,700,18,'#2e6b54');neigeSol(x,1000,1200,865,12,'#a9c0e0',1)})
L(21,2,x=>{sapin(x,150,1000,560,'#1f5148');sapin(x,880,1010,640,'#1f5148');neigeSol(x,1000,1200,985,14,'#cfdef0',3);for(let i=0;i<7;i++){x.fillStyle='rgba(70,95,150,.75)';x.beginPath();x.ellipse(500+(i%2?22:-22)*(1+i*.12),1180-i*24,13+3*(7-i)*.4,8,0,0,TAU);x.fill()}})
L(21,3,x=>{for(let i=0;i<12;i++){if(i==5||i==6)continue;const a=i*88+16;poly(x,[[a,1200],[a,850],[a+28,810],[a+56,850],[a+56,1200]],'#e9edf6')}rect(x,0,920,430,26,'#d3dbea');rect(x,600,920,400,26,'#d3dbea');rect(x,0,1060,430,26,'#d3dbea');rect(x,600,1060,400,26,'#d3dbea')})
L(21,4,x=>{x.strokeStyle='#1a1526';x.lineCap='round';const br=(a,b,t,l,w)=>{if(w<2.5)return;const c=a+Math.cos(t)*l,d=b+Math.sin(t)*l;x.lineWidth=w;x.beginPath();x.moveTo(a,b);x.lineTo(c,d);x.stroke();br(c,d,t+.42,l*.74,w*.66);br(c,d,t-.36,l*.78,w*.66)};br(-20,330,.1,220,34);br(1020,180,PI-.25,190,28)})
// 22 mon escalier
L(22,0,x=>{x.fillStyle='#8a5a34';x.fillRect(0,0,1000,1200);for(let i=0;i<14;i++){rect(x,i*76,0,34,1200,'#7d4f2c');for(let j=0;j<11;j++)rond(x,i*76+55,j*116+(i%2)*58,9,'#d9a45c')}for(const[a,b,w,h]of[[690,150,170,210],[470,260,130,160]]){rect(x,a,b,w,h,'#e9c46a');rect(x,a+14,b+14,w-28,h-28,'#33405c');rond(x,a+w/2,b+h*.45,w*.17,'#e3b48c');poly(x,[[a+w*.25,b+h-14],[a+w*.5,b+h*.58],[a+w*.75,b+h-14]],'#a33')}},0)
L(22,1,x=>{const n=9;for(let i=0;i<n;i++){const X=60+i*105,Y=1130-i*84;rect(x,X,Y,1000,1200,i%2?'#5b3420':'#693d26');rect(x,X-12,Y-14,140,20,'#a56a3c')}})
L(22,2,x=>{const n=9;for(let i=0;i<n;i++){const X=90+i*105,Y=1130-i*84;rect(x,X,Y-190,18,196,'#e9dcc0');rect(x,X+50,Y-232,18,236,'#e9dcc0')}x.strokeStyle='#8a2a2a';x.lineWidth=34;x.lineCap='round';x.beginPath();x.moveTo(40,980);x.lineTo(1040,180);x.stroke();rect(x,20,880,50,320,'#8a2a2a',10);rond(x,45,862,40,'#a33a34')})
L(22,3,x=>{rect(x,0,1130,1000,70,'#3d2216');rect(x,0,0,1000,40,'#3d2216');rect(x,0,0,34,1200,'#3d2216');rect(x,966,0,34,1200,'#3d2216')})
// 23 ma chambre
L(23,0,x=>{x.fillStyle='#2b3f6e';x.fillRect(0,0,1000,1200);for(let i=0;i<9;i++)for(let j=0;j<10;j++){const a=i*120+(j%2)*60,b=j*120+40;poly(x,[[a,b-12],[a+4,b-4],[a+12,b],[a+4,b+4],[a,b+12],[a-4,b+4],[a-12,b],[a-4,b-4]],'#4a64a0')}rect(x,90,170,330,440,'#ece2cc');rect(x,110,190,290,400,'#0e1a3a');rond(x,300,300,54,'#ffeec2');for(let i=0;i<20;i++)rond(x,120+hache(i,1)*270,200+hache(i,2)*380,3+3*hache(i,3),'#fff');rect(x,248,190,14,400,'#ece2cc');rect(x,110,380,290,14,'#ece2cc');rect(x,70,600,370,26,'#ece2cc')},0)
L(23,1,x=>{rect(x,560,560,420,620,'#5b3420',40);rect(x,30,880,960,320,'#6e4028',20)})
L(23,2,x=>{rect(x,600,760,330,130,'#f1ead8',60);rond(x,740,770,74,'#e3b48c');rond(x,752,738,80,'#4a2c1c');rond(x,730,778,66,'#e3b48c');x.strokeStyle='#3a2018';x.lineWidth=6;for(const s of[700,752]){x.beginPath();x.arc(s,776,13,.15,PI-.15);x.stroke()}x.beginPath();x.arc(727,808,10,.2,PI-.2);x.stroke();x.fillStyle='#b8862e';x.beginPath();x.moveTo(20,1200);x.lineTo(20,930);x.bezierCurveTo(200,800,460,830,640,850);x.bezierCurveTo(800,860,930,850,985,880);x.lineTo(985,1200);x.fill();for(let i=0;i<5;i++){x.strokeStyle='#8f6420';x.lineWidth=14;x.beginPath();x.moveTo(120+i*180,880-(i==0?-20:20));x.lineTo(100+i*190,1200);x.stroke()}rect(x,560,862,420,34,'#f1ead8',16)})
L(23,3,x=>{rect(x,0,1090,190,30,'#8a5a34');rect(x,20,1110,22,100,'#8a5a34');rect(x,140,1110,22,100,'#8a5a34');rond(x,60,1060,30,'#d3231c');rect(x,96,1030,70,60,'#e9dcc0',8)})
// 24 la piece ou tu es : le meme calendrier au mur (la face, incrustee en 3D)
L(24,0,x=>{x.fillStyle='#5d3b2a';x.fillRect(0,0,1000,1200);for(let i=0;i<13;i++)rect(x,i*80,0,38,1200,'#6a4532');rect(x,0,960,1000,16,'#3a2218')},0)
L(24,1,x=>{rect(x,120,930,760,40,'#8a5a34',8);rect(x,170,960,40,260,'#6e4326');rect(x,790,960,40,260,'#6e4326');rect(x,742,820,44,112,'#f1ead8',6);poly(x,[[764,742],[784,794],[764,818],[744,794]],'#ffc24a');poly(x,[[764,766],[774,796],[764,812],[754,796]],'#fff3c8');rect(x,716,922,96,14,'#e9c46a',6)})
L(24,2,x=>{personne(x,430,1240,1.18);for(const a of[322,516])rect(x,a,960,24,240,'#8a5a34',8);for(const b of[985,1050,1115])rect(x,322,b,218,26,'#a06a3c',8)})
// visiteur : poses, 3 variantes chacune
const V={attend:{},marche:{pen:.05,bras:[[150,-430],[230,-250]]},monte:{pen:.12,bras:[[190,-560],[330,-600]]},penche:{pen:.22,bras:[[250,-520],[330,-250]],oeil:15},epaule:{dir:-1,pen:.06,bras:[[250,-560],[400,-420]],oeil:15}}
for(const k in V)for(let v=0;v<3;v++)ecris(`v_${k}${v}`,couche(1200,1200,x=>visiteur(x,600,1170,1080,v,V[k]),5))
// doigts qui tiennent la porte 24, et oeil dans la fente
ecris('oeil',couche(600,600,x=>{x.fillStyle='#120608';x.fillRect(0,0,600,600);rond(x,300,300,250,'#f4ecd9');rond(x,300,300,105,'#120608');rond(x,262,262,22,'#fff')},0))
ecris('doigts',couche(400,600,x=>{for(let i=0;i<4;i++){x.strokeStyle='#efe6d2';x.lineCap='round';x.lineJoin='round';x.lineWidth=44;x.beginPath();x.moveTo(0,130+i*105);x.lineTo(150,110+i*112);x.lineTo(250-10*Math.abs(i-1.5),140+i*112);x.stroke()}},6))
