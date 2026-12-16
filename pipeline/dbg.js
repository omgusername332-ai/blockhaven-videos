// usage: node dbg.js <story> <t1,t2,...> -> scratch/dbg.jpg ; prints camera
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const name=process.argv[2],ts=process.argv[3].split(',').map(Number),root=__dirname,outp=process.argv[4]||(process.env.SCR||require('os').tmpdir())+'/dbg.jpg';
const srv=http.createServer((q,s)=>{const p=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html':p.endsWith('.json')?'application/json':'text/javascript'});s.end(d)})}).listen(0);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:270,height:480}});pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>console.log(m.text()));
 await pg.addInitScript(()=>{window.__resLog=1});await pg.goto(`http://localhost:${srv.address().port}/${process.env.ENGINE||"engine.html"}?story=${name}&w=270&h=480${process.env.EXTRA||""}`);await pg.waitForFunction('window.__ready');
 const files=[];for(const [i,t] of ts.entries()){const d=await pg.evaluate(t=>window.renderAt(t),t);const fn=(process.env.SCR||require('os').tmpdir())+`/d_${i}.jpg`;fs.writeFileSync(fn,Buffer.from(d.split(',')[1],'base64'));files.push(fn);console.log(t,JSON.stringify(await pg.evaluate(()=>{const d=window.__dbg;return [d.scene,d.pp.map(v=>+v.toFixed(2)),d.lk.map(v=>+v.toFixed(2)),d.acts]})));}
 await b.close();srv.close();execFileSync('python3',[path.join(root,'tile.py'),outp,String(Math.min(8,files.length)),...files]);console.log('ok');})();
