const {chromium}=require('playwright');
const PAGES={'bach-fantasia-c-minor-bwv-906':['1.6','turn'],'mozart-rondo-sonata-c-major-k545':['1.4','sfp'],'chopin-nouvelle-etude-1-f-minor':['2.4','threefour']};
const OUT='/home/claude/pa/test/shots2';require('fs').mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});let fails=0;function ok(c,m){if(!c){fails++;console.log('  FAIL',m)}}
for(const w of [412,1280]){for(const [slug,[line,term]] of Object.entries(PAGES)){
 const ctx=await b.newContext({viewport:{width:w,height:w<500?915:1000},deviceScaleFactor:2,hasTouch:w<500,isMobile:w<500});const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e)));
 await pg.goto(`http://localhost:8765/analysis/${slug}.html`,{waitUntil:'networkidle'});
 // every lit line: does it show a peek?
 const L=await pg.evaluate(()=>JSON.parse(document.getElementById('lights').textContent));
 await pg.click('#go');await pg.waitForTimeout(400);
 for(const key of Object.keys(L)){const [ci,li]=key.split('.').map(Number);
  await pg.evaluate(([ci,li])=>{const d=JSON.parse(document.getElementById('clips').textContent);document.querySelectorAll('#parts button')[ci].click();const a=document.getElementById('go')._au;a.addEventListener('loadedmetadata',function f(){a.currentTime=d[ci].l[li].t0+0.4;a.removeEventListener('loadedmetadata',f)});},[ci,li]);
  await pg.waitForTimeout(1300);
  const r=await pg.evaluate(()=>({n:document.querySelectorAll('#cpk svg').length,lit:document.querySelectorAll('svg.pg .lit').length,txt:document.getElementById('txt').textContent.slice(0,50)}));
  ok(r.n>0,`${slug} line ${key} peek ${JSON.stringify(r)}`);
  if(key===line){await pg.evaluate(()=>document.getElementById('go')._au.pause());await pg.evaluate(()=>document.getElementById('cap').classList.add('on'));
   const box=await pg.$('.listen');await box.screenshot({path:`${OUT}/${slug}-${w}-lit.png`});await pg.evaluate(()=>document.getElementById('go')._au.play())}}
 await pg.evaluate(()=>document.getElementById('go')._au.pause());
 // open the term card from the list
 await pg.evaluate(t=>{document.querySelector('.chip[data-t="'+t+'"]').click()},term);await pg.waitForTimeout(500);
 await pg.screenshot({path:`${OUT}/${slug}-${w}-card.png`});
 ok(errs.length===0,'errors '+errs);
 await ctx.close();console.log(w,slug,'done')}}
await b.close();console.log(fails?'FAILS '+fails:'ALL OK')})();
