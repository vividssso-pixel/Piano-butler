// Prints every Reference sheet from inventory.json with its own foot line (?item=<page>): node make-sheet-pdfs.js <site url> <out dir> [react dir] [fonts css]
const {chromium}=require('playwright');const fs=require('fs');
const [SITE,OUT,R,FONTS]=process.argv.slice(2);const S=JSON.parse(fs.readFileSync(__dirname+'/inventory.json')).singles.filter(x=>x.ref_pages&&(!process.env.ONLY||process.env.ONLY.split(',').includes(x.slug)));
(async()=>{const b=await chromium.launch();fs.mkdirSync(OUT,{recursive:true});
for(const s of S){const p=await b.newPage({viewport:{width:900,height:1200}});const e=[];p.on('pageerror',x=>e.push(x.message));
if(R){await p.route(/cdnjs.*react-dom/,r=>r.fulfill({body:fs.readFileSync(R+'react-dom/umd/react-dom.production.min.js'),contentType:'text/javascript'}));
await p.route(/cdnjs.*\/react\.production/,r=>r.fulfill({body:fs.readFileSync(R+'react/umd/react.production.min.js'),contentType:'text/javascript'}));}
if(FONTS)await p.route(/fonts\.googleapis/,r=>r.fulfill({body:fs.readFileSync(FONTS),contentType:'text/css'}));
await p.route(/googletagmanager|supabase/,r=>r.abort());
await p.goto(SITE+'/drills.html?print=1&book=reference'+(typeof s.ref_pages==='string'?'&secs='+encodeURIComponent(s.ref_pages):'&sheet='+s.ref_pages.join(','))+'&item='+s.page);await p.waitForTimeout(4000);
const n=await p.$$eval('[data-ref-page]',x=>x.length), f=await p.$$eval('[data-sheet-foot]',x=>x.length);
// does the foot line sit on top of the page's content?
const hit=await p.evaluate(()=>[...document.querySelectorAll('[data-ref-page]')].map(pg=>{const f=pg.querySelector('[data-sheet-foot]').getBoundingClientRect();let low=0;pg.querySelectorAll('.bk-body *').forEach(el=>{if(!el.children.length&&el.textContent.trim()){const r=el.getBoundingClientRect();if(r.height)low=Math.max(low,r.bottom)}});return Math.round(f.top-low)}));
await p.pdf({path:OUT+'/'+s.slug+'.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
console.log(s.slug,n,f,'gap px',hit.join(','),e.slice(0,1));await p.close();}
await b.close();})();
