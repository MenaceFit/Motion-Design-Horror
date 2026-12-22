// Realisateur : ciel, lumiere, camera, profondeur de champ, halo, etalonnage, sous-titres, ouverture en rotation.
import * as T from 'three';import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {cl,mix,noise,outC,rng,VITRE} from './kit.js';
export const W=1080,H=1920;
const POP=[.09,.46,.86,1.16,1.30,1.30,1.19,1.05,.93,.86,.84,.87,.91,.96,.99,1];
export async function film(def){
  for(const[n,f]of[['Outfit','outfit-800'],['OpenS','open-sans-800'],['Fira','fira-sans-700']]){const q=new FontFace(n,`url(/polices/${f}.ttf)`);await q.load();document.fonts.add(q)}
  const J=await(await fetch(`/histoires/${def.slug}/mots.json`)).json(),M=J.mots;
  const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,alpha:true,powerPreference:'high-performance'});R.setPixelRatio(1);R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=def.ton||T.NeutralToneMapping;R.shadowMap.autoUpdate=false;
  const S=new T.Scene();S.fog=new T.Fog('#fff',30,120);const pm=new T.PMREMGenerator(R);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
  const cam=new T.PerspectiveCamera(50,W/H,.08,400);
  const sun=new T.DirectionalLight('#fff',3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;sun.shadow.radius=def.ombreDouce??3;const rim=new T.DirectionalLight('#fff',1),hem=new T.HemisphereLight('#fff','#888',1),pt=new T.PointLight('#fff',0,30,1.6),pt2=new T.PointLight('#fff',0,30,1.6);S.add(sun,sun.target,rim,rim.target,hem,pt,pt2);
  const U={h:{value:new T.Color()},m:{value:new T.Color()},b:{value:new T.Color()},sd:{value:new T.Vector3(0,.3,-1)},sc:{value:new T.Color()},sk:{value:0},st:{value:0},lune:{value:0}};
  const ciel=new T.Mesh(new T.SphereGeometry(300,40,30),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:U,vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
   fragmentShader:`varying vec3 d;uniform vec3 h,m,b,sd,sc;uniform float sk,st,lune;float R(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}
   void main(){vec3 n=normalize(d);float y=n.y;vec3 c=y>0.?mix(m,h,pow(clamp(y*1.5,0.,1.),.7)):mix(m,b,clamp(-y*5.,0.,1.));float s=max(dot(n,normalize(sd)),0.);c+=sc*(pow(s,8.)*.35+pow(s,60.)*.5)*sk;float dl=smoothstep(.9975,.9979,s);c=mix(c,vec3(1.,.98,.9),dl*lune);
   vec2 g=vec2(atan(n.x,n.z)*60.,y*90.);vec2 i=floor(g);float q=R(i);vec2 f=fract(g)-.5;c+=st*step(.965,q)*smoothstep(.22,.0,length(f))*clamp(y*4.,0.,1.)*(.4+.6*R(i+3.));gl_FragColor=vec4(c,1.);}`}));ciel.renderOrder=-10;ciel.frustumCulled=false;S.add(ciel);
  const sc=h=>{const c=new T.Color();c.setStyle(h,T.LinearSRGBColorSpace);return c};
  const X={T,S,cam,sun,rim,hem,pt,pt2,U,R,J,M,m:i=>M[i].debut,cible:new T.Vector3()};
  X.lumiere=(p)=>{X.L=p;U.h.value=sc(p.ciel[0]);U.m.value=sc(p.ciel[1]);U.b.value=sc(p.ciel[2]||p.ciel[1]);U.sc.value=sc(p.halo||'#ffffff');U.sk.value=p.hk??.6;U.st.value=p.etoiles||0;U.lune.value=p.lune||0;const d=new T.Vector3(...p.dir).normalize();U.sd.value.set(...(p.astre||p.dir));
    S.fog.color.set(p.brume?.[0]||p.ciel[1]);S.fog.near=p.brume?.[1]??40;S.fog.far=p.brume?.[2]??140;sun.color.set(p.soleil[0]);sun.intensity=p.soleil[1];sun.userData.d=d;rim.color.set(p.contre[0]);rim.intensity=p.contre[1];rim.position.set(...(p.contre[2]||[-d.x*8,5,-d.z*8]));hem.color.set(p.amb[0]);hem.groundColor.set(p.amb[1]);hem.intensity=p.amb[2];S.environmentIntensity=p.env??.5;VITRE.emissiveIntensity=p.vitres??.2;R.toneMappingExposure=p.expo??1;pt.intensity=0;pt2.intensity=0;X.zone([0,0,0],14)};
  X.zone=(c,r)=>{const q=sun.shadow.camera;q.left=q.bottom=-r;q.right=q.top=r;q.near=1;q.far=140;q.updateProjectionMatrix();sun.target.position.set(...c);sun.position.set(...c).addScaledVector(sun.userData.d,70);rim.target.position.set(...c)};
  X.point=(l,c,i,p,d=30)=>{l.color.set(c);l.intensity=i;l.position.set(...p);l.distance=d};
  X.vise=(p,c,fov=45,tremb=.12,t=0,roll=0)=>{cam.position.set(...p);cam.fov=fov;cam.up.set(Math.sin(roll),Math.cos(roll),0);X.cible.set(...c);cam.lookAt(X.cible);const k=tremb*Math.PI/180*2;cam.rotateX(noise(t*1.4,1)*k);cam.rotateY(noise(t*1.2,5)*k);cam.updateProjectionMatrix()};
  X.secousse=(t,t0,a=.25)=>{const u=t-t0;if(u<0||u>.6)return;const k=a*Math.exp(-u*7);cam.position.x+=Math.sin(u*95)*k;cam.position.y+=Math.cos(u*80)*k};
  await def.init(X);
  const plans=def.plans(X).sort((a,b)=>a.a-b.a);plans.forEach((p,i)=>p.b=plans[i+1]?.a??J.duree);X.plansListe=plans;
  const out=document.createElement('canvas');out.width=W;out.height=H;const x=out.getContext('2d',{willReadFrequently:true});const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};
  const[c1,x1]=mk(W/8,H/8),[c2,x2]=mk(W/8,H/8),[cf,xf]=mk(W/2,H/2);const grains=[0,1,2,3].map(k=>{const[c,g]=mk(256,256),d=g.createImageData(256,256),r=rng(k+1);for(let i=0;i<d.data.length;i+=4){const v=r()<.5?0:255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=r()*20}g.putImageData(d,0,0);return c});
  const RT=new T.WebGLRenderTarget(8,8);let cur=null;
  function image(t){const p=plans.findLast(q=>t>=q.a-1e-6)||plans[0],d=p.b-p.a,u=cl((t-p.a)/d),s=t-p.a;
    if(p!==cur){cur=p;X.flou=0;X.sujets=[];X.grade={};p.on?.(X)}
    X.noir=0;X.blanc=0;p.f(u,s,t,X);ciel.position.copy(cam.position);
    x.globalCompositeOperation='source-over';x.globalAlpha=1;x.filter='none';R.shadowMap.needsUpdate=true;
    if(X.flou&&X.sujets.length){const vis=X.sujets.map(o=>o.visible);cam.layers.set(0);R.setRenderTarget(RT);R.render(S,cam);R.setRenderTarget(null);   // ombres completes
      X.sujets.forEach(o=>o.visible=false);R.render(S,cam);xf.filter=`blur(${X.flou/2}px)`;xf.drawImage(R.domElement,-X.flou,-X.flou,W/2+X.flou*2,H/2+X.flou*2);xf.filter='none';x.imageSmoothingQuality='high';x.drawImage(cf,0,0,W,H);
      X.sujets.forEach((o,i)=>o.visible=vis[i]);const cache=S.children.filter(o=>o.visible&&!o.isLight&&!o.isDirectionalLight&&!(o.type=='Object3D')&&!X.sujets.includes(o)&&!contient(o,X.sujets));cache.forEach(o=>o.visible=false);const inner=[];X.sujets.forEach(o=>{let q=o;while(q.parent&&q.parent!==S){q.parent.children.forEach(z=>{if(z!==q&&z.visible&&!X.sujets.includes(z)){z.visible=false;inner.push(z)}});q=q.parent}});
      R.setClearColor(0,0);R.render(S,cam);x.drawImage(R.domElement,0,0);cache.forEach(o=>o.visible=true);inner.forEach(o=>o.visible=true)}
    else{const a=performance.now();R.render(S,cam);R.getContext().finish();const b=performance.now();x.drawImage(R.domElement,0,0);if(window.PROF)Object.assign(window.PROF,{gl:Math.round(b-a),lecture:Math.round(performance.now()-b),appels:R.info.render.calls,tri:R.info.render.triangles})}const pz=performance.now();
    const co=X.grade.contraste??X.L.grade?.contraste??.32;if(co){xf.globalAlpha=1;xf.drawImage(out,0,0,W/2,H/2);x.globalCompositeOperation='soft-light';x.globalAlpha=co;x.drawImage(cf,0,0,W,H);x.globalAlpha=1;x.globalCompositeOperation='source-over'}
    const G={halo:.3,vign:.34,...X.L.grade,...X.grade};
    x1.filter='brightness(.92) contrast(2.6)';x1.drawImage(out,0,0,W/8,H/8);x2.filter='blur(9px)';x2.drawImage(c1,0,0);x.globalCompositeOperation='screen';x.globalAlpha=G.halo;x.imageSmoothingQuality='high';x.drawImage(c2,0,0,W,H);x.globalAlpha=1;
    if(G.teinte){x.globalCompositeOperation=G.mode||'soft-light';x.fillStyle=G.teinte;x.fillRect(0,0,W,H)}
    if(G.mono){x.globalCompositeOperation='color';x.fillStyle=G.mono;x.globalAlpha=G.monoA??.6;x.fillRect(0,0,W,H);x.globalAlpha=1}
    x.globalCompositeOperation='multiply';const v=x.createRadialGradient(W/2,H*.46,H*.26,W/2,H*.5,H*.66);v.addColorStop(0,'rgba(255,255,255,1)');v.addColorStop(1,`rgba(${G.vc||'20,10,40'},1)`);x.globalAlpha=G.vign;x.fillStyle=v;x.fillRect(0,0,W,H);x.globalAlpha=1;x.globalCompositeOperation='source-over';
    x.globalAlpha=.55;const gr=grains[Math.floor(t*24)%4];x.fillStyle=x.createPattern(gr,'repeat');x.fillRect(0,0,W,H);x.globalAlpha=1;
    if(def.spin&&t<.21){const v0=1-cl(t/.2),e=v0*v0*v0;xf.drawImage(out,0,0,W/2,H/2);x.fillStyle='#000';const n=26;for(let i=0;i<n;i++){const k=i/(n-1),q=cl(e+(k-.5)*.42*e+0);x.save();x.translate(W/2,H/2);x.rotate(-75*q*Math.PI/180);const z=1.02+.55*q+.12*e;x.scale(z,z);x.globalAlpha=1/(i+1);x.drawImage(cf,-W/2,-H/2,W,H);x.restore()}x.globalAlpha=1}
    if(X.noir){x.fillStyle=`rgba(0,0,0,${X.noir})`;x.fillRect(0,0,W,H)}if(X.blanc){x.fillStyle=`rgba(255,255,255,${X.blanc})`;x.fillRect(0,0,W,H)}
    mots(t);if(window.PROF)window.PROF.post=Math.round(performance.now()-pz)}
  const contient=(o,l)=>l.some(s=>{let q=s;while(q){if(q===o)return true;q=q.parent}return false});
  function mots(t){let k=-1;for(let i=0;i<M.length;i++)if(M[i].debut<=t+.004)k=i;if(def.spin&&k<0&&t<.3)k=0;if(k<0)return;const w=M[k];if(t>w.fin+(M[k+1]?.45:.55)&&(!M[k+1]||M[k+1].debut-w.fin>.5))return;
    const s=w.mot.replace(/[«».,;!…]/g,'').trim();if(!s)return;const v=def.style=='ville',e=v?POP[Math.min(15,Math.floor((t-w.debut)*60+.01))]??1:1;let c=v?96:88;const f=z=>`800 ${z}px ${v?'Outfit':'OpenS'}`;x.font=f(c);const L=x.measureText(s).width;if(L>W*.8){c*=W*.8/L;x.font=f(c)}
    x.save();x.translate(W/2,H*(v?.695:.667));x.scale(e,e);x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';if(v){x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=12;x.shadowOffsetX=5;x.shadowOffsetY=7}x.strokeStyle='#000';x.lineWidth=c*(v?.26:.2);x.strokeText(s,0,0);x.shadowColor='transparent';x.fillStyle=v?'#E3FF0B':'#fff';x.fillText(s,0,0);x.restore()}
  window.X=X;window.DUREE=J.duree;window.PLANS=plans.map(p=>[p.a,p.b,p.n||'']);window.image=(t,q=.93)=>{image(t);return out.toDataURL('image/jpeg',q)};window.pret=1}
