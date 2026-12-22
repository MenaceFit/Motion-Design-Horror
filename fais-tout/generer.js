// node generer.js [dossier_sortie] [filtre]   ->   une video 1080x1920 de 8 s par phrase de phrases.json
const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs'),path=require('path');
const out=path.resolve(process.argv[2]||'videos'),filtre=process.argv[3]||'',FPS=30,DUREE=8;
(async()=>{fs.mkdirSync(out,{recursive:true});
 const L=JSON.parse(fs.readFileSync(path.join(__dirname,'phrases.json'))).filter(v=>v.id.includes(filtre));
 const b=await chromium.launch(),file=[...L];
 await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage();await p.goto('file://'+path.join(__dirname,'scene.html'));await p.evaluate(()=>document.fonts.ready);
  for(let v;v=file.shift();){const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-crf','18','-preset','veryfast','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:a','aac','-movflags','+faststart',path.join(out,v.id+'.mp4')],{stdio:['pipe','inherit','inherit']});
   const fin=new Promise((r,j)=>f.on('close',k=>k?j(Error('ffmpeg '+k)):r()));
   for(let i=0;i<FPS*DUREE;i++){const d=await p.evaluate(([v,t])=>image(v,t),[v,i/FPS]);if(!f.stdin.write(Buffer.from(d.slice(23),'base64')))await new Promise(r=>f.stdin.once('drain',r))}
   f.stdin.end();await fin;console.log(v.id)}}));
 await b.close()})().catch(e=>{console.error(e);process.exit(1)});
