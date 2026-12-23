// « Les dessins de Lou » : 3D (blender/dessins.py, 24 i/s) + dessins au crayon animes, 1080x1920.
// LOU=<dossier des images 3D> node rendu.mjs scenes/lou.mjs sortie.mp4 24 1
import fs from 'node:fs'
import {W,H,CX,PI,TAU,mix,borne,seg,doux,expo,expoIn,cubIn,ressort,hache,legende,mot,ecrit,boite,rond,voile,createCanvas,loadImage} from '../moteur.mjs'
import * as C from '../crayon.mjs';import {D,regle1,regle2,huit} from './lou-dessins.mjs'
export const T=43,grain=11,sansFlou=()=>true
const TR=JSON.parse(fs.readFileSync(new URL('./lou-trace.json',import.meta.url))),im={};let DOS=process.env.LOU
// 3D : [debut, fin] ; entre deux, des plans dessines
const VID=[[0,6.25],[10.25,14.25],[20,29.75],[33.25,38.5]]
const n4=f=>String(f).padStart(4,'0'),der=[149,713]                  // dernieres images 3D avant une plongee dans un dessin
const img=async f=>{if(im[f]!==undefined)return;let p=`${DOS}/${n4(f)}.png`,k=0;while(!fs.existsSync(p)&&k<400)p=`${DOS}/${n4(Math.max(0,f-++k))}.png`;im[f]=fs.existsSync(p)?await loadImage(p):null}
export async function prepare(t){const f=Math.round(t*24);if(VID.some(([a,b])=>t>=a-.001&&t<b-.001))await img(f);for(const d of der)if(Math.abs(f-d)<14)await img(d);for(const k in im)if(k<f-14||k>f+14)delete im[k]}
const PT=createCanvas(270,480),pt=PT.getContext('2d')
function film(x,f,k=1){const q=im[f];if(!q){x.fillStyle='#0b0d14';x.fillRect(0,0,W,H);return}x.imageSmoothingQuality='high';x.drawImage(q,0,0,W,H);pt.globalCompositeOperation='source-over';pt.drawImage(q,0,0,270,480);pt.globalCompositeOperation='multiply';pt.drawImage(q,0,0,270,480);pt.globalCompositeOperation='source-over';x.save();x.globalCompositeOperation='screen';x.globalAlpha=.42*k;x.filter='blur(26px)';x.drawImage(PT,-20,-20,W+40,H+40);x.restore()}
function vignette(x,a=.6){const g=x.createRadialGradient(CX,H*.47,420,CX,H*.5,1180);g.addColorStop(0,'rgba(5,4,12,0)');g.addColorStop(1,`rgba(5,4,12,${a})`);x.fillStyle=g;x.fillRect(0,0,W,H)}
const v2=t=>Math.floor(t*8)%4+1                                      // trait qui bout : nouveau dessin toutes les 3 images
const FE=createCanvas(C.LP,C.HP),fx=FE.getContext('2d')
const feuille=f=>{fx.setTransform(1,0,0,1,0,0);fx.globalAlpha=1;f(fx);return FE}
// cadrage plein ecran d'une feuille 1000x1500 : 1300x1950 centre, avec derive de camera
const PLEIN=[-110,-15,1300,0]                                      // x, y, largeur, rotation
const pose=(x,[a,b,L,r],al=1)=>{x.save();x.globalAlpha=al;x.translate(a+L/2,b+L*.75);x.rotate(r);x.drawImage(FE,-L/2,-L*.75,L,L*1.5);x.restore()}
const depuis=(f,i)=>{const[c,s]=[TR[f][i*2],TR[f][i*2+1]],dx=c[0]-s[0],dy=c[1]-s[1],h=Math.hypot(dx,dy),d0=Math.hypot(.14,.21),L=h/d0*.285,r=Math.atan2(dy,dx)-Math.atan2(.21,.14);return[c[0]-L/2,c[1]-L*.75,L,r]}
const mel=(a,b,u)=>a.map((q,i)=>mix(q,b[i],u))
// plan dessine : plonge depuis la feuille 3D (image f, feuille i), puis derive
function dessinPlein(x,s,D_,g,o={}){const e=o.f!=null?doux(seg(s,0,.42)):1,P=mel(PLEIN,[-110-(o.dx||0),-15-(o.dy||0),1300*(o.z||1.1),o.r||0],doux(s/D_));let[a,b,L,r]=o.f!=null?mel(depuis(o.f,o.i),P,e):P;if(o.z!==0&&e==1){a-=(L-1300)/2;b-=(L-1300)*.75;a=borne(a,W-L,0);b=borne(b,H-L*1.5,0)}
  if(e<1){film(x,o.f);x.fillStyle=`rgba(4,4,8,${.55*e})`;x.fillRect(0,0,W,H);x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=60*e}
  feuille(g);pose(x,[a,b,L,r],o.f!=null?seg(s,0,.17):1);x.shadowBlur=0;if(e<1)vignette(x,.55*(1-e))
  // la lampe torche eclaire encore la feuille
  const gr=x.createRadialGradient(CX+Math.sin(s*1.3)*60,820+Math.cos(s*1.7)*50,260,CX,900,1250),k=o.noir??1;gr.addColorStop(0,'rgba(255,236,190,.10)');gr.addColorStop(.45,'rgba(40,24,30,.10)');gr.addColorStop(1,`rgba(8,6,16,${.80*k})`);x.globalAlpha=e;x.fillStyle=gr;x.fillRect(0,0,W,H);x.globalAlpha=1}
