// « Plus près » : zoom infini, 24 s, aucune coupe, la derniere image rejoint la premiere.
// Trois niveaux emboites (ville > facade > chambre > ville...). Chaque niveau se dessine dans son cadre 1080x1920 ; le suivant occupe un portail centre sur F, seul point fixe du zoom.
import {W,H,CX,PI,TAU,borne,mix,frac,seg,doux,hache,voile,fond,rond,ligne,boite,ecrit,legende,teinte} from '../moteur.mjs'
export const T=24,grain=7,obturateur=1
const FY=900,Z=[1/7,1/5,1/8],DN=4,nuit='#171238'
const deg=(x,a,b,c,d,...s)=>{const g=x.createLinearGradient(a,b,c,d);s.forEach((k,i)=>g.addColorStop(Array.isArray(k)?k[0]:i/(s.length-1),Array.isArray(k)?k[1]:k));return g}
const lum=(x,a,b,r,c,f)=>{const g=x.createRadialGradient(a,b,0,a,b,r);g.addColorStop(0,voile(c,f));g.addColorStop(.35,voile(c,f*.42));g.addColorStop(1,voile(c,0));x.fillStyle=g;x.fillRect(a-r,b-r,2*r,2*r)}
const poly=(x,c,...p)=>{x.beginPath();p.forEach(([a,b],i)=>x[i?'lineTo':'moveTo'](a,b));x.closePath();x.fillStyle=c;x.fill()}
// visage de l'enfant : dx,dy regard ; m sourire 0..1 ; f force de la lumiere venue d'en bas
function enfant(x,dx,dy,m,cl=0){const peau=deg(x,0,-230,0,210,'#8f5a78','#d98f74','#ffd09a');
  x.beginPath();x.moveTo(-255,-20);x.bezierCurveTo(-300,-330,300,-330,255,-20);x.lineTo(240,120);x.lineTo(-240,120);x.closePath();x.fillStyle='#1b1024';x.fill()
  for(const s of[-1,1]){x.beginPath();x.ellipse(s*222,30,38,54,0,0,TAU);x.fillStyle='#c57b6d';x.fill()}
  x.beginPath();x.moveTo(-215,-60);x.bezierCurveTo(-225,130,-120,225,0,225);x.bezierCurveTo(120,225,225,130,215,-60);x.bezierCurveTo(200,-240,-200,-240,-215,-60);x.closePath();x.fillStyle=peau;x.fill()
  x.beginPath();x.moveTo(-240,-10);x.bezierCurveTo(-250,-290,250,-290,240,-10);x.lineTo(205,-75);x.lineTo(150,-20);x.lineTo(120,-100);x.lineTo(50,-35);x.lineTo(10,-115);x.lineTo(-60,-40);x.lineTo(-95,-105);x.lineTo(-160,-20);x.lineTo(-195,-80);x.closePath();x.fillStyle=deg(x,0,-250,0,0,'#120a1c','#33203c');x.fill()
  for(const s of[-1,1]){const o=1-cl;x.save();x.translate(s*98,48);x.beginPath();x.ellipse(0,0,56,70*o+3,0,0,TAU);x.fillStyle='#fff6e6';x.fill();x.save();x.clip();const i=x.createRadialGradient(dx,dy,4,dx,dy,44);i.addColorStop(0,'#2a0f08');i.addColorStop(.42,'#5c1d0c');i.addColorStop(1,'#ff7a2a');rond(x,dx,dy,44,i);rond(x,dx,dy,mix(25,13,m),'#0b0508');rond(x,dx-14,dy-17,11,'#fff');rond(x,dx+13,dy+16,5,'rgba(255,255,255,.8)');x.fillStyle='rgba(60,15,40,.32)';x.fillRect(-70,-80,140,42);x.restore();x.lineWidth=9;x.lineCap='round';x.strokeStyle='#1b0c18';x.beginPath();x.ellipse(0,0,57,70*o+3,0,PI*1.08,PI*1.92);x.stroke();x.beginPath();x.moveTo(-s*44,-88+m*16);x.quadraticCurveTo(0,-108,s*52,-92-m*8);x.lineWidth=12;x.stroke();x.restore()}
  x.lineCap='round';x.strokeStyle='#7a2f35';x.lineWidth=6;x.beginPath();x.moveTo(-9,112);x.quadraticCurveTo(4,122,13,110);x.stroke()
  const w=mix(26,128,m),h=mix(5,58,m);x.beginPath();x.moveTo(-w,150-m*22);x.quadraticCurveTo(0,150+h*.35,w,150-m*22);x.quadraticCurveTo(0,150+h*1.75,-w,150-m*22);x.closePath();x.fillStyle='#3a0a16';x.fill();if(m>.25){x.save();x.clip();for(let k=-5;k<=5;k++){const a=k*w/5.4;poly(x,'#fff1d8',[a-w/11,110],[a+w/11,110],[a,150+m*26-Math.abs(k)*3])}x.restore()}
  for(const s of[-1,1]){const g=x.createRadialGradient(s*150,128,0,s*150,128,52);g.addColorStop(0,'rgba(255,90,70,.4)');g.addColorStop(1,'rgba(255,90,70,0)');x.fillStyle=g;x.fillRect(s*150-52,76,104,104)}}
