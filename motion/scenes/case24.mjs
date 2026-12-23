// « La case 24 » : un seul plan-sequence 3D (blender/case24.py) qui boucle. CASE=<dossier d'images> node rendu.mjs scenes/case24.mjs sortie.mp4 24 1
import fs from 'node:fs'
import {W,H,CX,TAU,mix,borne,seg,doux,expo,cubIn,ressort,hache,legende,mot,boite,createCanvas,loadImage} from '../moteur.mjs'
export const T=33,grain=8,sansFlou=()=>true
const DOS=process.env.CASE,TR=JSON.parse(fs.readFileSync(new URL('./case-trace.json',import.meta.url))),im={},n4=f=>String(f).padStart(4,'0')
const img=async f=>{if(im[f]!==undefined)return;let k=0,p=`${DOS}/${n4(f)}.png`;while(!fs.existsSync(p)&&k<200)p=`${DOS}/${n4(Math.max(0,f-++k))}.png`;im[f]=await loadImage(p)}
export async function prepare(t){const f=Math.round(t*24);await img(0);await img(f);for(const k in im)if(k!=0&&Math.abs(k-f)>3)delete im[k]}
const PT=createCanvas(270,480),pt=PT.getContext('2d')
const lueur=(x,q,k)=>{pt.globalCompositeOperation='source-over';pt.drawImage(q,0,0,270,480);pt.globalCompositeOperation='multiply';pt.drawImage(q,0,0,270,480);x.save();x.globalCompositeOperation='screen';x.globalAlpha=k;x.filter='blur(24px)';x.drawImage(PT,-20,-20,W+40,H+40);x.restore()}
// sous-titres : [debut, fin, texte]
const ST=[[.0,1.35,'N’ouvre *jamais*|la case *24.*'],[1.45,2.7,'Elle s’ouvre|*toute seule.*'],[3.3,4.6,'Ce calendrier, tu ne|l’as *jamais acheté.*'],[5.2,6.6,'Le 20 :|c’était *ta rue.*'],[6.85,7.6,'Il était *loin.*'],[7.85,8.8,'*Moins loin.*'],[9.9,11.3,'Le 21 :|*ton jardin.*'],[11.9,13.1,'Le portail était|*fermé.*'],[14.2,15.5,'Le 22 :|*l’escalier.*'],[15.7,17.4,'Il monte|*une marche* à la fois.'],[18.5,19.4,'Le 23.'],[19.85,21.0,'C’était *toi.*'],[21.1,22.4,'*Cette nuit.*'],[23.1,24.0,'Et ce soir…'],[24.65,25.35,'*Toc. Toc. Toc.*'],[26.2,27.4,'C’est *toi.*|Maintenant.'],[28.0,29.3,'Ne te *retourne* pas.'],[30.3,32.2,'Et surtout…']]
const Y0=1500,BL='#fff4dc',RG='#ffcb45'
function sous(x,t){const s=ST.find(q=>t>=q[0]&&t<=q[1]);if(!s)return;const n=s[2].split('|').length,a=s[0]==0?1:seg(t,s[0],s[0]+.14),g=x.createLinearGradient(0,Y0-240,0,Y0+360);g.addColorStop(0,'rgba(5,3,8,0)');g.addColorStop(.45,'rgba(5,3,8,.66)');g.addColorStop(1,'rgba(5,3,8,0)');x.save();x.globalAlpha=a*(1-seg(t,s[1]-.14,s[1]));x.fillStyle=g;x.fillRect(0,Y0-240,W,600);x.restore();x.save();x.shadowColor='rgba(0,0,0,.9)';x.shadowBlur=24;x.shadowOffsetY=4;legende(x,s[0]==0?t+.8:t,s[0],s[1]+(s[0]==0?.8:0),s[2],BL,n>1?Y0:Y0+42,84,RG);x.restore()}
// feuillet d'ephemeride : la date saute a chaque case
const DATES=[[3.4,'19'],[4.75,'20'],[9.25,'21'],[13.75,'22'],[18.1,'23'],[22.9,'24']]
function date(x,t){if(t<3.4||t>31)return;let i=0;DATES.forEach(([a],k)=>{if(t>=a)i=k});const e=ressort(t-3.4,2.6,.6),s=t-DATES[i][0],u=i?borne(s/.32):1,X=W-196,Y=mix(-240,170,borne(e,0,1.2)),o=cubIn(seg(t,30.5,31)),r=i==5;x.save();x.globalAlpha=1-o;x.translate(X,Y);x.rotate(.035);const f=(n,c)=>{x.fillStyle='#f6ecd6';x.fillRect(-88,0,176,180);x.fillStyle=c;x.fillRect(-88,0,176,46);mot(x,'DÉC.',0,35,{k:32,al:'c',wg:850,c:'#fff4dc'});mot(x,n,0,156,{k:112,al:'c',wg:900,c:n=='24'?'#c81e22':'#1d1620'})}
  x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=26;x.shadowOffsetY=10;x.fillStyle='#d9cbae';x.fillRect(-88,8,176,180);x.shadowBlur=0;x.shadowOffsetY=0;f(DATES[i][1],'#b3202a')
  if(i&&u<1){x.save();x.translate(0,u*u*560);x.rotate(-u*1.1);x.globalAlpha*=1-u*u;f(DATES[i-1][1],'#b3202a');x.restore()}x.fillStyle='#8c6a2f';for(const q of[-50,50]){x.beginPath();x.arc(q,4,9,0,TAU);x.fill()}x.restore()}
export function dessine(x,t){const f=Math.round(t*24),q=im[f];x.imageSmoothingQuality='high';let sx=0,sy=0;for(const[a,k]of[[2.82,26],[24,12],[24.32,12],[24.64,14]])if(t>=a&&t<a+.45){const e=k*Math.exp(-(t-a)*9);sx+=Math.sin(t*160)*e;sy+=Math.cos(t*190)*e}
  x.fillStyle='#000';x.fillRect(0,0,W,H);const z=1+Math.max(Math.abs(sx),Math.abs(sy))/400;x.save();x.translate(CX+sx,H/2+sy);x.scale(z,z);x.drawImage(q,-CX,-H/2,W,H);x.restore()
  // raccord de boucle : la premiere image du film se pose exactement sur le petit calendrier
  const e=doux(seg(t,31.5,32.7));if(e>0&&TR[f]){const c=TR[f],X=Math.min(c[0],c[6]),Y=Math.min(c[5],c[7]);x.save();x.globalAlpha=e;x.drawImage(im[0],X,Y,Math.max(c[2],c[4])-X,Math.max(c[1],c[3])-Y);x.restore()}
  lueur(x,e>.99?im[0]:q,.30);const v=x.createRadialGradient(CX,H*.45,480,CX,H*.5,1200);v.addColorStop(0,'rgba(4,2,8,0)');v.addColorStop(1,'rgba(4,2,8,.5)');x.fillStyle=v;x.fillRect(0,0,W,H)
  date(x,t);sous(x,t)}
