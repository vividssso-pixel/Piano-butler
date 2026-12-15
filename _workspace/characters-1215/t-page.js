const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root=process.argv[2];
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);const f=path.join(root,u);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}
 const d=fs.readFileSync(f),ty={'.html':'text/html','.mp3':'audio/mpeg','.woff2':'font/woff2'}[path.extname(f)]||'application/octet-stream';
 const rg=q.headers.range;if(rg){const m=/bytes=(\d+)-(\d*)/.exec(rg);const s=+m[1],e=m[2]?+m[2]:d.length-1;r.writeHead(206,{'Content-Type':ty,'Content-Range':`bytes ${s}-${e}/${d.length}`,'Accept-Ranges':'bytes','Content-Length':e-s+1});return r.end(d.slice(s,e+1))}
 r.writeHead(200,{'Content-Type':ty,'Content-Length':d.length,'Accept-Ranges':'bytes'});r.end(d)}).listen(8765);
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});let ok=true;
for(const w of [320,412,1280]){const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:w==1280?1:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/googletagmanager/,r=>r.abort());
 await p.goto('http://localhost:8765/learn/characters-preview.html');
 const sw=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
 const robots=await p.evaluate(()=>document.querySelector('meta[name=robots]').content);
 await p.click('#go');await p.waitForTimeout(1500);
 await p.evaluate(()=>{const a=document.getElementById('au');a.currentTime=28;});await p.waitForTimeout(700);
 const lit=await p.evaluate(()=>{const e=document.querySelector('#sc li.on');return e?e.textContent.slice(0,60):null});
 const t=await p.evaluate(()=>document.getElementById('au').currentTime);
 console.log(w,'scroll',sw,'robots',robots,'lit@28',lit,'t',t.toFixed(1),'errors',errs);
 if(sw>0||errs.length||!lit||!lit.startsWith('Mr Bach'))ok=false;
 await p.evaluate(()=>document.getElementById('au').pause());
 await p.screenshot({path:`shot-${w}.png`,fullPage:true});await p.close()}
console.log(ok?'ALL OK':'FAIL');await b.close();srv.close()})();