const neige=(x,t,n,g,x0,y0,l,h,r,a)=>{for(let i=0;i<n;i++){const v=2+Math.floor(hache(i,g)*3),q=frac(hache(i,g,2)+v*t/T),X=x0+l*frac(hache(i,g,1)+.02*Math.sin(TAU*(t/T*3+hache(i,g,3)))),k=r*mix(.45,1.2,hache(i,g,4));rond(x,X,y0+q*h,k,voile('#eef0ff',a*mix(.4,1,hache(i,g,5))*Math.min(1,q*8,(1-q)*8)))}}
function maison(x,a,b,l,h,c,g,lampe){const T0=teinte(c,'#0c0a24',.25);x.fillStyle=deg(x,a-l/2,0,a+l/2,0,c,T0);x.fillRect(a-l/2,b-h,l,h+900);poly(x,'#141030',[a-l*.6,b-h+4],[a-l*.06,b-h-l*.56],[a+l*.06,b-h-l*.56],[a+l*.6,b-h+4]);
  x.beginPath();x.moveTo(a-l*.62,b-h+8);x.lineTo(a-l*.04,b-h-l*.6);x.quadraticCurveTo(a,b-h-l*.66,a+l*.04,b-h-l*.6);x.lineTo(a+l*.62,b-h+8);x.lineTo(a+l*.5,b-h-l*.06);x.quadraticCurveTo(a+l*.3,b-h-l*.18,a+l*.12,b-h-l*.4);x.quadraticCurveTo(a,b-h-l*.36,a-l*.16,b-h-l*.34);x.quadraticCurveTo(a-l*.3,b-h-l*.2,a-l*.48,b-h-l*.07);x.closePath();x.fillStyle=deg(x,0,b-h-l*.6,0,b-h,'#d5dcff','#8f97d8');x.fill()
  x.fillStyle='#1a1436';x.fillRect(a+l*.22,b-h-l*.62,l*.13,l*.34);boite(x,a+l*.2,b-h-l*.66,l*.17,l*.07,5,'#cfd6ff')
  for(let r=0;r*92<h-60;r++)for(const s of[-1,1]){if(lampe&&r<1)continue;const X=a+s*l*.24-19,Y=b-h+34+r*92;boite(x,X,Y,38,52,4,'#0e0b26');boite(x,X+4,Y+4,30,44,3,hache(g,r,s+2)>.6?'#231c52':'#19143d');x.fillStyle='#0e0b26';x.fillRect(X+17,Y,4,52);boite(x,X-4,Y+50,46,7,3,'#c3cbfa')}}
