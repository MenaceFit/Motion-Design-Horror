// Bibliotheque 3D : matieres, visages, personnages cubes, batiments, monstres, ciel, lumiere.
import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export {T};
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,u)=>a+(b-a)*u,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const outC=u=>1-Math.pow(1-cl(u),3),inC=u=>Math.pow(cl(u),3);
export const back=u=>{u=cl(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
export const noise=(t,s=0)=>Math.sin(t*1.7+s)*.5+Math.sin(t*2.9+s*2.3)*.3+Math.sin(t*5.3+s*4.1)*.2;
const cv=(w,h=w)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};
export const texOf=(c,rep,srgb=true)=>{const t=new T.CanvasTexture(c);t.colorSpace=srgb?T.SRGBColorSpace:T.NoColorSpace;t.anisotropy=2;if(rep){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(...rep)}return t};
// ---------- textures procedurales : couleur + relief ----------
const TX={};
export function tex(kind,rep=[1,1]){
  if(!TX[kind]){
    const[c,x]=cv(512),[b,y]=cv(512),r=rng(kind.length*77+kind.charCodeAt(0));
    const spk=(n,a,s=3)=>{for(let i=0;i<n;i++){const v=r()<.5?0:255;x.fillStyle=`rgba(${v},${v},${v},${a*r()})`;x.fillRect(r()*512,r()*512,1+r()*s,1+r()*s)}};
    x.fillStyle='#fff';x.fillRect(0,0,512,512);y.fillStyle='#888';y.fillRect(0,0,512,512);
    if(kind=='grain'){for(let i=0;i<90;i++){const g=x.createRadialGradient(0,0,0,0,0,90);const px=r()*512,py=r()*512,k=r()<.5?0:255;x.save();x.translate(px,py);g.addColorStop(0,`rgba(${k},${k},${k},.022)`);g.addColorStop(1,`rgba(${k},${k},${k},0)`);x.fillStyle=g;x.fillRect(-90,-90,180,180);x.restore()}spk(9000,.05,2)}
    if(kind=='paves'){x.fillStyle='#5b5450';x.fillRect(0,0,512,512);y.fillStyle='#000';y.fillRect(0,0,512,512);
      for(let j=0;j<8;j++)for(let i=-1;i<8;i++){const px=i*64+(j%2)*32,py=j*64,l=165+r()*75,w=56+r()*4,h=54+r()*5;
        for(const o of[0,512]){x.fillStyle=`rgb(${l},${l*.97},${l*.92})`;x.beginPath();x.roundRect(px+4+o,py+4,w,h,17);x.fill();
        const g=y.createRadialGradient(px+30+o,py+28,6,px+32+o,py+32,38);g.addColorStop(0,'#fff');g.addColorStop(.75,'#bbb');g.addColorStop(1,'#333');y.fillStyle=g;y.beginPath();y.roundRect(px+4+o,py+4,w,h,17);y.fill()}}spk(14000,.16)}
    if(kind=='tuiles'||kind=='briques'){const n=kind=='tuiles'?10:12,m=kind=='tuiles'?8:5,h=512/n,w=512/m;x.fillStyle='#777';x.fillRect(0,0,512,512);y.fillStyle='#111';y.fillRect(0,0,512,512);
      for(let j=0;j<n;j++)for(let i=-1;i<=m;i++){const l=185+r()*70,px=(i+(j%2)*.5)*w,py=j*h;x.fillStyle=`rgb(${l},${l},${l})`;x.beginPath();kind=='tuiles'?x.roundRect(px+2,py-6,w-4,h+3,[0,0,w/2.4,w/2.4]):x.roundRect(px+2,py+2,w-4,h-4,3);x.fill();
        const g=y.createLinearGradient(0,py,0,py+h);g.addColorStop(0,'#555');g.addColorStop(1,'#fff');y.fillStyle=kind=='tuiles'?g:'#ccc';y.beginPath();kind=='tuiles'?y.roundRect(px+2,py-6,w-4,h+3,[0,0,w/2.4,w/2.4]):y.roundRect(px+3,py+3,w-6,h-6,3);y.fill()}spk(9000,.12)}
    if(kind=='bois'){for(let i=0;i<8;i++){const l=195+r()*55;x.fillStyle=`rgb(${l},${l},${l})`;x.fillRect(i*64,0,64,512);y.fillStyle='#999';y.fillRect(i*64+2,0,60,512);x.fillStyle='rgba(0,0,0,.55)';x.fillRect(i*64,0,3,512);
      for(let k=0;k<26;k++){x.strokeStyle=`rgba(0,0,0,${.05+r()*.13})`;x.lineWidth=1+r()*2;x.beginPath();let px=i*64+5+r()*54;x.moveTo(px,0);for(let q=0;q<=512;q+=64)x.lineTo(px+Math.sin(q*.02+k)*4,q);x.stroke()}}}
    if(kind=='enduit'){for(let i=0;i<500;i++){const k=r()<.55?90:255;x.fillStyle=`rgba(${k},${k},${k},${r()*.1})`;x.beginPath();x.ellipse(r()*512,r()*512,5+r()*34,3+r()*14,r()*3,0,7);x.fill();y.fillStyle=`rgba(${r()<.5?0:255},0,0,.1)`;const q=r()<.5?0:255;y.fillStyle=`rgba(${q},${q},${q},.09)`;y.beginPath();y.ellipse(r()*512,r()*512,8+r()*30,3+r()*8,r()*3,0,7);y.fill()}spk(9000,.1)}
    if(kind=='asphalte'){spk(42000,.2,3);}
    if(kind=='maille'){for(let j=0;j<32;j++)for(let i=0;i<32;i++){const px=i*16,py=j*16;x.strokeStyle='rgba(0,0,0,.26)';x.lineWidth=3;x.beginPath();x.moveTo(px,py);x.lineTo(px+8,py+11);x.lineTo(px+16,py);x.stroke();y.strokeStyle='#eee';y.lineWidth=6;y.beginPath();y.moveTo(px,py+6);y.lineTo(px+8,py+17);y.lineTo(px+16,py+6);y.stroke()}}
    if(kind=='herbe'){for(let i=0;i<9000;i++){const l=r()<.5?0:255;x.strokeStyle=`rgba(${l},${l},${l*.6},${r()*.16})`;const a=r()*512,b2=r()*512;x.beginPath();x.moveTo(a,b2);x.lineTo(a+r()*8-4,b2-6-r()*9);x.stroke()}}
    TX[kind]=[c,b];
  }
  return{map:texOf(TX[kind][0],rep),bumpMap:kind=='grain'||kind=='herbe'||kind=='asphalte'?null:texOf(TX[kind][1],rep,false)};
}
const MC={};
export function mat(color,o={}){const k=color+JSON.stringify(o);if(MC[k])return MC[k];const{t='grain',rep=[1,1],b=2,r=.62,m=0,e,ei=1,env=.55}=o;const x=tex(t,rep);
  const M=new T.MeshStandardMaterial({color,roughness:r,metalness:m,map:x.map,envMapIntensity:env});if(x.bumpMap){M.bumpMap=x.bumpMap;M.bumpScale=b}if(e){M.emissive=new T.Color(e);M.emissiveIntensity=ei}return MC[k]=M}
export const lum=(c,i=1)=>{const m=new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i)});return m};
const GC={};
export function box(w,h,d,m,x=0,y=0,z=0,r=.07){r=Math.min(r,w/2.05,h/2.05,d/2.05);const k=[w,h,d,r].map(v=>v.toFixed(3)).join();const g=GC[k]||=r<.012?new T.BoxGeometry(w,h,d):new RoundedBoxGeometry(w,h,d,3,r);const q=new T.Mesh(g,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;return q}
export function mesh(g,m,x=0,y=0,z=0){const q=new T.Mesh(g,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;return q}
export const cyl=(a,b,h,m,x=0,y=0,z=0,s=20)=>mesh(GC['c'+[a,b,h,s]]||=new T.CylinderGeometry(a,b,h,s),m,x,y,z);
export const sph=(r,m,x=0,y=0,z=0,s=20)=>mesh(GC['s'+[r,s]]||=new T.SphereGeometry(r,s,Math.ceil(s*.7)),m,x,y,z);
export const grp=(...a)=>{const g=new T.Group();a.flat(9).forEach(o=>o&&g.add(o));return g};
export const at=(o,x=0,y=0,z=0,ry=0,s=1)=>{o.position.set(x,y,z);o.rotation.y=ry;o.scale.multiplyScalar(s);return o};
// fusionne un decor statique par matiere : divise fortement le nombre d'appels de dessin
export function bake(g){g.updateMatrixWorld(true);const inv=g.matrixWorld.clone().invert(),by=new Map(),out=new T.Group();
  g.traverse(o=>{if(!o.isMesh)return;const k=o.material.uuid+o.castShadow+o.receiveShadow;let q=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();for(const n of Object.keys(q.attributes))if(!['position','normal','uv'].includes(n))q.deleteAttribute(n);q.applyMatrix4(inv.clone().multiply(o.matrixWorld));(by.get(k)||by.set(k,{o,l:[]}).get(k)).l.push(q)});
  for(const{o,l}of by.values()){const m=new T.Mesh(mergeGeometries(l),o.material);m.castShadow=o.castShadow;m.receiveShadow=o.receiveShadow;out.add(m)}
  out.position.copy(g.position);out.rotation.copy(g.rotation);out.scale.copy(g.scale);return out}
export function panneau(txt,w,h,o={}){const{bg='#2b2b33',fg='#fff',font='Outfit',px=.62,bord,e=0}=o;const[c,x]=cv(1024,Math.round(1024*h/w));if(bg){x.fillStyle=bg;x.fillRect(0,0,c.width,c.height)}if(bord){x.strokeStyle=bord;x.lineWidth=22;x.strokeRect(16,16,c.width-32,c.height-32)}
  let s=c.height*px;x.font=`800 ${s}px ${font}`;const tw=x.measureText(txt).width;if(tw>880){s*=880/tw;x.font=`800 ${s}px ${font}`}x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';x.fillText(txt,c.width/2,c.height/2+s*.05);
  const t=texOf(c);const m=new T.MeshStandardMaterial({map:t,roughness:.6,transparent:!bg});if(e){m.emissive=new T.Color('#fff');m.emissiveMap=t;m.emissiveIntensity=e}const q=new T.Mesh(new T.PlaneGeometry(w,h),m);q.receiveShadow=true;return q}
// ---------- visages dessines ----------
const FC={};
export function visage(e,o){const key=[e,o.style,o.brow,o.iris,o.rides].join();if(FC[key])return FC[key];const[c,x]=cv(512);x.lineCap=x.lineJoin='round';const K='#2a1712';
  const E={neutre:{},sourire:{m:'smile'},coin:{m:'smirk',b:-.18,l:.75},inquiet:{b:.32,m:'wave'},effroi:{b:.42,m:'o',w:1},cri:{b:.45,m:'cri',w:1},colere:{b:-.45,m:'flat'},triste:{b:.4,m:'sad',l:.8},larmes:{b:.45,m:'sad',tear:1},fatigue:{l:.45,m:'flat'},joie:{m:'grin',happy:1},vide:{m:'flat',dead:1,b:.1},clin:{shut:1},dort:{shut:1,m:'smile'},tendre:{b:.3,m:'smile',l:.8},pleure:{b:.45,m:'cri',shut:1,tear:1}}[e];
  const{b=0,m='flat',w=0,l=1,tear,happy,dead,shut}=E,mg=o.style=='manga';
  for(const s of[-1,1]){const ex=256+s*(mg?104:96),ey=mg?250:246;x.save();x.translate(ex,ey);
    if(shut||happy){x.strokeStyle=K;x.lineWidth=mg?15:14;x.beginPath();happy?x.arc(0,14,36,Math.PI*1.12,Math.PI*1.88):x.arc(0,-12,36,.35,Math.PI-.35);x.stroke()}
    else if(mg){const W=w?54:48,H=(w?66:58)*l;x.beginPath();x.ellipse(0,0,W,H,0,0,7);x.fillStyle='#fff';x.fill();x.save();x.clip();const R=w?23:39;const g=x.createLinearGradient(0,-R,0,R);g.addColorStop(0,dead?'#6d7480':'#1b1410');g.addColorStop(1,dead?'#aab':o.iris||'#5a7bb8');x.fillStyle=g;x.beginPath();x.ellipse(-s*4,4,R*.92,R*1.18,0,0,7);x.fill();x.fillStyle=dead?'#4b515c':'#0c0908';x.beginPath();x.ellipse(-s*4,4,R*.45,R*.6,0,0,7);x.fill();if(!dead){x.fillStyle='#fff';x.beginPath();x.arc(-s*4-R*.35,-R*.45,R*.32,0,7);x.arc(-s*4+R*.35,R*.5,R*.16,0,7);x.fill()}x.fillStyle='rgba(20,10,30,.28)';x.fillRect(-60,-H-4,120,H*.45);x.restore();
      x.strokeStyle=K;x.lineWidth=15;x.beginPath();x.ellipse(0,0,W,H,0,Math.PI*1.08,Math.PI*1.92);x.stroke();x.lineWidth=5;x.beginPath();x.ellipse(0,0,W,H,0,.25*Math.PI,.75*Math.PI);x.stroke();x.lineWidth=11;x.beginPath();x.moveTo(s*W*.9,-H*.35);x.lineTo(s*(W+17),-H*.5);x.stroke()}
    else if(w){x.fillStyle='#fff';x.strokeStyle=K;x.lineWidth=9;x.beginPath();x.arc(0,0,55,0,7);x.fill();x.stroke();x.fillStyle=K;x.beginPath();x.arc(0,2,14,0,7);x.fill()}
    else{x.fillStyle=K;x.beginPath();x.ellipse(0,0,24,42*l,0,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(-7,-15*l,8,0,7);x.fill()}
    x.strokeStyle=o.brow||K;x.lineWidth=mg?15:17;x.beginPath();const by=(mg?-86:-82)-(w?18:0);x.moveTo(-36,by+s*b*-36*-1*-1);x.lineTo(36,by-s*b*-36*-1);x.stroke();
    if(tear){x.fillStyle='rgba(120,205,255,.92)';x.beginPath();x.ellipse(s*10,78,13,24,0,0,7);x.fill();x.fillRect(s*10-7,50,14,34);x.fillStyle='#fff';x.beginPath();x.arc(s*10-4,84,4,0,7);x.fill()}
    if(o.rides){x.strokeStyle='rgba(90,45,25,.4)';x.lineWidth=5;x.beginPath();x.moveTo(s*48,28);x.lineTo(s*72,36);x.moveTo(s*48,8);x.lineTo(s*74,4);x.stroke()}
    x.restore();
    if(m=='smile'||m=='grin'||happy){x.fillStyle='rgba(255,90,80,.2)';x.beginPath();x.ellipse(256+s*170,325,36,22,0,0,7);x.fill()}}
  x.strokeStyle=K;x.lineWidth=11;x.translate(256,382);x.beginPath();
  if(m=='flat'){x.moveTo(-26,0);x.lineTo(26,0);x.stroke()}
  if(m=='smile'){x.arc(0,-34,48,.55,Math.PI-.55);x.stroke()}
  if(m=='smirk'){x.moveTo(-34,8);x.quadraticCurveTo(14,14,46,-20);x.stroke()}
  if(m=='sad'){x.arc(0,46,44,Math.PI+.65,-.65);x.stroke()}
  if(m=='wave'){x.moveTo(-42,4);x.quadraticCurveTo(-24,-16,-4,2);x.quadraticCurveTo(18,20,42,-2);x.stroke()}
  if(m=='o'){x.fillStyle='#4a1614';x.ellipse(0,6,21,29,0,0,7);x.fill();x.stroke()}
  if(m=='cri'){x.fillStyle='#4a1614';x.ellipse(0,14,46,52,0,0,7);x.fill();x.stroke();x.fillStyle='#e0605a';x.beginPath();x.ellipse(0,42,28,18,0,0,7);x.fill()}
  if(m=='grin'){x.fillStyle='#4a1614';x.moveTo(-58,-20);x.lineTo(58,-20);x.quadraticCurveTo(48,48,0,48);x.quadraticCurveTo(-48,48,-58,-20);x.fill();x.stroke();x.fillStyle='#fff';x.fillRect(-46,-14,92,15)}
  const t=texOf(c);return FC[key]=new T.MeshStandardMaterial({map:t,transparent:true,roughness:.7,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2})}
// ---------- personnage cube ----------
export function perso(o){const{peau='#f0b48c',cheveux='#3b2418',coiffe='meches',haut='#7b8f2a',style='hoodie',bas='#39415c',chauss='#c4572b',taille=1,tete=1,graine=3,accent='#fff'}=o;const r=rng(graine),knit=style=='pull';
  const mS=mat(peau,{r:.55}),mT=knit?mat(haut,{t:'maille',rep:[2,2],b:3,r:.9}):mat(haut),mP=mat(bas),mC=mat(chauss,{r:.4}),mH=mat(cheveux,{r:.38,env:.9}),mA=mat(accent),noir=mat('#1d1a20',{r:.4});
  const root=new T.Group(),corps=new T.Group();root.add(corps);const torse=grp(box(2,2,1,mT,0,0,0,.1));torse.position.y=3;corps.add(torse);
  const hipL=new T.Group(),hipR=new T.Group(),shL=new T.Group(),shR=new T.Group(),cou=new T.Group();
  for(const[h,s]of[[hipL,1],[hipR,-1]]){h.position.set(s*.5,2,0);h.add(box(.97,1.75,.97,mP,0,-.86,0,.09),box(1.02,.36,1.22,mC,0,-1.8,.08,.12),box(1.05,.1,1.27,mA,0,-1.95,.08,.04));corps.add(h)}
  for(const[h,s]of[[shL,1],[shR,-1]]){h.position.set(s*1.52,3.8,0);h.add(box(.96,1.55,.96,mT,0,-.55,0,.11),box(1.02,.2,1.02,knit?mT:mat(new T.Color(haut).multiplyScalar(.78).getStyle()),0,-1.28,0,.06),box(.88,.5,.88,mS,0,-1.6,0,.13));corps.add(h)}
  cou.position.y=4.02;corps.add(cou);const tt=new T.Group();tt.scale.setScalar(tete);cou.add(tt);tt.add(box(1.36,1.26,1.24,mS,0,.66,0,.24));
  const fo={style:o.visage||'simple',brow:o.sourcils||cheveux,iris:o.iris,rides:o.rides};const face=new T.Mesh(GC.face||=new T.PlaneGeometry(1.22,1.22),visage('neutre',fo));face.position.set(0,.64,.632);tt.add(face);
  const F=.505;
  if(style=='hoodie')torse.add(box(1.25,.62,.12,mat(new T.Color(haut).multiplyScalar(.86).getStyle()),0,-.5,F,.06),box(1.5,.42,1.18,mT,0,1.02,-.08,.18),box(.07,.55,.07,mA,-.22,.62,F+.03,.03),box(.07,.42,.07,mA,.22,.68,F+.03,.03),box(2.03,.18,1.04,mat(new T.Color(haut).multiplyScalar(.78).getStyle()),0,-.92,0,.05));
  if(style=='pull')torse.add(box(1.2,.34,1.08,mT,0,1.04,0,.14),box(2.04,.2,1.05,mT,0,-.9,0,.08));
  if(style=='costume'){torse.add(box(.62,1.5,.04,mat('#f6f3ea'),0,.25,F,.01),box(.2,1.1,.05,mat(accent),0,.3,F+.03,.02),box(.3,.2,.08,mat(accent),0,.86,F+.04,.04));for(const s of[-1,1]){const q=box(.32,1.35,.07,mat(new T.Color(haut).multiplyScalar(1.35).getStyle()),s*.42,.35,F+.02,.02);q.rotation.z=s*-.22;torse.add(q);torse.add(sph(.06,mat('#e8c25a',{r:.3,m:.6}),s*.0+.14,-.55-s*.17,F+.04,10))}torse.add(box(.34,.2,.05,mA,.62,.5,F+.03,.02))}
  if(style=='tablier'){torse.add(box(1.5,1.35,.07,mat('#fbf6ea'),0,-.28,F+.01,.03),box(1.55,1.1,.08,mat('#fbf6ea'),0,-1.4,F+.05,.04),box(.7,.4,.05,mat('#ece2cc'),0,-.45,F+.06,.03),box(.2,.75,.06,mat('#fbf6ea'),.5,.68,F,.02),box(.2,.75,.06,mat('#fbf6ea'),-.5,.68,F,.02),box(2.05,.14,1.05,mat('#ece2cc'),0,-.12,0,.03))}
  if(style=='manteau'){torse.add(box(2.12,1.5,1.12,mT,0,-1.35,0,.12),box(.06,3.1,.03,noir,0,-.6,.57,.01),box(1.5,.36,1.2,mat(accent,{t:'maille',rep:[2,.6],b:3,r:.9}),0,.98,.02,.17));const f=box(.4,1.25,.16,mat(accent,{t:'maille',rep:[.6,2],b:3,r:.9}),.45,.35,.6,.07);f.rotation.z=.1;torse.add(f);for(let i=0;i<4;i++)torse.add(sph(.08,mat('#d8b25a',{r:.3,m:.5}),-.24,.45-i*.6,.6,10))}
  if(style=='robe')torse.add(box(2.16,1.55,1.3,mT,0,-1.35,0,.16),box(1.1,.24,1.08,mat('#fff8ea'),0,.94,0,.1),box(2.05,.18,1.06,mA,0,-.55,0,.05));
  // cheveux : volumes arrondis superposes
  const H=new T.Group();tt.add(H);
  if(coiffe!='chauve'){H.add(box(1.46,.5,1.36,mH,0,1.16,-.04,.22),box(1.46,.95,.42,mH,0,.82,-.5,.2));
    if(coiffe=='meches')for(let i=0;i<26;i++){const a=r()*6.28,d=.2+r()*.5,q=box(.34+r()*.2,.26+r()*.18,.34+r()*.2,mH,Math.cos(a)*d,1.36+r()*.12-d*.12,Math.sin(a)*d*.9,.11);q.rotation.set(r()-.5,r()*3,r()-.5);H.add(q)}
    if(coiffe=='meches')for(let i=0;i<6;i++){const q=box(.3,.34+r()*.14,.2,mH,-.56+i*.225,1.12-r()*.06,.62,.09);q.rotation.z=(r()-.5)*.6;H.add(q)}
    if(coiffe=='epis'||coiffe=='bonnet'){const n=coiffe=='epis'?40:0;for(let i=0;i<n;i++){const a=i*2.4,d=Math.sqrt(i/n)*.72,L=.55+r()*.4,q=mesh(GC.ep||=new T.ConeGeometry(.2,1,5),mH);q.scale.set(1.1,L,1.1);const nx=Math.cos(a)*d,nz=Math.sin(a)*d*.9-.05;q.position.set(nx*1.05,1.3+.1*(1-d),nz);q.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),new T.Vector3(nx*1.5+(r()-.5)*.5,.75,nz*1.3+(r()-.5)*.4).normalize());H.add(q)}
      for(let i=0;i<7;i++){const q=mesh(GC.fr||=new T.ConeGeometry(.17,1,4),mH,-.6+i*.2,1.0,.62);q.scale.set(1,.5+r()*.25,.7);q.rotation.set(-.12,r(),Math.PI+(r()-.5)*.6);H.add(q)}
      for(const s of[-1,1])for(let i=0;i<3;i++){const q=mesh(GC.fr,mH,s*.71,.78,.32-i*.3);q.scale.set(.9,.65,.9);q.rotation.z=Math.PI+s*.12;H.add(q)}}
    if(coiffe=='chignon'){H.add(sph(.42,mH,0,1.62,-.3),box(1.44,.3,.24,mH,0,1.14,.56,.11));for(const s of[-1,1])H.add(box(.2,.75,.5,mH,s*.7,.82,.1,.09))}
    if(coiffe=='carre'){for(const s of[-1,1])H.add(box(.24,1.25,1.16,mH,s*.72,.58,-.06,.11));H.add(box(1.44,.36,.24,mH,0,1.1,.58,.11),box(1.5,1.3,.4,mH,0,.55,-.52,.18))}
    if(coiffe=='couronne'){H.children[0].scale.set(1.02,.55,1);H.children[0].position.y=.95;for(const s of[-1,1])H.add(box(.2,.55,.9,mH,s*.71,.72,-.1,.1));H.children[0].visible=false}}
  if(o.moustache)tt.add(box(.36,.17,.14,mH,-.17,.4,.66,.07),box(.36,.17,.14,mH,.17,.4,.66,.07));
  if(o.barbe)tt.add(box(1.1,.42,.3,mH,0,.1,.56,.14),box(.7,.3,.26,mH,0,-.12,.55,.12));
  if(o.lunettes)for(const s of[-1,1]){const q=mesh(GC.lu||=new T.TorusGeometry(.2,.035,8,24),noir,s*.24,.66,.69);tt.add(q)}
  if(o.chapeau=='haut')tt.add(cyl(.98,.98,.09,noir,0,1.36,0,30),cyl(.62,.66,.95,noir,0,1.82,0,30),cyl(.675,.675,.16,mat(accent),0,1.46,0,30));
  if(o.chapeau=='toque'){tt.add(cyl(.66,.6,.5,mat('#fffdf6'),0,1.55,0,24));for(let i=0;i<7;i++)tt.add(sph(.34,mat('#fffdf6'),Math.cos(i*.9)*.42,1.92+(i%2)*.06,Math.sin(i*.9)*.42,14))}
  if(o.chapeau=='bonnet'){const b=mat(o.coulBonnet||'#2c6bc9',{t:'maille',rep:[3,1],b:3,r:.95});tt.add(box(1.54,.34,1.44,b,0,1.2,-.02,.15),box(1.42,.56,1.32,b,0,1.5,-.02,.26),sph(.25,mat('#f4efe2',{t:'maille',rep:[3,3],b:4,r:1}),0,1.93,0))}
  const s=.4*taille;root.scale.setScalar(s);if(o.enfant){for(const h of[hipL,hipR])h.scale.y=.8;corps.position.y=-.4;tt.scale.setScalar(tete*1.22)}
  const cy0=corps.position.y;
  root.traverse(q=>{if(q.isMesh&&q!==face)q.castShadow=true});
  const P={root,corps,torse,cou,tt,shL,shR,hipL,hipR,face,fo,ph:graine*1.7,h:(4+1.4*tete)*s};
  P.mine=e=>{face.material=visage(e,fo)};
  P.pose=(t,p={})=>{const{pas=0,amp=1,br=[0,0],bz=[.05,.05],y=0,x=0,z=0,pen=0,mine,jambes,reg=1,fige}=p;const q=fige?0:1,b=Math.sin(t*2.1+P.ph)*q;
    const w=pas?Math.sin(pas):0;hipL.rotation.x=jambes?jambes[0]:w*.62*amp;hipR.rotation.x=jambes?jambes[1]:-w*.62*amp;
    shL.rotation.set(br[0]-w*.55*amp+b*.02,0,bz[0]+b*.012);shR.rotation.set(br[1]+w*.55*amp-b*.02,0,-bz[1]-b*.012);
    corps.position.y=cy0+(pas?Math.abs(Math.cos(pas))*.12*amp:0);corps.rotation.x=pen;torse.scale.y=1+b*.012;
    cou.rotation.set(x+noise(t*.7,P.ph)*.035*reg*q,y+noise(t*.55,P.ph+9)*.09*reg*q,z+(pas?Math.sin(pas-.4)*.03:0));
    if(mine){const k=(t+P.ph)%3.3;P.mine(k<.11&&!fige&&!['joie','dort','pleure','vide'].includes(mine)?'clin':mine)}};
  P.pose(0);return P}
// caster invisible : seule son ombre existe
const INV=new T.MeshBasicMaterial({colorWrite:false,depthWrite:false});
export function ombreSeule(P){const g=P.root.clone(true);g.traverse(o=>{if(o.isMesh){o.material=INV;o.castShadow=true;o.receiveShadow=false}});P.root.traverse(o=>{if(o.isMesh)o.receiveShadow=false});return g}
export const rendreInvisible=g=>{g.traverse(o=>{if(o.isMesh){o.material=INV;o.receiveShadow=false}});return g};
// ---------- decors ----------
export const VITRE=mat('#ffd58a',{r:.25,e:'#ffb84d',ei:0}),VITRE2=mat('#7ea6c4',{r:.12,env:1.6});
const fen=(w,h,cadre,lit)=>grp(box(w+.22,h+.22,.14,cadre,0,0,0,.04),box(w,h,.1,lit?VITRE:VITRE2,0,0,.05,.01),box(.07,h,.05,cadre,0,0,.11,.01),box(w,.07,.05,cadre,0,.1,.11,.01),box(w+.4,.12,.3,cadre,0,-h/2-.12,.1,.04));
function auvent(w,c1){const g=new T.Group(),n=Math.round(w/.5);for(let i=0;i<n;i++){const m=mat(i%2?c1:'#fff6e6'),q=box(w/n,.07,1.3,m,-w/2+(i+.5)*w/n,0,.6,.02);g.add(q);const c=mesh(GC.av||=new T.CylinderGeometry(.5,.5,.07,14,1,false,0,Math.PI),m,-w/2+(i+.5)*w/n,-.02,1.23);c.rotation.set(Math.PI/2,Math.PI/2,0);c.scale.set(.5,1,w/n);g.add(c)}g.rotation.x=.42;return g}
export function immeuble(o){const{w=5,h=8,d=5,mur='#e07a4f',cadre='#fff3dc',etages=2,enseigne,cs='#c0392b',porte='#6b3b2a',graine=1,t='grain',cre=.5}=o,r=rng(graine);const M=mat(mur,{t,rep:t=='briques'?[2.4,3.6]:[1,1],b:2}),C=mat(cadre);const g=grp(box(w,h,d,M,0,h/2,0,.12),box(w+.4,.35,d+.4,C,0,h+.05,0,.1),box(w+.15,.2,d+.15,C,0,h-.45,0,.06),box(w+.1,.45,d+.1,mat('#8d8176'),0,.22,0,.06));
  const n=Math.max(2,Math.round(w/1.75)),e0=enseigne?3.6:2.2,dh=(h-e0-.6)/etages;for(let j=0;j<etages;j++)for(let i=0;i<n;i++){const f=fen(.85,1.15,C,r()<.55);f.position.set(-w/2+(i+.5)*w/n,e0+(j+.5)*dh,d/2+.03);g.add(f);if(r()<.4){g.add(box(1,.24,.3,mat('#8b5a3c'),f.position.x,f.position.y-.85,d/2+.3,.05));for(let k=0;k<4;k++)g.add(sph(.15,mat(['#ff5d73','#ffd23f','#ff8fab','#58b368'][k]),f.position.x-.36+k*.24,f.position.y-.66,d/2+.32,8))}}
  if(enseigne){g.add(box(w-.5,.75,.2,mat(cs),0,3.05,d/2+.1,.07));const p=panneau(enseigne,w-.8,.6,{bg:cs,px:.72});p.position.set(0,3.05,d/2+.215);g.add(p);const a=auvent(w-.4,cs);a.position.set(0,2.62,d/2+.05);g.add(a);g.add(box(w*.5,1.5,.12,C,-w*.17,1.3,d/2+.03,.05),box(w*.5-.2,1.3,.12,VITRE,-w*.17,1.3,d/2+.06,.02));g.add(box(1,2.1,.14,mat(porte),w*.32,1.05,d/2+.04,.05),box(.7,1,.1,VITRE2,w*.32,1.4,d/2+.1,.02))}
  else{g.add(box(1.25,2.3,.16,C,0,1.1,d/2+.02,.05),box(1,2.1,.14,mat(porte),0,1.05,d/2+.08,.05),sph(.07,mat('#e8c25a',{r:.3,m:.6}),.35,1.05,d/2+.2,8))}
  return g}
export function lampadaire(m='#2f3640',ampoule){const M=mat(m,{r:.4});return grp(cyl(.2,.28,.4,M,0,.2),cyl(.07,.09,3.6,M,0,2),box(.1,.1,.8,M,0,3.75,.3,.03),cyl(.3,.12,.22,M,0,3.72,.68,12),sph(.2,ampoule||VITRE,0,3.56,.68,14))}
export function arbre(c='#5fae4a',s=1,graine=1){const r=rng(graine*31),g=grp(cyl(.14,.24,1.7,mat('#7a5236'),0,.85));for(let i=0;i<9;i++){const q=mesh(GC.fe||=new T.IcosahedronGeometry(.85,2),mat(new T.Color(c).multiplyScalar(.82+r()*.32).getStyle(),{r:.85}),(r()-.5)*1.5,2+r()*1.4,(r()-.5)*1.5);q.scale.setScalar(.7+r()*.45);g.add(q)}g.scale.setScalar(s);return g}
export function sapin(s=1,neige=0,c='#1f4a3c'){const g=grp(cyl(.15,.2,.8,mat('#4a3326'),0,.4));for(let i=0;i<5;i++){g.add(mesh(new T.ConeGeometry(1.5-i*.26,1.3,9),mat(c,{r:.9}),0,1.1+i*.7));if(neige){const q=mesh(new T.ConeGeometry(1.2-i*.22,.75,9),mat('#e9f2fb',{r:.9}),0,1.44+i*.7);g.add(q)}}g.scale.setScalar(s);return g}
export function voiture(c='#e94f4f'){const M=mat(c,{r:.28,env:1.1}),k=mat('#22242c',{r:.5}),g=grp(box(3.4,.75,1.6,M,0,.72,0,.22),box(1.9,.7,1.4,M,-.1,1.3,0,.24),box(1.7,.48,1.44,VITRE2,-.1,1.32,0,.1),box(3.5,.18,1.66,mat('#dfe3e8',{r:.3}),0,.5,0,.07));for(const x of[-1.05,1.05])for(const z of[-.75,.75]){const w=cyl(.36,.36,.28,k,x,.36,z,18);w.rotation.x=Math.PI/2;const j=cyl(.17,.17,.3,mat('#cfd4da',{r:.3}),x,.36,z,12);j.rotation.x=Math.PI/2;g.add(w,j)}g.add(box(.08,.2,.36,lum('#fff3c4',1.3),1.72,.78,.5,.03),box(.08,.2,.36,lum('#fff3c4',1.3),1.72,.78,-.5,.03));return g}
export function barriere(L,c='#fffaf0'){const g=new T.Group();for(let i=0;i<L/.42;i++)g.add(box(.24,.95,.09,mat(c),-L/2+i*.42+.2,.48,0,.05));g.add(box(L,.1,.07,mat(c),0,.3,-.06,.02),box(L,.1,.07,mat(c),0,.7,-.06,.02));return g}
export function colombage(o){const{w=5,h=6.4,d=5,mur='#ead9b8',bois='#3c2519',toit='#8c3b2a',graine=1,neige=0,vol='#7a2f2a'}=o,r=rng(graine);const M=mat(mur,{t:'enduit',rep:[1.4,1.4],b:3,r:.95}),B=mat(bois,{t:'bois',rep:[.3,1],b:3,r:.85}),R=mat(toit,{t:'tuiles',rep:[.55,.55],b:5,r:.8});const e=2.5,g=grp(box(w,e,d,mat('#a79a88',{t:'briques',rep:[1.5,.9],b:4,r:.95}),0,e/2,0,.04),box(w+.5,h-e,d+.5,M,0,e+(h-e)/2,0,.03));const F=d/2+.27;
  const bm=(x,y,L,a,z=F,s=.2)=>{const q=box(s,L,.14,B,x,y,z,.03);q.rotation.z=a;g.add(q)};const n=Math.round(w/1.3);bm(0,e+.08,w+.6,Math.PI/2,F,.26);bm(0,h-.12,w+.6,Math.PI/2,F,.24);bm(0,e+(h-e)/2,w+.5,Math.PI/2);for(let i=0;i<=n;i++)bm(-w/2-.15+i*(w+.3)/n,e+(h-e)/2,h-e,0);bm(-w/2+.45,e+1,1.9,-.55);bm(w/2-.45,e+1,1.9,.55);
  for(let i=0;i<Math.max(2,n-1);i++){const x=-w/2+(i+.5)*w/Math.max(2,n-1),l=r()<.6;for(const y of h>6?[e+1.05,e+2.95]:[e+1.05]){const f=fen(.68,.95,B,l);f.position.set(x,y,F);g.add(f);for(const s of[-1,1])g.add(box(.3,1.1,.07,mat(vol,{t:'bois',rep:[.3,.5],b:2}),x+s*.62,y,F+.05,.02));g.add(box(.95,.2,.26,B,x,y-.72,F+.18,.04));for(let k=0;k<4;k++)g.add(sph(.12,mat(neige?'#eef5ff':['#d8334a','#e86a7c','#4f8a45','#d8334a'][k]),x-.33+k*.22,y-.57,F+.2,8))}}
  g.add(box(1.25,2.15,.16,B,-w*.2,1.08,d/2+.02,.04),box(1,1.95,.14,mat(vol,{t:'bois',rep:[.5,1],b:3}),-w*.2,.98,d/2+.08,.03),box(1.1,1,.14,B,w*.24,1.3,d/2+.02,.03),box(.9,.8,.12,VITRE,w*.24,1.3,d/2+.06,.01));
  const a=w/2+.75,hh=a*1.12,L=Math.hypot(a,hh);for(const s of[-1,1]){const q=box(L+.2,.22,d+1.3,R,s*a/2,h+hh/2,0,.03);q.rotation.z=-s*Math.atan2(hh,a);g.add(q);if(neige){const v=box(L*.9,.16,d+1.2,mat('#eaf2fb',{r:.95}),s*a/2+s*.12,h+hh/2+.15,0,.08);v.rotation.z=q.rotation.z;g.add(v)}}
  const sh=new T.Shape([new T.Vector2(-w/2-.25,0),new T.Vector2(w/2+.25,0),new T.Vector2(0,(w/2+.25)*1.12)]);const pg=mesh(new T.ExtrudeGeometry(sh,{depth:d+.4,bevelEnabled:false}),M,0,h,-d/2-.2);g.add(pg);bm(0,h+hh*.35,hh*.8,0);bm(-w*.2,h+hh*.2,hh*.62,-.7);bm(w*.2,h+hh*.2,hh*.62,.7);g.add(box(.7,1.7,.7,mat('#8d6a58',{t:'briques',rep:[.5,1],b:3}),w*.25,h+hh*.75,-d*.2,.04));return g}
export const nuage=(s,gr)=>{const r=rng(gr*7),m=mat('#ffffff',{r:1,e:'#cfe4ff',ei:.35}),g=new T.Group();for(let i=0;i<8;i++){const q=sph(1,m,(i-3.5)*1.1,r()*.5,(r()-.5)*1.2,16);q.scale.setScalar(.8+r()*.9*(1-Math.abs(i-3.5)/5));q.castShadow=false;g.add(q)}g.scale.multiplyScalar(s);return g};
export const sol=(c,o,w=160,h=160)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),mat(c,o));m.rotation.x=-Math.PI/2;m.receiveShadow=true;return m};
// foule : personnages fusionnes, animes en bloc (saut, balancement)
export const statique=P=>{P.root.updateMatrixWorld(true);const s=P.root.scale.x;const g=grp(P.root);const b=bake(g);return b};
// ---------- monstres ----------
const DISQ=new T.CircleGeometry(1,40);
export function geantOmbre(){const m=mat('#17121f',{r:.42,env:.12}),g=new T.Group();const q=(r1,r2,h,x,y,z,rx=0,rz=0,p=g)=>{const c=mesh(new T.CapsuleGeometry(1,1,8,20),m,x,y,z);c.scale.set(r1,h/3,r2);c.rotation.set(rx,0,rz);p.add(c);return c};
  q(1.5,1,6.5,0,7.8,0);for(const s of[-1,1])q(.62,.6,6.6,s*.85,2.9,0);const tete=new T.Group();tete.position.set(0,12,0);g.add(tete);const c=mesh(new T.SphereGeometry(1.75,40,30),m);c.scale.set(1,1.12,.95);tete.add(c);
  const yeux=[];for(const s of[-1,1]){const e=new T.Mesh(new T.SphereGeometry(1,28,20),lum('#ffffff',1.5));const a=s*.42,b=.14;e.position.set(Math.sin(a)*Math.cos(b)*1.72,Math.sin(b)*1.95,Math.cos(a)*Math.cos(b)*1.64);e.scale.setScalar(.42);tete.add(e);yeux.push(e)}q(1.0,.8,3.6,0,10.2,0,0,Math.PI/2);q(.6,.6,3,0,11,0);
  const bouche=new T.Group();for(let i=0;i<19;i++){const a=-.95+i*1.9/18,b=-.62+.3*Math.pow(Math.abs(a)/.95,2),d=mesh(new T.SphereGeometry(.125,12,9),lum('#fffdf0',1.1),Math.sin(a)*Math.cos(b)*1.77,Math.sin(b)*1.98,Math.cos(a)*Math.cos(b)*1.69);d.scale.y=1.5;d.castShadow=false;bouche.add(d)}tete.add(bouche);
  const bras=[];for(const s of[-1,1]){const b=new T.Group();b.position.set(s*1.7,10.3,0);g.add(b);q(.4,.4,4.7,s*.35,-2.1,0,0,s*.13,b);const av=new T.Group();av.position.set(s*.65,-4.1,0);b.add(av);q(.33,.33,5,0,-2.3,0,0,0,av);const main=new T.Group();main.position.set(0,-4.7,0);av.add(main);const c2=mesh(new T.SphereGeometry(.52,18,14),m);main.add(c2);const dg=[];for(let i=0;i<4;i++){const d=new T.Group();d.position.set((i-1.5)*.27,-.2,0);const f=mesh(new T.ConeGeometry(.13,2.3,10),m,0,-1.15);f.rotation.x=Math.PI;d.add(f);d.rotation.z=(i-1.5)*.14;main.add(d);dg.push(d)}bras.push({b,av,main,dg})}
  return{root:g,tete,yeux,bouche,bras}}
