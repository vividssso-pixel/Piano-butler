const {chromium}=require('playwright');const fs=require('fs');const SITE='http://localhost:8767';
const M=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();let bad=0;
for(const m of M)for(const w of [390,1280]){const c=await b.newContext({viewport:{width:w,height:900}});const p=await c.newPage();const e=[],miss=[];
p.on('pageerror',x=>e.push(x.message));p.on('response',r=>{if(r.status()>=400&&r.url().startsWith(SITE))miss.push(r.url())});
await p.route(/googletagmanager|fonts\.g/,r=>r.abort());
await p.goto(SITE+'/'+m.page+'?from=test');await p.waitForTimeout(400);
await p.evaluate(()=>window.scrollTo(0,document.body.scrollHeight));await p.waitForTimeout(300);
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
const broken=await p.$$eval('img',x=>x.filter(i=>!(i.complete&&i.naturalWidth)).map(i=>i.src));
const robots=await p.$eval('meta[name=robots]',x=>x.content);
const before=await p.evaluate(()=>window.dataLayer.length);
await p.evaluate(()=>{document.querySelectorAll('a').forEach(a=>a.addEventListener('click',ev=>ev.preventDefault()))});
await p.click('a.btn');const d=await p.evaluate(n=>[].slice.call(window.dataLayer,n).map(a=>[].slice.call(a)),before);
const dl=d.filter(a=>a[0]==='event'&&a[1]==='download');
if(sw>w||e.length||miss.length||broken.length||dl.length!==1||!robots.includes('noindex'))bad++;
console.log(m.page,w,'scrollW',sw,'robots',robots,'err',e.join('|'),'404',miss.join(','),'img',broken.length,'dl',JSON.stringify(dl.map(x=>x[2])));
await p.evaluate(()=>window.scrollTo(0,0));await p.screenshot({path:'shot-'+m.slug+'-'+w+'.png',fullPage:true});await c.close();}
await b.close();console.log(bad?'FAILED '+bad:'ALL OK');})();