// ---- niveau 0 : la ville sous la neige, et le visage dans le ciel
function ville(x,t){fond(x,'#0b0922');x.fillStyle=deg(x,0,-500,0,1000,'#0a0820','#1d1650','#5b2d74','#c25a63');x.fillRect(-W,-H,3*W,H+1150)
  for(let i=0;i<90;i++){const a=hache(i,71)*2*W-W/2,b=hache(i,72)*900-500;rond(x,a,b,mix(1,3.2,hache(i,73)),voile('#fff',.25+.45*Math.abs(Math.sin(TAU*(t/T*6+hache(i,74))))))}
  x.save();x.translate(CX,372);x.scale(1.62,1.62);lum(x,0,40,430,'#ff7a50',.4);enfant(x,Math.sin(TAU*t/T*2)*6,24,.0,t%6>3.9&&t%6<4.05?1:0);x.restore()
  x.fillStyle=deg(x,0,330,0,860,[0,'rgba(120,48,104,0)'],[.75,'rgba(172,76,100,.95)'],[1,'rgba(172,76,100,1)']);x.fillRect(-W,330,3*W,1000)
  for(let i=0;i<13;i++){const a=-420+i*158,h=150+hache(i,31)*130;maison(x,a,1010+20*hache(i,33),132,h,teinte('#5b3a78','#7a4676',hache(i,32)),i)}
  for(let i=0;i<9;i++){const a=-330+i*220-30;if(Math.abs(a-CX)<200)continue;maison(x,a,1160,184,230+hache(i,41)*110,teinte('#3a2a66','#51306c',hache(i,42)),i+20)}
  maison(x,CX,1250,250,436,'#4b2f6b',50,1);lum(x,CX,FY,300,'#ffb24a',.3)
  // sol, lampadaires, sapins
  x.beginPath();x.moveTo(-W,1230);x.bezierCurveTo(100,1165,330,1215,560,1200);x.bezierCurveTo(800,1185,1000,1235,2*W,1180);x.lineTo(2*W,3*H);x.lineTo(-W,3*H);x.closePath();x.fillStyle=deg(x,0,1190,0,1950,'#aab2f2','#5a56b4','#1d1a50');x.fill()
  poly(x,deg(x,0,1200,0,1950,'#7a7fd0','#2c2870'),[492,1200],[588,1200],[900,1990],[180,1990]);lum(x,CX,1235,300,'#ffb050',.5)
  for(const[a,b,k]of[[180,1390,1],[905,1360,.9],[60,1660,1.6],[1010,1690,1.7]])for(let r=0;r<4;r++){const w=(150-r*32)*k,y=b-r*62*k;poly(x,r%2?'#1a2150':'#151a42',[a-w/2,y],[a+w/2,y],[a,y-105*k]);x.beginPath();x.moveTo(a-w*.3,y-42*k);x.quadraticCurveTo(a-w*.05,y-26*k,a+w*.18,y-56*k);x.lineTo(a,y-105*k);x.closePath();x.fillStyle='#cdd4ff';x.fill()}
  for(const[a,b]of[[330,1420],[760,1420]]){x.fillStyle='#120e2c';x.fillRect(a-5,b-240,10,240);boite(x,a-22,b-288,44,52,8,'#ffd98a');boite(x,a-30,b-300,60,14,6,'#d8deff');lum(x,a,b-262,230,'#ffc061',.75);x.save();x.translate(a,b);x.scale(1,.26);lum(x,0,0,210,'#ffc061',.55);x.restore()}
  neige(x,t,170,8,-100,-60,W+200,H+120,5.4,.9)}