export function compteur(){const cm='#2b2738',M=mat(cm,{t:'bois',rep:[2,1],b:5,r:.95}),S=mat('#b9b3a6',{t:'enduit',b:5,r:.7}),O=mat('#e4d9bf',{r:.5}),g=new T.Group(),corps=new T.Group();g.add(corps);
  const jupe=mesh(new T.CylinderGeometry(.95,1.55,6.2,14,4),M,0,3.1);corps.add(jupe);const haut=new T.Group();haut.position.y=6;corps.add(haut);const t=mesh(new T.CapsuleGeometry(1.05,1.7,8,20),M,0,1);t.scale.z=.78;haut.add(t);for(let i=0;i<3;i++){const c=mesh(new T.TorusGeometry(1.02-i*.1,.17,10,28),M,0,2.15+i*.2);c.rotation.x=Math.PI/2;c.scale.y=.8;haut.add(c)}
  // boulier d'os a la ceinture
  const bl=new T.Group();bl.position.set(0,-.4,1.12);haut.add(bl);for(const y of[-.42,.42])bl.add(box(1.7,.11,.12,O,0,y,0,.04));for(const x of[-.8,.8])bl.add(box(.11,.95,.12,O,x,0,0,.04));for(let j=0;j<3;j++){const f=cyl(.025,.025,1.5,mat('#554'),0,-.24+j*.24,0,6);f.rotation.z=Math.PI/2;bl.add(f);for(let i=0;i<7;i++)bl.add(sph(.1,O,-.62+i*.17+(j%2)*.12,-.24+j*.24,0,10))}
  const cou=new T.Group();cou.position.y=2.55;haut.add(cou);cou.add(cyl(.3,.42,1.5,S,0,.4,0,14));const tete=new T.Group();tete.position.y=1.7;cou.add(tete);const c=mesh(new T.SphereGeometry(.92,36,28),S);c.scale.set(.86,1.2,.92);tete.add(c);
  for(const s of[-1,1]){const o=mesh(new T.SphereGeometry(.23,20,14),mat('#8d8579',{t:'enduit',r:.9}),s*.32,.2,.73);o.scale.set(1,.55,.35);tete.add(o)}   // orbites cousues, sans yeux
  for(let i=0;i<7;i++)tete.add(box(.035,.3,.05,mat('#2a2226'),-.36+i*.12,-.48,.72-Math.abs(i-3)*.03,.01));tete.add(box(.8,.045,.06,mat('#2a2226'),0,-.48,.73,.01));
  const oreilles=[];for(const s of[-1,1]){const e=new T.Group();e.position.set(s*.72,.1,0);tete.add(e);const pav=mesh(new T.SphereGeometry(1,30,24),S,s*.75,.2,0);pav.scale.set(.88,1.55,.2);e.add(pav);const cr=mesh(new T.TorusGeometry(.7,.12,12,34),S,s*.78,.25,.15);cr.scale.set(1,1.75,1);e.add(cr);const cr2=mesh(new T.TorusGeometry(.38,.09,10,26,4.6),S,s*.7,.1,.2);cr2.scale.set(1,1.6,1);e.add(cr2);const trou=mesh(new T.SphereGeometry(.24,16,12),mat('#120a0c',{r:1}),s*.52,-.1,.17);trou.scale.set(.8,1.3,.5);e.add(trou);e.rotation.y=-s*.35;e.rotation.z=-s*.1;oreilles.push(e)}
  tete.add(cyl(1.1,1.15,.12,M,0,.95,0,26),cyl(.62,.78,.75,M,0,1.35,0,22));
  const bras=[];for(const s of[-1,1]){const b=new T.Group();b.position.set(s*1.1,1.9,0);haut.add(b);const a1=mesh(new T.CapsuleGeometry(.3,3,6,14),M,0,-1.7);b.add(a1);const av=new T.Group();av.position.y=-3.5;b.add(av);av.add(mesh(new T.CapsuleGeometry(.24,2.6,6,14),M,0,-1.4));const main=new T.Group();main.position.y=-3;av.add(main);main.add(mesh(new T.SphereGeometry(.34,14,12),S));const dg=[];for(let i=0;i<4;i++){const d=new T.Group();d.position.set((i-1.5)*.18,-.15,0);d.add(mesh(new T.CapsuleGeometry(.07,.65,4,8),S,0,-.4));const p=new T.Group();p.position.y=-.8;p.add(mesh(new T.CapsuleGeometry(.055,.6,4,8),S,0,-.35));d.add(p);d.rotation.z=(i-1.5)*.12;main.add(d);dg.push([d,p])}bras.push({b,av,main,dg})}
  return{root:g,corps,haut,cou,tete,oreilles,bras,bl}}