// sous-titres : [debut, fin, texte, y]
const RG='#ff5a43',BL='#fff6e2',Y0=1470
const ST=[[.12,1.55,'Je garde *Lou,*|6 ans.'],[1.62,3.2,'Elle m’a laissé|*trois règles.*'],[3.32,4.72,'Elle les a|*dessinées.*'],[4.8,6.2,'Avec son ami|*Monsieur Long.*'],[6.75,8.0,'Garde une lampe|*allumée.*'],[8.05,8.72,'*Sinon…*'],[8.85,10.2,'La lumière|le fait *reculer.*'],[10.32,11.0,'22 h 14.'],[11.05,12.95,'*Coupure.*'],[14.5,16.35,'Compte *les dessins.*',1],[16.42,17.35,'Il y en a *sept.*',1],[17.45,18.7,'S’il y en a *huit…*',1],[18.78,19.95,'…il est *entré.*',1],[22.3,23.2,'*Sept.* Ouf.'],[24.95,26.7,'Les Morel n’ont|*pas d’enfant.*'],[27.1,28.35,'Le *huitième*|dessin…'],[28.45,30.6,'…c’est *moi.*'],[31.3,33.15,'Et sa main|*bouge.*'],[33.5,35.9,'Règle trois :|ne te *retourne pas.*']]
function sous(x,t){const s=ST.find(q=>t>=q[0]&&t<=q[1]);if(!s)return;if(s[3])return legende(x,t,s[0],s[1],s[2],'#1d1620',478,84,'#d3231c');const n=s[2].split('|').length,g=x.createLinearGradient(0,Y0-200,0,Y0+330);g.addColorStop(0,'rgba(4,3,10,0)');g.addColorStop(.45,'rgba(4,3,10,.50)');g.addColorStop(1,'rgba(4,3,10,0)');x.save();x.globalAlpha=seg(t,s[0],s[0]+.15)*(1-seg(t,s[1]-.15,s[1]));x.fillStyle=g;x.fillRect(0,Y0-200,W,530);x.restore();x.save();x.shadowColor='rgba(0,0,0,.85)';x.shadowBlur=22;x.shadowOffsetY=4;legende(x,t,s[0],s[1],s[2],BL,n>1?Y0:Y0+42,82,RG);x.restore()}
// gros chiffres au crayon pendant le comptage
const CA=createCanvas(700,700),ca=CA.getContext('2d')
function chiffre(x,n,s,X,Y,k=1){const e=ressort(s,3,.5);if(e<=0)return;ca.setTransform(1,0,0,1,0,0);ca.clearRect(0,0,700,700);C.cire(ca,700,700,y=>{C.lettres(y,String(n),350,560,430,'#160a0c',v2(s+n),{l:92});C.lettres(y,String(n),350,560,430,n==8?'#ff2a1c':'#ffd23f',v2(s+n),{l:56})},v2(s+n),.6);const L=620*k*mix(1.5,1,borne(e,0,1.3));x.save();x.globalAlpha=borne(s*14);x.drawImage(CA,X-L/2,Y-L/2,L,L);x.restore()}
// carte finale : le neuvieme dessin, le tien
function neuf(y,v,s){y.fillStyle='#5d0d18';y.fillRect(0,0,1000,1500);C.cire(y,1000,1500,z=>{const q=[[0,0],[1000,0],[1000,1500],[0,1500]];C.hachures(z,q,'#c4202b',34,40,-.35,v,{g:1});C.hachures(z,C.ovale(560,430,430,430,v),'#ff4a35',26,34,-.35,v,{g:6});C.hachures(z,[[0,1080],[1000,1040],[1000,1500],[0,1500]],'#130a14',34,30,.05,v,{g:2})},v,.45);C.monsieur(y,560,1180,1010,v,{vu:[-.35,.85],bouche:.7+.5*seg(s,.4,1.2),bg:[[-340,-890],[-185,-580]],bd:[[290,-990],[330,-560]],main:120,grain:.45});
  C.cire(y,1000,1500,z=>{C.enfantDessin(z,500,1055,1.45,v,{c:'#e8e2d2',triste:1,ch:'#a5673c'});z.fillStyle='#eaf2ff';z.fillRect(612,830,52,84);C.trait(z,[[612,830],[664,830],[664,914],[612,914],[612,830]],8,C.N,v,{droit:1});C.lettres(z,'TOI',262,770,104,'#ffe05a',v,{l:22,u:seg(s,.5,.9)});C.lettres(z,'9',215,250,210,'#ffe05a',v,{l:30,u:seg(s,.15,.45)})},v,.55)}