// ---- niveau 1 : la facade
function facade(x,t){fond(x,'#3f2a63');for(let i=0;i<58;i++){const y=-460+i*62;x.fillStyle=deg(x,0,y,0,y+62,[0,'#6a4580'],[.12,'#5a3a76'],[.9,'#432c66'],[1,'#2c1c4a']);x.fillRect(-W,y,3*W,62);for(let j=0;j<7;j++){const a=-W+hache(i,j,9)*3*W;x.fillStyle='rgba(28,16,50,.4)';x.fillRect(a,y,4,60)}}
  const v=x.createRadialGradient(CX,FY,150,CX,FY,1250);v.addColorStop(0,'rgba(255,160,70,.42)');v.addColorStop(.35,'rgba(255,120,80,.10)');v.addColorStop(1,'rgba(12,8,36,.5)');x.fillStyle=v;x.fillRect(-W,-H,3*W,3*H)
  // avant-toit, neige, glacons
  x.fillStyle='#140f2e';x.fillRect(-W,-H,3*W,H+250);x.beginPath();x.moveTo(-W,300);for(let i=0;i<=36;i++){const a=-W+i*90,l=26+72*hache(i,91);x.lineTo(a,268);x.lineTo(a+30,268+l);x.lineTo(a+60,268)}x.lineTo(2*W,170);x.lineTo(-W,170);x.closePath();x.fillStyle=deg(x,0,170,0,370,'#e6eaff','#9aa4ea');x.fill()
  // fenetres eteintes voisines
  for(const a of[-120,1200]){boite(x,a-170,FY-250,340,500,10,'#1c1438');boite(x,a-145,FY-225,290,450,6,'#120d2b');x.fillStyle='#1c1438';x.fillRect(a-8,FY-225,16,450);boite(x,a-190,FY+240,380,40,14,'#c9d1ff')}
  // porte et guirlande de lumieres
  for(const[a,b]of[[-120,1720],[CX,1720],[1200,1720],[-120,2480],[1200,2480]]){boite(x,a-170,b-230,340,460,10,'#1c1438');boite(x,a-145,b-205,290,410,6,deg(x,0,b-205,0,b+205,'#120d2b','#2a1c56'));x.fillStyle='#1c1438';x.fillRect(a-8,b-205,16,410);x.fillRect(a-145,b-20,290,14);boite(x,a-190,b+220,380,40,14,'#c9d1ff')}
  boite(x,340,2300,400,760,16,'#1c1235');boite(x,370,2330,340,740,10,'#8a2c48');for(const a of[392,548])for(const b of[2370,2640])boite(x,a,b,140,230,6,'#6a1f3c');lum(x,CX,2200,420,'#ffb450',.9);boite(x,505,2150,70,100,14,'#ffe0a0');boite(x,270,2262,540,50,20,'#d5dbff')
  x.lineWidth=5;x.strokeStyle='#150f2c';x.beginPath();x.moveTo(-60,420);x.quadraticCurveTo(CX,560,W+60,420);x.stroke();for(let i=0;i<15;i++){const u=i/14,a=mix(-60,W+60,u),b=420+140*2*u*(1-u)+12,c=['#ff5a4a','#ffd25a','#5ad0ff','#ff8ad0'][i%4],f=.45+.5*Math.abs(Math.sin(TAU*(t/T*12+i*.27)));lum(x,a,b+8,70,c,f*.7);rond(x,a,b+8,12,teinte(c,'#ffffff',.35*f))}
  // cadre et volets
  for(const s of[-1,1]){const a=CX+s*262;boite(x,a-88,FY-245,176,490,8,'#231744');for(let i=0;i<12;i++){boite(x,a-70,FY-222+i*37.5,140,27,4,'#35245f');x.fillStyle='rgba(255,170,90,.22)';x.fillRect(a-70,FY-222+i*37.5,140,4)}}
  boite(x,CX-180,FY-252,360,504,10,'#f0d3a8');boite(x,CX-156,FY-230,312,460,6,'#6a3a30')
  lum(x,CX,FY,620,'#ffab4a',.5)}
function facadeDevant(x,t){const s=x;for(const k of[-1,1]){s.beginPath();s.moveTo(CX+k*150,FY-226);s.lineTo(CX+k*30,FY-226);s.bezierCurveTo(CX+k*40,FY-60,CX+k*110,FY+20,CX+k*118,FY+226);s.lineTo(CX+k*150,FY+226);s.closePath();s.fillStyle=deg(s,CX+k*30,0,CX+k*150,0,'#c2413c','#7a1d36','#a43140');s.fill();s.lineWidth=3;s.strokeStyle='rgba(60,8,26,.5)';for(const q of[.35,.6,.8]){s.beginPath();s.moveTo(CX+k*(30+120*q),FY-226);s.quadraticCurveTo(CX+k*(60+90*q),FY-20,CX+k*(118+32*q),FY+226);s.stroke()}}
  boite(x,CX-206,FY+228,412,46,20,'#e4e8ff');boite(x,CX-198,FY+262,396,26,8,'#b68f8a');neige(x,t,70,17,-60,-40,W+120,H+80,8,.8)}
