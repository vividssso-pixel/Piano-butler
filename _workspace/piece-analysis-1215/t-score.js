const {chromium}=require('playwright');
const PAGES=['bach-fantasia-c-minor-bwv-906','mozart-rondo-sonata-c-major-k545','chopin-nouvelle-etude-1-f-minor'];
const SHOT=process.argv[2]||'/home/claude/pa/test/shots'; require('fs').mkdirSync(SHOT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});let fails=0;
function ok(c,m){if(!c){fails++;console.log('  FAIL',m)}}
for(const w of [390,1280]){for(const slug of PAGES){
 const ctx=await b.newContext({viewport:{width:w,height:w<500?844:900},deviceScaleFactor:1,hasTouch:w<500,isMobile:w<500});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e)));
 const bad=[];pg.on('response',r=>{if(r.status()>=400&&!/gtag|googletag/.test(r.url()))bad.push(r.status()+' '+r.url())});
 await pg.goto(`http://localhost:8765/analysis/${slug}.html`,{waitUntil:'networkidle'});
 console.log(w,slug);
 const r=await pg.evaluate(()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,robots:document.querySelector('meta[name=robots]').content,
   exam:/\b(AMEB|ABRSM|Trinity|examiner|exam|grade \d|syllabus)\b/i.test(document.body.innerText),
   imgs:[...document.querySelectorAll('svg.pg image')].length, spots:document.querySelectorAll('svg.pg .sp').length,
   tms:document.querySelectorAll('.tm').length,bms:document.querySelectorAll('.bm').length,cap:getComputedStyle(document.getElementById('cap')).display}));
 console.log('  ',JSON.stringify(r));
 ok(r.sw<=r.iw,'sideways scroll');ok(/noindex/.test(r.robots),'robots');ok(!r.exam,'exam word');ok(r.cap==='none','caption hidden before play');
 // open all pages, count spots and bars
 if(await pg.$('#more')){await pg.click('#more');await pg.waitForTimeout(300)}
 const nsp=await pg.evaluate(()=>[document.querySelectorAll('svg.pg .sp').length,JSON.parse(document.getElementById('score-data').textContent).spots.length,document.querySelectorAll('svg.pg text.bn').length]);
 console.log('  spots drawn/data, bar numbers',nsp);ok(nsp[0]===nsp[1],'all spots drawn');
 // every term button has a card and every bars button resolves
 const chk=await pg.evaluate(()=>{const C=JSON.parse(document.getElementById('cards').textContent),S=JSON.parse(document.getElementById('score-data').textContent);
   const miss=[...document.querySelectorAll('[data-t]')].map(e=>e.getAttribute('data-t')).filter(k=>!C[k]);
   const allb=new Set();S.sys.forEach(s=>s.bars.forEach(x=>allb.add(x)));
   const badb=[...document.querySelectorAll('.bm')].map(e=>e.getAttribute('data-b')).filter(s=>{const m=s.split('-').map(Number);return !allb.has(m[0])||!allb.has(m[m.length-1])});
   return {miss,badb}});
 ok(chk.miss.length===0,'cards missing '+chk.miss);ok(chk.badb.length===0,'bars missing '+chk.badb);
 // tap a numbered spot on the score
 await pg.evaluate(()=>window.scrollTo(0,document.getElementById('score').offsetTop));
 const sp=await pg.$('svg.pg .sp');await sp.click();await pg.waitForTimeout(400);
 const sh=await pg.evaluate(()=>({on:document.getElementById('sh').classList.contains('on'),h:document.getElementById('shh').textContent,pk:document.querySelectorAll('#spk svg').length}));
 console.log('  spot card',JSON.stringify(sh));ok(sh.on&&sh.pk>0,'spot card with peek');
 await pg.screenshot({path:`${SHOT}/${slug}-${w}-spotcard.png`});
 await pg.click('#shx');
 // a term in the text with a sound
 const tm=await pg.$$('.tm');let played=false;
 for(const t of tm){const k=await t.getAttribute('data-t');const has=await pg.evaluate(k=>{const c=JSON.parse(document.getElementById('cards').textContent)[k];return !!(c.sound&&!c.sound.ex)},k);
  if(has){await t.scrollIntoViewIfNeeded();await t.click();await pg.waitForTimeout(300);const pb=await pg.$('#shc .snd .play');await pb.click();await pg.waitForTimeout(1200);
   played=await pg.evaluate(()=>document.querySelector('#shc .snd .play').getAttribute('aria-pressed')==='true');
   await pg.screenshot({path:`${SHOT}/${slug}-${w}-termcard.png`});await pg.click('#shx');break}}
 ok(played,'term sound plays');
 // bars button
 const bm=await pg.$('.lst .bm, .bar .bm, p .bm');if(bm){await bm.scrollIntoViewIfNeeded();await bm.click();await pg.waitForTimeout(300);
  const n=await pg.evaluate(()=>document.querySelectorAll('#spk svg').length);ok(n>0,'bars peek');await pg.screenshot({path:`${SHOT}/${slug}-${w}-bars.png`});await pg.click('#shx')}
 // listen: play and jump to a lit line
 await pg.evaluate(()=>window.scrollTo(0,0));await pg.click('#go');await pg.waitForTimeout(1500);
 const pl=await pg.evaluate(()=>({cap:getComputedStyle(document.getElementById('cap')).display,txt:document.getElementById('txt').textContent}));
 console.log('  playing',JSON.stringify(pl).slice(0,140));ok(pl.cap==='block'&&pl.txt.length>0,'caption shows while playing');
 const L=await pg.evaluate(()=>JSON.parse(document.getElementById('lights').textContent));const key=Object.keys(L).find(k=>L[k].some(x=>!x.startsWith('b:')))||Object.keys(L)[0];
 const [ci,li]=key.split('.').map(Number);
 await pg.evaluate(([ci,li])=>{document.querySelectorAll('#parts button')[ci].click()},[ci,li]);await pg.waitForTimeout(800);
 await pg.evaluate(([ci,li])=>{const d=JSON.parse(document.getElementById('clips').textContent);const a=[...document.querySelectorAll('audio')];},[ci,li]);
 // seek through the page's own audio element: find it via the play event hook
 const seek=await pg.evaluate(([ci,li])=>{const d=JSON.parse(document.getElementById('clips').textContent);return d[ci].l[li].t0+0.3},[ci,li]);
 await pg.evaluate(t=>{window.__seekT=t},seek);
 await pg.evaluate(()=>{for(const a of window.__auds||[]){}});
 await pg.waitForTimeout(200);
 await pg.evaluate(()=>window.scrollTo(0,0));
 console.log('  errors',errs.length,errs.slice(0,2),'bad',bad.slice(0,3));ok(errs.length===0,'page errors');ok(bad.length===0,'failed requests');
 await pg.screenshot({path:`${SHOT}/${slug}-${w}-top.png`});
 await ctx.close();}}
await b.close();console.log(fails?`FAILS ${fails}`:'ALL OK');})();
