// Moteur de motion design : fonctions pures du temps, aucune image cle stockee. Tout se dessine a l'instant t demande.
import {createCanvas,GlobalFonts,loadImage} from '@napi-rs/canvas'
import fs from 'node:fs'
const ICI=new URL('.',import.meta.url).pathname
export const W=1080,H=1920,CX=W/2,PI=Math.PI,TAU=PI*2
GlobalFonts.registerFromPath(ICI+'polices/serif-italique.ttf','Serif');GlobalFonts.registerFromPath(ICI+'polices/mono.ttf','Mono')
export {createCanvas,loadImage}
// --- temps et courbes
export const borne=(x,a=0,b=1)=>x<a?a:x>b?b:x,mix=(a,b,u)=>a+(b-a)*u,frac=x=>x-Math.floor(x)
export const seg=(t,a,b)=>borne((t-a)/(b-a))                       // progression 0..1 de t entre a et b
export const doux=u=>u*u*(3-2*u),expo=u=>u>=1?1:1-2**(-10*u),expoIn=u=>u<=0?0:2**(10*u-10),expoIO=u=>u<=0?0:u>=1?1:u<.5?2**(20*u-10)/2:(2-2**(-20*u+10))/2
export const cub=u=>1-(1-u)**3,cubIn=u=>u**3,quintIO=u=>u<.5?16*u**5:1-(-2*u+2)**5/2,dep=(u,k=1.7)=>1+(k+1)*(u-1)**3+k*(u-1)**2
export const ressort=(s,f=2.6,z=.42)=>s<=0?0:1-Math.exp(-z*TAU*f*s)*(Math.cos(TAU*f*Math.sqrt(1-z*z)*s)+z/Math.sqrt(1-z*z)*Math.sin(TAU*f*Math.sqrt(1-z*z)*s))
export const rebond=u=>{const n=7.5625,d=2.75;return u<1/d?n*u*u:u<2/d?n*(u-=1.5/d)*u+.75:u<2.5/d?n*(u-=2.25/d)*u+.9375:n*(u-=2.625/d)*u+.984375}
export const alea=g=>()=>{g|=0;g=g+0x6D2B79F5|0;let t=Math.imul(g^g>>>15,1|g);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
export const hache=(...a)=>frac(Math.sin(a.reduce((s,x,i)=>s+x*[127.1,311.7,74.7,269.5][i],0))*43758.5453)
// --- couleur
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16))
export const teinte=(a,b,u)=>{const p=hex(a),q=hex(b);return'#'+p.map((x,i)=>Math.round(mix(x,q[i],borne(u))).toString(16).padStart(2,'0')).join('')}
export const voile=(c,a)=>`rgba(${hex(c).join(',')},${borne(a)})`
export const P={n:'#0f0e13',c:'#f2ece1',o:'#ff4b1f',b:'#2a35ff',j:'#ddff3a',v:'#b9a2ff',r:'#ff5fa8'}
// --- formes
export const fond=(x,c)=>{x.fillStyle=c;x.fillRect(-W,-H,3*W,3*H)}
export const rond=(x,cx,cy,r,c)=>{if(r<=0)return;x.beginPath();x.arc(cx,cy,r,0,TAU);x.fillStyle=c;x.fill()}
export const anneau=(x,cx,cy,r,l,c,a0=0,a1=TAU)=>{if(r<=0||l<=0)return;x.beginPath();x.arc(cx,cy,r,a0,a1);x.lineWidth=l;x.strokeStyle=c;x.stroke()}
export const boite=(x,a,b,l,h,r,c)=>{if(l<=0||h<=0)return;x.beginPath();x.roundRect(a,b,l,h,Math.min(r,l/2,h/2));if(c){x.fillStyle=c;x.fill()}}
export const ligne=(x,a,b,c,d,l,k)=>{x.beginPath();x.moveTo(a,b);x.lineTo(c,d);x.lineWidth=l;x.strokeStyle=k;x.stroke()}
export const dans=(x,cx,cy,o,f)=>{x.save();x.translate(cx,cy);if(o.r)x.rotate(o.r);if(o.k)x.transform(1,o.ky||0,o.k,1,0,0);else if(o.ky)x.transform(1,o.ky,0,1,0,0);x.scale(o.s??o.sx??1,o.s??o.sy??1);if(o.a!=null)x.globalAlpha*=borne(o.a);f();x.restore()}
// polygone polaire a n echantillons : les formes ont toutes le meme nombre de points, donc se fondent l'une dans l'autre
export const polaire={rond:()=>1,poly:n=>a=>Math.cos(PI/n)/Math.cos(((a+PI/2)%(TAU/n)+TAU/n)%(TAU/n)-PI/n),etoile:(n,k)=>a=>{const q=Math.abs(((a+PI/2)*n/TAU%1+1)%1-.5)*2;return 1/mix(1/k,1,q)},fleur:n=>a=>.8+.2*Math.cos(n*(a+PI/2))}
export const forme=(x,f,r,rot=0,n=180)=>{x.beginPath();for(let i=0;i<n;i++){const a=i/n*TAU,k=f(a)*r;x[i?'lineTo':'moveTo'](Math.cos(a+rot)*k,Math.sin(a+rot)*k)}x.closePath()}
// --- texte variable : largeur 62..125, graisse 100..900, continus, lettre par lettre
const G=JSON.parse(fs.readFileSync(ICI+'polices/glyphes.json'))
const cel=(l,v)=>{v=borne(v,l[0],l[2]);const i=v>l[1]?1:0;return[i,(v-l[i])/(l[i+1]-l[i])]}
const bil=(m,wd,wg,f)=>{const[i,a]=cel(G.wd,wd),[j,b]=cel(G.wg,wg);return f(m[i][j],m[i+1][j],m[i][j+1],m[i+1][j+1],(1-a)*(1-b),a*(1-b),(1-a)*b,a*b)}
export const avance=(ch,wd,wg)=>G.g[ch]?bil(G.g[ch].a,wd,wg,(p,q,r,s,a,b,c,d)=>p*a+q*b+r*c+s*d):.3
export const largeur=(t,k,wd=100,wg=800,suivi=0)=>[...t].reduce((s,c)=>s+avance(c,wd,wg)*k+suivi,-suivi)
export const ajuste=(t,L,wd=100,wg=800)=>L/largeur(t,1,wd,wg)
export function glyphe(x,ch,k,wd,wg){const g=G.g[ch];if(!g)return;const n=g.p[0][0].length,p=bil(g.p,wd,wg,(p,q,r,s,a,b,c,d)=>{const o=new Float64Array(n);for(let i=0;i<n;i++)o[i]=(p[i]*a+q[i]*b+r[i]*c+s[i]*d)*k;return o});let i=0
  for(const c of g.c)c=='M'?x.moveTo(p[i++],-p[i++]):c=='L'?x.lineTo(p[i++],-p[i++]):c=='Q'?x.quadraticCurveTo(p[i++],-p[i++],p[i++],-p[i++]):x.closePath()}