// ---------- particules, faisceaux, ombre de contact ----------
export function poussiere(n,zone,taille,coul,graine=5,op=.8){const r=rng(graine),g=new T.BufferGeometry(),p=new Float32Array(n*3),s=[];for(let i=0;i<n;i++){s.push([r(),r(),r(),r()*6.28,.5+r()])}g.setAttribute('position',new T.BufferAttribute(p,3));const[c,x]=cv(64);const h=x.createRadialGradient(32,32,2,32,32,30);h.addColorStop(0,'#fff');h.addColorStop(.4,'rgba(255,255,255,.7)');h.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=h;x.fillRect(0,0,64,64);
  const m=new T.Points(g,new T.PointsMaterial({size:taille,color:coul,map:texOf(c),transparent:true,opacity:op,depthWrite:false}));m.frustumCulled=false;const f=v=>v-Math.floor(v);
  m.maj=(t,vy=-.6,vx=.2)=>{for(let i=0;i<n;i++){const q=s[i];p[i*3]=(f(q[0]+t*vx*q[4]/zone[0])-.5)*zone[0]+Math.sin(t*1.3+q[3])*.25;p[i*3+1]=f(q[1]+t*vy*q[4]/zone[1])*zone[1];p[i*3+2]=(q[2]-.5)*zone[2]}g.attributes.position.needsUpdate=true};m.maj(0);return m}