// ---- niveau 2 : la chambre. bis : deuxieme passage, il regarde le spectateur
function chambre(x,t,bis){fond(x,'#3a1d3a');x.fillStyle=deg(x,0,-200,0,1300,'#2a1636','#6b3046','#a0503e');x.fillRect(-W,-H,3*W,H+1240);for(let i=0;i<34;i++)for(let j=0;j<16;j++){const a=-W+i*100+(j%2)*50,b=-300+j*100;x.save();x.translate(a,b);x.rotate(PI/4);x.fillStyle='rgba(255,190,120,.07)';x.fillRect(-13,-13,26,26);x.restore()}
  // fenetre du fond : au second passage un oeil immense s'y colle
  boite(x,70,170,270,360,10,'#4a2432');boite(x,92,192,226,316,5,deg(x,0,190,0,510,'#17123c','#4a2c74'));x.save();x.beginPath();x.rect(92,192,226,316);x.clip();if(bis){const g=x.createRadialGradient(205,350,10,205,350,130);g.addColorStop(0,'#2a0f08');g.addColorStop(.35,'#5c1d0c');g.addColorStop(.9,'#ff7a2a');g.addColorStop(1,'#3a1008');rond(x,205,350,190,'#fff0dc');rond(x,205+20*Math.sin(TAU*t/T*3),350,122,g);rond(x,205+20*Math.sin(TAU*t/T*3),350,54,'#0b0508');rond(x,165,300,24,'#fff')}else neige(x,t,22,5,92,180,226,340,4,.8);x.restore();x.fillStyle='#4a2432';x.fillRect(199,192,12,316);x.fillRect(92,340,226,12)
  // etagere, livres, jouets
  boite(x,730,420,330,24,5,'#3b1c2a');let q=742;for(let i=0;i<9;i++){const l=20+18*hache(i,51),h=90+60*hache(i,52);boite(x,q,420-h,l,h,3,['#d6503f','#2f6f8f','#e2a33c','#6a3f86','#3f8a6a'][i%5]);x.fillStyle='rgba(255,230,180,.5)';x.fillRect(q+4,420-h+14,l-8,5);q+=l+3}rond(x,1010,388,32,'#e2a33c');poly(x,'#7a2f2a',[985,360],[1035,360],[1010,325])
  // lampe
  lum(x,890,820,620,'#ffb04a',.8);x.fillStyle='#2a1420';x.fillRect(884,830,12,300);poly(x,deg(x,0,690,0,850,'#ffe9b0','#ff9d3c'),[830,690],[950,690],[1000,850],[780,850]);boite(x,830,1112,120,24,10,'#2a1420')
  // enfant
  lum(x,CX,FY,560,'#ffd9a0',.45);x.save();x.translate(CX,540+4*Math.sin(TAU*t/T*8));x.beginPath();x.moveTo(-330,640);x.bezierCurveTo(-330,300,-190,215,0,215);x.bezierCurveTo(190,215,330,300,330,640);x.closePath();x.fillStyle=deg(x,0,215,0,640,'#ffb060','#b8433c','#5a1d3a');x.fill();for(let i=0;i<4;i++){x.strokeStyle='rgba(255,235,200,.35)';x.lineWidth=16;x.beginPath();x.moveTo(-300+i*12,330+i*78);x.quadraticCurveTo(0,290+i*78,300-i*12,330+i*78);x.stroke()}
  const m=bis?doux(seg(t,20.6,21.5)):0,l=bis?doux(seg(t,20.1,20.5)):0;enfant(x,0,mix(26,0,l),m,t>9.3&&t<9.42?1:0);x.restore()
  // bureau
  x.fillStyle=deg(x,0,1120,0,1700,'#c9764a','#6e3030','#2a1226');x.fillRect(-W,1120,3*W,H*2);x.fillStyle='rgba(255,220,160,.5)';x.fillRect(-W,1120,3*W,6);for(let i=0;i<9;i++){x.strokeStyle='rgba(60,16,26,.28)';x.lineWidth=4;x.beginPath();x.moveTo(-200,1180+i*80);x.bezierCurveTo(300,1160+i*84,700,1210+i*78,1300,1175+i*82);x.stroke()}
  x.save();x.translate(CX,1165);x.scale(1,.22);lum(x,0,0,430,'#fff0c8',.75);x.restore()
  for(const[a,b,r,c]of[[180,1260,-.3,'#e2a33c'],[250,1320,.15,'#4a9fc0'],[905,1300,.5,'#d6503f']]){x.save();x.translate(a,b);x.rotate(r);boite(x,-90,-11,150,22,4,c);poly(x,'#f4d2a4',[60,-11],[60,11],[96,0]);poly(x,c,[84,-4],[84,4],[96,0]);x.restore()}
  // socle
  poly(x,deg(x,CX-150,0,CX+150,0,'#4a1f22','#a5553a','#4a1f22'),[CX-112,1026],[CX+112,1026],[CX+150,1128],[CX-150,1128]);boite(x,CX-162,1112,324,34,12,'#5d2a28');boite(x,CX-118,1018,236,18,9,'#d9a24c')
  rond(x,CX,FY,166,'#0b0922')}