// o:{k corps, wd, wg, al 'c'|'g'|'d', suivi, c couleur, trait, masque, f:(i,n)=>({wd,wg,dx,dy,r,sx,sy,a,c})}
export function mot(x,t,px,py,o={}){const l=[...t],n=l.length,k=o.k||100,q=l.map((ch,i)=>({wd:o.wd??100,wg:o.wg??800,dx:0,dy:0,r:0,sx:1,sy:1,a:1,...(o.f?.(i,n)||{})})),av=l.map((ch,i)=>avance(ch,q[i].wd,q[i].wg)*k*q[i].sx+(o.suivi||0)),L=av.reduce((a,b)=>a+b,0)-(o.suivi||0);let X=px-(o.al=='g'?0:o.al=='d'?L:L/2)
  x.save();if(o.masque){x.beginPath();x.rect(X-k,py-k*(o.mh??.86),L+2*k,k*(o.mb??1.06));x.clip()}
  l.forEach((ch,i)=>{const p=q[i];if(p.a>0&&ch!=' '){x.save();x.translate(X+av[i]/2+p.dx,py+p.dy);x.rotate(p.r);x.scale(p.sx,p.sy);x.translate(-avance(ch,p.wd,p.wg)*k/2,0);x.beginPath();glyphe(x,ch,k,p.wd,p.wg);x.globalAlpha*=borne(p.a);if(o.trait){x.lineWidth=o.trait;x.lineJoin='round';x.strokeStyle=p.c||o.c||P.c;x.stroke()}else{x.fillStyle=p.c||o.c||P.c;x.fill()}x.restore()}X+=av[i]});x.restore();return L}
