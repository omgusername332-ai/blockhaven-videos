// usage: node channel_art.js [outdir] -> pfp_raw.png (800x800) + banner_raw.png (2560x1440); then python3 channel_art.py adds the title text
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root=__dirname,out=process.argv[2]||path.join(root,'out','channel_art');fs.mkdirSync(out,{recursive:true});
const srv=http.createServer((q,s)=>{const p=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html':p.endsWith('.json')?'application/json':'text/javascript'});s.end(d)})}).listen(0);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const [name,w,h] of [['pfp',800,800],['banner',2560,1440]]){const pg=await b.newPage({viewport:{width:w,height:h}});pg.on('pageerror',e=>console.log('ERR',e.message));
  await pg.goto(`http://localhost:${srv.address().port}/engine.html?story=_${name}&w=${w}&h=${h}&png=1&sm=4096`);await pg.waitForFunction('window.__ready');
  const d=await pg.evaluate(()=>window.renderAt(1.2));fs.writeFileSync(path.join(out,name+'_raw.png'),Buffer.from(d.split(',')[1],'base64'));await pg.close();console.log(name,'ok');}
 await b.close();srv.close();})();
