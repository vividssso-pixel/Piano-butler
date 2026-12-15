const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root='site';const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(f)){r.writeHead(404);return r.end()}const d=fs.readFileSync(f),ty={'.html':'text/html','.mp3':'audio/mpeg'}[path.extname(f)]||'x';const rg=q.headers.range;if(rg){const m=/bytes=(\d+)-(\d*)/.exec(rg);const s=+m[1],e=m[2]?+m[2]:d.length-1;r.writeHead(206,{'Content-Type':ty,'Content-Range':`bytes ${s}-${e}/${d.length}`,'Accept-Ranges':'bytes','Content-Length':e-s+1});return r.end(d.slice(s,e+1))}r.writeHead(200,{'Content-Type':ty,'Content-Length':d.length,'Accept-Ranges':'bytes'});r.end(d)}).listen(8766);
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const p=await b.newPage({viewport:{width:412,height:900}});await p.route(/googletagmanager/,r=>r.abort());
await p.goto('http://localhost:8766/learn/characters-preview.html');await p.click('#go');await p.waitForTimeout(800);
const n=await p.evaluate(()=>document.querySelectorAll('#sc li').length);let bad=0;
for(let i=0;i<n;i++){await p.evaluate(i=>{const l=document.querySelectorAll('#sc li')[i];document.getElementById('au').currentTime=+l.dataset.t+0.15},i);await p.waitForTimeout(400);
 const j=await p.evaluate(()=>[].indexOf.call(document.querySelectorAll('#sc li'),document.querySelector('#sc li.on')));if(j!==i){bad++;console.log('line',i,'lit',j)}}
const dur=await p.evaluate(()=>document.getElementById('au').duration);console.log('lines',n,'mismatch',bad,'duration',dur.toFixed(1));
await p.evaluate(()=>{document.getElementById('au').currentTime=42});await p.waitForTimeout(300);await p.screenshot({path:'clip-412.png'});
await b.close();srv.close()})();
