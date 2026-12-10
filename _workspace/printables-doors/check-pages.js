// Checks every item page at 390 and 1280 px: node check-pages.js <site url> [fonts css] [shots dir]
const {chromium}=require('playwright');const fs=require('fs');const [SITE,FONTS,SHOTS]=process.argv.slice(2);
const INV=JSON.parse(fs.readFileSync(__dirname+'/inventory.json'));
(async()=>{const b=await chromium.launch();let bad=0;
const pages=[...INV.singles.map(s=>['printables/'+s.page+'.html',s.item]),['printables/chords.html','chords'],['printables.html?preview=1',null]];
for(const [u,item] of pages)for(const w of [390,1280]){const c=await b.newContext({viewport:{width:w,height:900},deviceScaleFactor:1});const p=await c.newPage();const e=[],miss=[];
p.on('pageerror',x=>e.push(x.message));p.on('response',r=>{if(r.status()>=400&&r.url().startsWith(SITE))miss.push(r.url())});
if(FONTS)await p.route(/fonts\.googleapis/,r=>r.fulfill({body:fs.readFileSync(FONTS),contentType:'text/css'}));await p.route(/googletagmanager/,r=>r.abort());
await p.goto(SITE+'/'+u+(u.includes('?')?'&':'?')+'from=test');await p.waitForTimeout(500);
await p.evaluate(()=>window.scrollTo(0,document.body.scrollHeight));await p.waitForTimeout(400);
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
const broken=await p.$$eval('img',x=>x.filter(i=>i.offsetParent&&!(i.complete&&i.naturalWidth)).length);
let evs='-';
if(item){const before=await p.evaluate(()=>window.dataLayer.length);
  await p.evaluate(()=>{document.querySelectorAll('a').forEach(a=>a.addEventListener('click',ev=>ev.preventDefault()))});
  await p.click('a.btn, a#book');const d=await p.evaluate(n=>[].slice.call(window.dataLayer,n).map(a=>[].slice.call(a)),before);
  const dl=d.filter(a=>a[0]==='event'&&a[1]==='download');evs=dl.length+':'+(dl[0]?dl[0][2].item+'|'+dl[0][2].from_page+'|'+dl[0][2].from:'');
  if(dl.length!==1||dl[0][2].item!==item)bad++;}
if(sw>w||e.length||miss.length||broken)bad++;
console.log(u,w,'scrollW',sw,'err',e.length,'404',miss.length,'img',broken,'download',evs);
if(SHOTS&&['printables/key-signatures-chart.html','printables/italian-music-terms.html','printables/chords.html','printables.html?preview=1'].includes(u))await p.screenshot({path:SHOTS+'/'+u.replace(/[\/?=.]/g,'_')+'-'+w+'.png',fullPage:true});
await c.close();}
await b.close();console.log(bad?'FAILED '+bad:'ALL OK');})();