function choix(x,s,i,l,t1,c){const e=ressort(s-(1.25+i*.28),2.4,.55);if(e<=0)return;const Y=1370+i*150,b=1+.012*Math.sin(s*5+i*PI);x.save();x.translate(CX,Y+(1-e)*160);x.scale(b,b);x.globalAlpha=borne(e*2);x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=30;x.shadowOffsetY=10;boite(x,-430,-60,860,120,26,'#f4ecd9');x.shadowBlur=0;x.shadowOffsetY=0;boite(x,-430,-60,120,120,26,c);x.fillStyle=c;x.fillRect(-340,-60,30,120);x.restore();x.save();x.translate(CX,Y+(1-e)*160);x.scale(b,b);x.globalAlpha=borne(e*2);mot(x,l,-370,25,{k:74,al:'c',wg:900,c:'#fff6e2'});mot(x,t1,-270,20,{k:56,al:'g',wg:750,c:'#17131a'});x.restore()}
const P4=t=>{const s=(t-20)/.36-.4;return[Math.min(6,Math.max(0,Math.floor(s+.12))),s]}
export function dessine(x,t){const f=Math.round(t*24);x.fillStyle='#07070c';x.fillRect(0,0,W,H)
  if(t<6.25||(t>=10.25&&t<14.25)||(t>=20&&t<29.75)||(t>=33.25&&t<38.5)){film(x,f);vignette(x,.55)
    if(t>=20&&t<23.25){const[i,s]=P4(t),t0=i?20+(i-.12+.4)*.36:20.02;chiffre(x,i+1,t-t0,CX+230,560,.9)}
    if(t>=28.35&&t<29.49){x.save();x.beginPath();chiffre(x,8,t-28.35,830,400,.8*(1-cubIn(seg(t,29.2,29.5))));x.restore()}
    if(t>=13.25&&t<13.42){x.save();x.globalCompositeOperation='difference';x.fillStyle=f%2?'#fff':'#000';x.fillRect(0,0,W,H);x.restore()}
  }else if(t<10.25){const s=t-6.25;dessinPlein(x,s,4,y=>regle1(y,v2(t),s),{f:149,i:1,z:1.06,noir:s>1.55&&s<2.5?1.15:.8})}
  else if(t<20){const s=t-14.25;dessinPlein(x,s,5.75,y=>regle2(y,v2(t),s),{z:s>2.6?1.0:1.0,noir:.75});if(s>4.9){x.fillStyle=`rgba(5,3,8,${.5*cubIn(seg(s,4.9,5.75))})`;x.fillRect(0,0,W,H)}}
  else if(t<33.25){const s=t-29.75;dessinPlein(x,s,3.5,y=>huit(y,v2(t),s),{f:713,i:7,z:1.28,noir:1})}
  else{const s=t-38.5;dessinPlein(x,s,4.5,y=>neuf(y,v2(t),s),{z:1.03,noir:.55});if(s<.09){x.fillStyle='#000';x.fillRect(0,0,W,H)}
    const e=expo(seg(s,1.0,1.4));if(e>0){x.save();x.globalAlpha=e;x.shadowColor='rgba(0,0,0,.9)';x.shadowBlur=24;mot(x,'Tu fais quoi ?',CX,1262+(1-e)*30,{k:84,al:'c',wg:850,c:BL});x.restore()}choix(x,s,0,'A','Je cours.','#2f62c4');choix(x,s,1,'B','J’allume la lampe.','#d3231c');vignette(x,.35);const o=cubIn(seg(s,4.25,4.5));if(o){x.fillStyle=`rgba(4,3,8,${o})`;x.fillRect(0,0,W,H)}}
  sous(x,t)}