export const ecrit=(x,t,a,b,k,c,al='left',f='Mono',e=0)=>{x.font=`${k}px ${f}`;x.textAlign=al;x.fillStyle=c;x.letterSpacing=e+'px';x.fillText(t,a,b);x.letterSpacing='0px'}
// --- 3D legere : rotation lacet/tangage puis perspective. rend [x,y,echelle,profondeur]
export const cam=(lac,tan,dist,foc,cx=CX,cy=860)=>{const a=Math.cos(lac),b=Math.sin(lac),c=Math.cos(tan),d=Math.sin(tan);return(x,y,z)=>{const X=x*a-y*b,Y=x*b+y*a,y2=Y*c-z*d,z2=Y*d+z*c,p=foc/(dist+y2);return[cx+X*p,cy-z2*p,p,y2]}}
// --- habillage commun : reperes, code temporel, chapitre, progression
export function reperes(x,t,T,c,titre,chap,n,N){x.save();const m=56,q=26;x.globalAlpha=.75;x.lineWidth=2.5;x.strokeStyle=c;for(const[a,b,s,r]of[[m,m,1,1],[W-m,m,-1,1],[m,H-m,1,-1],[W-m,H-m,-1,-1]]){x.beginPath();x.moveTo(a+s*q,b);x.lineTo(a,b);x.lineTo(a,b+r*q);x.stroke()}
  const f=Math.floor(t*60+.001),z=v=>String(v).padStart(2,'0');ecrit(x,titre,m+22,m+42,22,c,'left','Mono',1);ecrit(x,`00:${z(Math.floor(f/60))}:${z(f%60)}`,W-m-22,m+42,22,c,'right','Mono',1);ecrit(x,`${z(n)}/${z(N)}  ${chap}`,m+22,H-m-24,22,c,'left','Mono',1)
  const L=250,a=W-m-22-L;x.globalAlpha=.28;x.fillStyle=c;x.fillRect(a,H-m-32,L,3);x.globalAlpha=.9;x.fillRect(a,H-m-33,L*t/T,5);x.restore()}
// sous-titre : chaque mot monte de derriere un masque, decale ; sort par le haut
export function legende(x,t,a,b,texte,c,y=1500,k=66,acc){if(t<a||t>b)return;let vif=0;const l=texte.split('|').map(g=>g.split(' ').map(m=>{if(m[0]=='*')vif=1;const o=vif?'*'+m.replace(/\*/g,''):m;if(m.endsWith('*'))vif=0;return o}).join(' '));l.forEach((lg,r)=>{const ms=lg.split(' '),e=avance(' ',100,750)*k,ws=ms.map(m=>largeur(m.replace(/\*/g,''),k,100,750)),L=ws.reduce((s,w)=>s+w+e,-e);let X=CX-L/2,Y=y+r*k*1.14;ms.forEach((m,i)=>{const j=i+r*4,u=expo(seg(t,a+j*.07,a+j*.07+.5)),o=cubIn(seg(t,b-.22,b));mot(x,m.replace(/\*/g,''),X,Y,{k,wd:100,wg:750,al:'g',masque:1,mb:1.12,c:m[0]=='*'?acc||c:c,f:()=>({dy:(1-u)*k*1.15-o*k*1.1})});X+=ws[i]+e})})}
