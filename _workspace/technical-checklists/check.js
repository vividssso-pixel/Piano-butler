// node check.js <made.json>   against the site served on :8767, at 390 and 1280 px: no page error, no 404, no sideways scroll,
// no broken picture; the Download button opens the site's viewer (view.html?f=sheets/<name>.pdf, as d549cdb) and that PDF is there.
// 21 Dec 2026: the blank sheet's page too (made.json blank:true); a picture of every page at both widths (shot-<slug>-<w>.png).
const {chromium}=require('playwright');const fs=require('fs');const SITE='http://localhost:8767';
const M=JSON.parse(fs.readFileSync(''+(process.argv[2]||'out/made.json')+''));
(async()=>{const b=await chromium.launch();let bad=0;
for(const m of M)for(const w of [390,1280]){const c=await b.newContext({viewport:{width:w,height:900}});const p=await c.newPage();const e=[],miss=[];
p.on('pageerror',x=>e.push(x.message));p.on('response',r=>{if(r.status()>=400&&r.url().startsWith(SITE))miss.push(r.url())});
await p.route(/googletagmanager|fonts\.g/,r=>r.abort());
await p.goto(SITE+'/'+m.page+'?from=test');await p.waitForTimeout(400);
await p.evaluate(()=>window.scrollTo(0,document.body.scrollHeight));await p.waitForTimeout(400);
await p.evaluate(()=>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r}))));
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
const broken=await p.$$eval('img',x=>x.filter(i=>!(i.complete&&i.naturalWidth)).map(i=>i.src));
const href=await p.$eval('a.btn',a=>a.getAttribute('href'));
const okView=href==='view.html?f=sheets/'+m.name+'.pdf&from='+m.page.replace(/^printables\//,'').replace(/\.html$/,'');
const pdf=await c.request.get(SITE+'/printables/pdf/sheets/'+m.name+'.pdf');const okPdf=pdf.status()===200;
const robots=await p.$eval('meta[name=robots]',x=>x.content).catch(()=>'none');
if(sw>w||e.length||miss.length||broken.length||!okView||!okPdf||robots!=='noindex, nofollow')bad++;
console.log(m.page,w,'scrollW',sw,'err',e.join('|'),'404',miss.join(','),'img',broken.length,'view',okView,'pdf',okPdf,'robots',robots);
await p.screenshot({path:'shot-'+m.slug+'-'+w+'.png',fullPage:true});await c.close();}
await b.close();console.log(bad?'FAILED '+bad:'ALL OK');})();