export function confettis(n,zone,graine=3){const r=rng(graine),I=new T.InstancedMesh(new T.PlaneGeometry(.13,.2),new T.MeshStandardMaterial({side:T.DoubleSide,roughness:.5}),n),s=[],C=['#ff4d6d','#ffd23f','#3ec1d3','#7be495','#ff9f1c','#ffffff'];for(let i=0;i<n;i++){s.push([r(),r(),r(),r()*6,1+r()]);I.setColorAt(i,new T.Color(C[i%6]))}I.frustumCulled=false;const o=new T.Object3D();I.maj=t=>{for(let i=0;i<n;i++){const q=s[i],y=q[1]-t*.13*q[4];o.position.set((q[0]-.5)*zone[0]+Math.sin(t*2+q[3])*.3,(y-Math.floor(y))*zone[1],(q[2]-.5)*zone[2]);o.rotation.set(t*4*q[4]+q[3],t*3+q[3],q[3]);o.updateMatrix();I.setMatrixAt(i,o.matrix)}I.instanceMatrix.needsUpdate=true};I.maj(0);return I}
export function contact(r=1,a=.5){const[c,x]=cv(128);const g=x.createRadialGradient(64,64,4,64,64,62);g.addColorStop(0,`rgba(0,0,0,${a})`);g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,128,128);const m=new T.Mesh(new T.PlaneGeometry(2*r,2*r),new T.MeshBasicMaterial({map:texOf(c),transparent:true,depthWrite:false}));m.rotation.x=-Math.PI/2;m.position.y=.03;return m}
export function halo(taille,coul,op=.7){const[c,x]=cv(128);const g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);const s=new T.Sprite(new T.SpriteMaterial({map:texOf(c),color:coul,transparent:true,opacity:op,blending:T.AdditiveBlending,depthWrite:false,fog:false}));s.scale.setScalar(taille);return s}
