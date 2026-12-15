const {chromium}=require('playwright');
const pages=['bach-fantasia-c-minor-bwv-906','mozart-rondo-sonata-c-major-k545','chopin-nouvelle-etude-1-f-minor'];
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});let bad=0;
for(const w of [390,1280])for(const s of pages){
 const ctx=await b.newContext({viewport:{width:w,height:900},deviceScaleFactor:w===390?2:1});const pg=await ctx.newPage();const errs=[];const nf=[];
 pg.on('pageerror',e=>errs.push(String(e)));pg.on('response',r=>{if(r.status()>=400&&!/googletagmanager/.test(r.url()))nf.push(r.status()+' '+r.url())});
 await pg.route(/googletagmanager/,r=>r.fulfill({status:200,body:''}));
 await pg.goto(`http://localhost:8765/analysis/${s}.html`);await pg.waitForTimeout(800);
 const r=await pg.evaluate(()=>{const t=document.body.innerText;return{robots:document.querySelector('meta[name=robots]').content,
  sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,
  imgs:[...document.images].map(i=>i.complete&&i.naturalWidth>0),
  bad:(t.match(/\b(AMEB|ABRSM|Trinity|Grade|Series|viva|exam|syllabus)\b/gi)||[]),
  h2:[...document.querySelectorAll('h2')].map(h=>h.textContent)}});
 // lazy images: scroll through
 await pg.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,80))}scrollTo(0,0)});await pg.waitForTimeout(500);
 const imgs=await pg.evaluate(()=>[...document.images].every(i=>i.complete&&i.naturalWidth>0));
 // play clip 1
 await pg.click('#pl li:first-child button');await pg.waitForTimeout(4500);
 const say1=await pg.evaluate(()=>({t:document.getElementById('say').innerText,w:document.querySelector('#pl .prog i').style.width}));
 await pg.waitForTimeout(8000);const say2=await pg.evaluate(()=>document.getElementById('say').innerText);
 await pg.click('#pl li:first-child button');
 // example
 await pg.click('.ex .play');await pg.waitForTimeout(1200);const exb=await pg.evaluate(()=>document.querySelector('.ex .play').textContent);
 await pg.click('.ex .play');
 // moving
 const mv=await pg.evaluate(async()=>{const s=document.querySelector('.strip div.lit');const h=document.querySelector('#lh'),t=document.querySelector('#mv-threefour .rn');
   const a=h?h.getAttribute('transform'):t?document.querySelectorAll('#mv-threefour [fill="#e4572e"]').length:null;await new Promise(r=>setTimeout(r,700));
   const b=h?h.getAttribute('transform'):t?[...document.querySelectorAll('#mv-threefour .cell')].findIndex(c=>c.getAttribute('fill')==='#e2e1ec'):null;return{strip:!!s,a,b}});
 const ok=r.robots==='noindex, nofollow'&&r.sw<=r.cw&&imgs&&!r.bad.length&&!errs.length&&!nf.length&&say1.t.length>10&&say1.w!=='0px'&&say1.w!==''&&say2!==say1.t&&/Stop/.test(exb)&&mv.strip;
 if(!ok)bad++;
 console.log(w,s,ok?'OK':'FAIL',JSON.stringify({robots:r.robots,sw:r.sw,cw:r.cw,imgs,bad:r.bad,errs,nf,say1,say2:say2.slice(0,60),exb,mv}));
 await pg.screenshot({path:`shots/${s}-${w}-top.png`});
 await pg.screenshot({path:`shots/${s}-${w}-full.png`,fullPage:true});
 await ctx.close()}
await b.close();console.log(bad?'SOME FAIL':'ALL OK')})();
