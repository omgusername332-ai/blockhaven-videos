// usage: node make_video.js <story-name> [fps]
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path'),{spawn,execFileSync}=require('child_process');
const name=process.argv[2],FPS=+process.argv[3]||30,root=__dirname,out=path.join(root,'out',name);fs.mkdirSync(out,{recursive:true});
const story=JSON.parse(fs.readFileSync(path.join(root,'stories',name+'.json'),'utf8'));
const types={'.html':'text/html','.js':'text/javascript','.json':'application/json'};
const srv=http.createServer((q,s)=>{const p=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'Content-Type':types[path.extname(p)]||'application/octet-stream'});s.end(d)})}).listen(0);
(async()=>{const port=srv.address().port;
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:720,height:1280}});pg.on('pageerror',e=>console.log('ERR',e.message));
 await pg.goto(`http://localhost:${port}/engine.html?story=${name}&w=720&h=1280`);await pg.waitForFunction('window.__ready',null,{timeout:120000});
 const total=await pg.evaluate('window.__total');const N=Math.round(total*FPS);
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',path.join(out,'raw.mp4')]);
 const t0=Date.now();
 for(let i=0;i<N;i++){const d=await pg.evaluate(t=>window.renderAt(t),i/FPS);const buf=Buffer.from(d.split(',')[1],'base64');if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%60==0)console.log(`frame ${i}/${N} ${((Date.now()-t0)/1000).toFixed(0)}s`);}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();srv.close();
 // thumbnail frame
 console.log('frames done',total);
})();