function chambreDevant(x,t){const g=x.createRadialGradient(CX-50,FY-60,40,CX,FY,162);g.addColorStop(0,'rgba(255,255,255,.0)');g.addColorStop(.8,'rgba(190,210,255,.08)');g.addColorStop(1,'rgba(235,240,255,.7)');rond(x,CX,FY,160,g);x.lineCap='round';x.lineWidth=11;x.strokeStyle='rgba(255,255,255,.8)';x.beginPath();x.arc(CX,FY,134,PI*1.08,PI*1.36);x.stroke();x.lineWidth=7;x.beginPath();x.arc(CX,FY,134,PI*1.42,PI*1.48);x.stroke()
  for(const s of[-1,1]){x.save();x.translate(CX+s*172,FY+52);x.scale(s,1);x.beginPath();x.moveTo(170,230);x.bezierCurveTo(190,70,90,-40,34,-46);x.lineTo(-10,90);x.bezierCurveTo(20,130,40,190,50,230);x.closePath();x.fillStyle='#a53a3c';x.fill();for(let k=0;k<4;k++){x.lineWidth=36;x.lineCap='round';x.strokeStyle=['#f0b088','#f5ba90','#f0b088','#e5a27c'][k];x.beginPath();x.moveTo(26,-34+k*33);x.quadraticCurveTo(-14,-44+k*33,-38,-26+k*30);x.stroke()}x.restore()}}
const NIV=[[ville,null],[facade,facadeDevant],[chambre,chambreDevant]],PORT=[x=>x.rect(CX-125,814,250,436),x=>x.rect(CX-156,FY-230,312,460),x=>x.arc(CX,FY,160,0,TAU)]
// profondeur : vitesse presque constante, legere retenue a chaque arrivee pour laisser lire
const prof=t=>{const u=t/DN;return u-.085*Math.sin(TAU*u)/1}
function niveau(x,n,t,reste){const[d,av]=NIV[n%3];d(x,t,n>=5);if(reste>0){const s=Z[n%3];x.save();x.beginPath();PORT[n%3](x);x.clip();x.translate(CX,FY);x.scale(s,s);x.translate(-CX,-FY);niveau(x,n+1,t,reste-1);x.restore()}av?.(x,t)}
const L=[[.25,2.7,'Dans cette ville,|quelqu’un *te regarde.*'],[3.1,5.6,'Une seule fenêtre|reste *allumée.*'],[6.6,9.2,'Derrière, un enfant|tient une *boule de neige.*'],[9.7,12.1,'Et dans la boule…|il y a une *ville.*'],[12.8,15.3,'Avec une fenêtre|*allumée.*'],[17.2,19.8,'Et derrière…|le *même* enfant.'],[20.3,21.9,'Sauf que lui,|il *t’a vu.*'],[22.1,23.75,'Alors…|qui tient *la tienne ?*']]
export function dessine(x,t,ti){const p=prof(t),n=Math.floor(p+1e-9),u=p-n,ech=Z[n%3]**-u;x.save();x.translate(CX,FY);x.scale(ech,ech);if(n>0){const s=Z[(n+2)%3];x.scale(1/s,1/s);x.translate(-CX,-FY);niveau(x,n-1,t,4)}else{x.translate(-CX,-FY);niveau(x,0,t,3)}x.restore()
  const v=x.createLinearGradient(0,1330,0,H);v.addColorStop(0,'rgba(8,5,24,0)');v.addColorStop(.35,'rgba(8,5,24,.58)');v.addColorStop(1,'rgba(8,5,24,.9)');x.fillStyle=v;x.fillRect(0,1330,W,H-1330);const b=x.createRadialGradient(CX,FY,620,CX,FY,1280);b.addColorStop(0,'rgba(6,4,18,0)');b.addColorStop(1,'rgba(6,4,18,.6)');x.fillStyle=b;x.fillRect(0,0,W,H)
  for(const[a,c,m]of L)legende(x,t,a,c,m,'#fff6e6',1540,74,'#ffc247')}
