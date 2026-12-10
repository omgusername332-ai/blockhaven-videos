// usage: node preview.js <story> -> out/<story>/preview.jpg (one frame from the middle of each scene)
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const name=process.argv[2],root=__dirname,out=path.join(root,'out',name);fs.mkdirSync(out,{recursive:true});
const st=JSON.parse(fs.readFileSync(path.join(root,'stories',name+'.json'),'utf8'));st.scenes.forEach(s=>{if(!s.dur)s.dur=+(s.text.split(/\s+/).length*0.36+1).toFixed(2);});
const srv=http.createServer((q,s)=>{const p=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html':p.endsWith('.json')?'application/json':'text/javascript'});s.end(d)})}).listen(0);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:270,height:480}});pg.on('pageerror',e=>console.log('ERR',e.message));
 await pg.goto(`http://localhost:${srv.address().port}/${process.env.ENGINE||"engine.html"}?story=${name}&w=270&h=480`);await pg.waitForFunction('window.__ready');
 let acc=0;const files=[];
 for(const [i,sc] of st.scenes.entries()){for(const f of [0.3,0.8]){const d=await pg.evaluate(t=>window.renderAt(t),acc+sc.dur*f);const fn=path.join(out,`pv_${i}_${f}.jpg`);fs.writeFileSync(fn,Buffer.from(d.split(',')[1],'base64'));files.push(fn);}acc+=sc.dur;}
 await b.close();srv.close();
 execFileSync('python3',[path.join(root,'tile.py'),path.join(out,'preview.jpg'),'8',...files]);
 execFileSync('python3',['-c',`from PIL import Image;i=Image.open('${path.join(out,'preview.jpg')}');i.resize((i.width*6//10,i.height*6//10)).save('${path.join(out,'preview_s.jpg')}',quality=80)`]);console.log('preview',path.join(out,'preview.jpg'));})();
