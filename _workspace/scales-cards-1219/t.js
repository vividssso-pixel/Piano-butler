const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http'),crypto=require('crypto');
const T={html:'text/html',css:'text/css',js:'text/javascript',jpg:'image/jpeg',png:'image/png',webp:'image/webp',svg:'image/svg+xml',woff2:'font/woff2'};
http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':T[f.split('.').pop()]||'text/plain'});r.end(d||'')})}).listen(8790);
let css='';for(const [p,n,ws] of [['inter','Inter',[400,500,600,700,800]],['playfair-display','Playfair Display',[700,800,900]]])for(const w of ws)css+=`@font-face{font-family:'${n}';font-weight:${w};src:url(http://localhost:8790/node_modules/@fontsource/${p}/files/${p}-latin-${w}-normal.woff2)}`;
(async()=>{const b=await chromium.launch();let bad=0;
for(const f of ['printables.html','printables/scales.html','printables-groups-preview.html'])for(const w of [320,390,412,1280]){const res={};
for(const v of ['before','after']){const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route(/googleapis.com\/css/,r=>r.fulfill({contentType:'text/css',body:css,headers:{'access-control-allow-origin':'*'}}));await p.route(/googletagmanager/,r=>r.abort());
await p.route(u=>u.port==='8790'&&!/^\/(before|after|node_modules)/.test(u.pathname),r=>r.continue({url:r.request().url().replace('8790/','8790/'+v+'/')}));
await p.goto(`http://localhost:8790/${v}/${f}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
res[v]=await p.evaluate(()=>{const o=[...document.querySelectorAll('.bl')].filter(e=>/all 12 (majors|minors)/.test(e.textContent)&&e.offsetParent).map(e=>{const r=document.createRange();r.selectNodeContents(e);const ls={};for(const n of e.childNodes)if(n.nodeType==3)for(let i=0;i<n.length;i++){r.setStart(n,i);r.setEnd(n,i+1);const t=Math.round(r.getBoundingClientRect().top);ls[t]=(ls[t]||'')+n.data[i]}return Object.values(ls)});
// everything outside the two lines: the box of every element
const box=[...document.querySelectorAll('body *')].filter(e=>e.tagName!='BR').map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(x=>Math.round(x*2)/2).join()});
return {lines:o,box,isbl:[...document.querySelectorAll('body *')].filter(e=>e.tagName!='BR').map(e=>e.classList.contains('bl')),sw:document.documentElement.scrollWidth}});res[v].errs=errs;
if(w==390||w==1280){const c=p.locator('.bl',{hasText:'all 12 majors'}).first();const s=await c.evaluateHandle(e=>{let x=e;while(x&&!/(^| )(sh|bk|card)( |$)/.test(x.className))x=x.parentElement;return (x&&x.parentElement)||e.parentElement});await s.asElement().screenshot({path:`${v}-${f.replace(/\W/g,'_')}-${w}.png`}).catch(e=>console.log(e.message));}
await p.close()}
const mv=res.before.box.map((x,i)=>i).filter(i=>res.before.box[i]!==res.after.box[i]&&!res.after.isbl[i]);const moved=mv.length;const ok=res.after.lines.length==2&&res.after.lines.every(l=>l.length==2)&&res.after.sw<=w&&!res.after.errs.length&&res.before.box.length==res.after.box.length;if(!ok||moved)bad++;
console.log(f,w,ok?'ok':'BAD','moved',moved,JSON.stringify(res.before.lines),'->',JSON.stringify(res.after.lines))}
console.log(bad?'CHECK '+bad:'ALL OK');await b.close();process.exit()})()
