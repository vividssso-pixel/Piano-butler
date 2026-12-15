// Checks THE MODEL page (16 Dec 2026) in Chromium at 390 (touch) and 1280, with real playback:
// node serve.js <site> 8765 &  node t-model.js [shots dir]
const {chromium}=require('playwright');const fs=require('fs');
const URL='http://localhost:8765/analysis/mozart-rondo-sonata-c-major-k545.html';const OUT=process.argv[2]||'/tmp/shots';fs.mkdirSync(OUT,{recursive:true});
let bad=0;function ok(c,m){console.log((c?'ok  ':'FAIL')+' '+m);if(!c)bad++}
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
for(const [w,h,touch] of [[390,844,true],[1280,900,false]]){
 const p=await b.newPage({viewport:{width:w,height:h},hasTouch:touch,isMobile:touch,deviceScaleFactor:touch?2:1});const errs=[],fails=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('requestfailed',r=>{if(!/googletagmanager|pf\.woff2/.test(r.url()))fails.push(r.url())});
 p.on('response',r=>{if(r.status()>=400&&!/pf\.woff2|learn\/|favicon/.test(r.url()))fails.push(r.status()+' '+r.url())});
 await p.goto(URL,{waitUntil:'load'});await p.waitForTimeout(600);
 const W=`[${w}]`;
 ok(await p.$eval('meta[name=robots]',m=>m.content)==='noindex, nofollow',W+' robots noindex, nofollow');
 ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),W+' no sideways scroll');
 const txt=await p.evaluate(()=>document.body.innerText);ok(!/examiner|exam\b|AMEB|ABRSM|Trinity|grade/i.test(txt),W+' no exam word');
 ok(await p.$$eval('article.pc',a=>a.length)===14,W+' 14 pieces');
 // every excerpt picture loads
 await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await p.waitForTimeout(1500);
 ok(await p.$$eval('.ex img',a=>a.every(i=>i.complete&&i.naturalWidth>0)),W+' every score excerpt loads');
 ok(await p.$$eval('.roll',a=>a.every(s=>s.querySelectorAll('rect').length>0)),W+' every picture has notes');
 // piece 3: Listen lights the bars and the notes, in time
 for(const pid of ['p1','p3','p14']){
  await p.$eval('#'+pid,e=>e.scrollIntoView());await p.click(`#${pid} .play`);await p.waitForTimeout(2600);
  const st=await p.evaluate(id=>{const a=document.getElementById(id);return{lt:[...a.querySelectorAll('.lt')].filter(x=>x.style.display==='block').length,
   ph:a.querySelector('.rph').getAttribute('opacity'),bright:[...a.querySelectorAll('rect.nt')].filter(r=>r.getAttribute('opacity')==='1').length,
   done:[...a.querySelectorAll('rect.nt')].filter(r=>r.getAttribute('opacity')==='.3').length,btn:a.querySelector('.play').textContent}},pid);
  ok(st.lt===1&&st.ph==='1'&&st.done>0&&st.btn.indexOf('Stop')>=0,`${W} ${pid} plays: one bar lit, notes sounding ${st.bright}, played ${st.done}`);
  if(pid==='p3'&&w===390)await p.screenshot({path:`${OUT}/piece-p3-${w}.png`,clip:await p.$eval('#p3',e=>{const r=e.getBoundingClientRect();return{x:0,y:r.top+scrollY,width:innerWidth,height:Math.min(r.height,1500)}}),fullPage:true});
  if(pid==='p3'&&w===1280)await p.screenshot({path:`${OUT}/piece-p3-${w}.png`,clip:await p.$eval('#p3',e=>{const r=e.getBoundingClientRect();return{x:r.left-10,y:r.top+scrollY,width:r.width+20,height:r.height}}),fullPage:true});
  await p.click(`#${pid} .play`);await p.waitForTimeout(200);
  ok(await p.$eval(`#${pid} .play`,b=>b.getAttribute('aria-pressed'))==='false',`${W} ${pid} stops`);}
 // slow: the same bar takes longer
 const tm=async slow=>{if(slow)await p.click('#p1 .slow');await p.click('#p1 .play');const t0=Date.now();await p.waitForFunction(()=>document.querySelector('#p1 .play').getAttribute('aria-pressed')==='false',null,{timeout:20000});return Date.now()-t0};
 const t1=await tm(false),t2=await tm(true);ok(t2>t1*1.4,`${W} slow plays slower (${t1} ms vs ${t2} ms)`);await p.click('#p1 .slow');
 // the whole piece: the map lights the parts in order
 await p.$eval('#whole',e=>e.scrollIntoView());await p.click('#wplay');await p.waitForTimeout(3000);
 let st=await p.evaluate(()=>({now:document.getElementById('now').textContent,sec:[...document.querySelectorAll('.mrow.sec button.on')].map(b=>b.textContent),pc:[...document.querySelectorAll('.mrow.pcs button.on')].map(b=>b.textContent)}));
 ok(/Now: A/.test(st.now)&&st.sec.length===1&&st.pc[0]==='1',`${W} whole: starts in A, piece 1 lit (“${st.now}”)`);
 if(w===1280){await p.waitForTimeout(6500);await p.screenshot({path:`${OUT}/whole-map-${w}.png`,clip:await p.$eval('#whole',e=>{const r=e.getBoundingClientRect();return{x:r.left-30,y:r.top+scrollY-10,width:800,height:520}}),fullPage:true})}
 if(w===390){await p.waitForTimeout(6500);const r=await p.$eval('#map',e=>{const r=e.getBoundingClientRect();return{x:0,y:r.top+scrollY-120,width:innerWidth,height:r.height+230}});await p.screenshot({path:`${OUT}/whole-map-${w}.png`,clip:r,fullPage:true})}
 st=await p.evaluate(()=>document.getElementById('now').textContent);ok(/repeat|first time/.test(st),`${W} whole: the repeat is shown (“${st}”)`);
 await p.click('#wplay');
 // tapping the map goes to the piece
 await p.click('.mrow.sec button:nth-child(5)');await p.waitForTimeout(2500);
 ok(await p.$eval('#p7',e=>Math.abs(e.getBoundingClientRect().top)<200),`${W} map: C goes to piece 7`);
 // a card opens, plays its bars
 await p.$eval('#p3',e=>e.scrollIntoView());await p.click('#p3 .words .tm[data-t=alberti]');await p.waitForTimeout(300);
 ok(await p.$eval('#sh',e=>e.classList.contains('on')),`${W} the Alberti bass card opens`);
 await p.click('#shc .play');await p.waitForTimeout(1500);ok(await p.$eval('#shc .play',b=>b.getAttribute('aria-pressed'))==='true',`${W} the card plays its bars`);
 if(w===390)await p.screenshot({path:`${OUT}/card-alberti-${w}.png`});
 await p.click('#shc .play');await p.click('#shx');
 // every term link has a card
 ok(await p.evaluate(()=>{const C=JSON.parse(document.getElementById('cards').textContent);return [...document.querySelectorAll('[data-t]')].every(e=>C[e.getAttribute('data-t')])}),W+' every term has a card');
 // Listen first: clip 1 plays, its caption follows
 await p.$eval('#go',e=>e.scrollIntoView());await p.click('#go');await p.waitForTimeout(5000);
 ok(await p.evaluate(()=>document.getElementById('txt').textContent.length>3),W+' Listen first: the caption shows a line');
 await p.click('#go');
 ok(errs.length===0,W+' no page errors '+errs.join(' | '));ok(fails.length===0,W+' no failed request '+fails.join(' | '));
 await p.close()}
await b.close();console.log(bad?'FAILED '+bad:'ALL OK');process.exit(bad?1:0)})();
