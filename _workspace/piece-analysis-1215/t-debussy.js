// Clair de lune on THE MODEL (16 Dec 2026): the checks of t-model.js, t-strip.js, t-phrase.js and t-practice.js for this
// page, in Chromium at 390 (touch) and 1280 (mouse), with REAL playback. The lit bar and the moving line are checked
// against the rubato clock (tempo.json): the time between two bar changes must match the clock.
// node serve.js <site> 8765 &  node t-debussy.js [shots dir]
const {chromium}=require('playwright');const fs=require('fs');
const A='http://localhost:8765/analysis/debussy-clair-de-lune.html',P=A.replace('.html','-practice.html');const OUT=process.argv[2]||'/tmp/cdl-shots';fs.mkdirSync(OUT,{recursive:true});
let bad=0;function ok(c,m){console.log((c?'ok  ':'FAIL')+' '+m);if(!c)bad++}
const lit=(sel)=>`[...document.querySelectorAll('${sel} .ex')].map((x,i)=>x.querySelector('.lt').style.display==='block'?i:-1).filter(i=>i>=0)`;
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
for(const [w,touch] of [[390,true],[1280,false]]){const W=`[${w}]`;
 const c=await b.newContext({viewport:{width:w,height:900},isMobile:touch,hasTouch:touch,deviceScaleFactor:touch?2:1});const p=await c.newPage();
 const errs=[],fails=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/googletagmanager/,r=>r.abort());
 p.on('requestfailed',r=>{if(!/googletagmanager|pf\.woff2/.test(r.url()))fails.push(r.url())});
 p.on('response',r=>{if(r.status()>=400&&!/pf\.woff2|favicon/.test(r.url()))fails.push(r.status()+' '+r.url())});
 const tap=async(sel,i)=>{const el=(await p.$$(sel))[i||0];await el.scrollIntoViewIfNeeded();const bx=await el.boundingBox();const x=bx.x+bx.width*0.6,y=bx.y+bx.height/2;if(touch)await p.touchscreen.tap(x,y);else await p.mouse.click(x,y)};
 await p.goto(A,{waitUntil:'load'});await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await p.waitForTimeout(1500);
 // ---- the page as a whole
 ok(await p.$eval('meta[name=robots]',m=>m.content)==='noindex, nofollow',W+' robots noindex, nofollow');
 ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),W+' no sideways scroll');
 const txt=await p.evaluate(()=>document.body.innerText);ok(!/examiner|exam\b|exams\b|AMEB|ABRSM|Trinity|\bgrade\b|syllabus/i.test(txt),W+' no exam word or board');
 ok(await p.$$eval('.ex img',a=>a.length>0&&a.every(i=>i.complete&&i.naturalWidth>0)),W+' every score tile loads');
 ok(await p.$$eval('img',a=>a.every(i=>/\/model\/[a-z0-9-]+\.webp$/.test(i.src))),W+' no scans: every picture is one of our engraved tiles');
 const T=await p.evaluate(()=>{const t=document.getElementById('tmap'),h1=document.querySelector('h1'),go=document.getElementById('go'),r=document.getElementById('rhythm'),p1=document.getElementById('p1');
  return {after:(h1.compareDocumentPosition(t)&4)>0,before:(t.compareDocumentPosition(go)&4)>0,rh:(go.compareDocumentPosition(r)&4)>0&&(r.compareDocumentPosition(p1)&4)>0,
   secs:t.querySelectorAll('.sec button').length,pcs:t.querySelectorAll('.pcs button').length,line:t.querySelector('p').textContent,title:h1.textContent}});
 ok(T.title==='Clair de lune'&&T.after&&T.before&&T.secs===6&&T.pcs===19&&/This is the whole piece\. We’ll go through it piece by piece, then put it back together\./.test(T.line),`${W} title, top map (${T.secs} parts, ${T.pcs} pieces) with its line, then Listen first`);
 ok(T.rh,W+' the rhythm layer sits after Listen first and before piece 1');
 // ---- every strip = its own bars, one scale, tiles touch, new line only at system breaks
 const R=await p.evaluate(()=>{const D=JSON.parse(document.getElementById('data').textContent);return D.pieces.concat(D.rhythm).map(pc=>{const el=document.getElementById(pc.id);
  const exs=[...el.querySelectorAll('.ex')],box=el.querySelector('.exs').getBoundingClientRect();
  return {id:pc.id,s:pc.s,e:pc.e,head:(el.querySelector('.br')||el.querySelector('.no')).textContent,bars:pc.rows.map(r=>r.bars[0][4]),sys:pc.rows.map(r=>r.sys),segs:pc.rows.map(r=>[r.bars[0][0],r.bars[0][1]]),
   t:exs.map((x,i)=>{const r=x.getBoundingClientRect();return {x:r.left,y:r.top,r:r.right,sc:r.width/pc.rows[i].w}}),bl:box.left,br:box.right}})});
 let sbad=0;for(const q of R){const m=q.head.match(/bars? (\d+)(?:-(\d+))?/);const lo=+m[1],hi=+(m[2]||m[1]);const want=[];for(let k=lo;k<=hi;k++)want.push(k);
  if(JSON.stringify(q.bars)!==JSON.stringify(want)){sbad++;ok(false,`${W} ${q.id} bars ${q.bars} vs heading ${q.head}`)}
  if(Math.abs(q.segs[0][0]-q.s)>1e-6||Math.abs(q.segs[q.segs.length-1][1]-q.e)>1e-6){sbad++;ok(false,`${W} ${q.id} strip beats ${q.segs[0][0]}-${q.segs[q.segs.length-1][1]} vs ${q.s}-${q.e}`)}
  const sc=q.t.map(t=>t.sc);if(Math.max(...sc)-Math.min(...sc)>=0.002){sbad++;ok(false,`${W} ${q.id} scales differ`)}
  q.t.forEach((t,i)=>{if(t.r>q.br+0.5||t.x<q.bl-0.5){sbad++;ok(false,`${W} ${q.id} tile ${i} outside its strip`)}
   if(i){const a=q.t[i-1];if(q.sys[i]!==q.sys[i-1]){if(!(t.y>a.y+1)){sbad++;ok(false,`${W} ${q.id} system break at tile ${i} is not a new line`)}}
    else if(Math.abs(t.y-a.y)<1){if(Math.abs(t.x-a.r)>=0.6){sbad++;ok(false,`${W} ${q.id} gap between tiles ${i-1},${i}`)}}}})}
 ok(sbad===0,`${W} ${R.length} strips (19 pieces + 4 rhythm examples): each = its own bars, one scale, tiles touch, breaks only at system breaks`);
 // ---- Listen: one lit bar, the line and the picture move, bar changes in time with the rubato clock
 for(const id of (w===1280?['p4','p8','p15']:['p4'])){await p.$eval('#'+id,e=>e.scrollIntoView());await p.click(`#${id} .play`);
  const seen=[];let mis=0,back=0,lastX=-1,lastB=-1,rollMoves=0,rx0=null;const t0=Date.now();
  for(let k=0;k<400;k++){await p.waitForTimeout(40);const s=await p.evaluate(id=>{const el=document.getElementById(id),D=JSON.parse(document.getElementById('data').textContent),pc=D.pieces.find(x=>x.id===id);
    const on=[...el.querySelectorAll('.ex')].map((x,i)=>x.querySelector('.lt').style.display==='block'?i:-1).filter(i=>i>=0);
    return {on,bar:on.length?pc.rows[on[0]].bars[0][4]:null,ph:on.length?parseFloat(el.querySelectorAll('.ex')[on[0]].querySelector('.ph').style.left):null,rx:+el.querySelector('.rph').getAttribute('x1'),
     pr:el.querySelector('.play').getAttribute('aria-pressed'),t:window.PB_NOW()}},id);
   if(s.pr!=='true')break;if(s.on.length!==1){if(s.on.length>1)mis++;continue}
   if(s.bar!==lastB){seen.push([s.bar,s.t]);lastB=s.bar;lastX=-1}if(s.ph<lastX-0.5)back++;lastX=s.ph;if(rx0===null)rx0=s.rx;else if(s.rx>rx0)rollMoves++}
  const clk=await p.evaluate(()=>{const D=JSON.parse(document.getElementById('data').textContent);return D.rub});
  const sec=b=>{for(let i=1;i<clk.length;i++)if(b<=clk[i][0]){const a=clk[i-1],c=clk[i];return a[1]+(c[1]-a[1])*(b-a[0])/(c[0]-a[0])}};
  const d=[];for(let i=1;i<seen.length-0;i++){if(i<seen.length-1||true){const want=(sec((seen[i][0]-1)*3)-sec((seen[i-1][0]-1)*3))*1000,got=seen[i][1]-seen[i-1][1];d.push(Math.abs(got-want))}}
  ok(seen.length>=3&&mis===0&&back===0&&rollMoves>5&&Math.max(...d)<160,`${W} ${id} Listen: bars ${seen.map(x=>x[0])} lit one at a time, line moves forward, picture moves; bar changes vs rubato clock off by max ${Math.round(Math.max(...d))} ms`);
  if(id==='p8'&&w===1280){}
  await p.click(`#${id} .play`).catch(()=>{});await p.waitForTimeout(200)}
 // ---- review 16 Dec: the lit bar stays on screen while a piece plays; the switch is not sticky; map boxes not cut; the
 // moving line stays on the staves (clear of the pedal label)
 {await p.$eval('#p1 .play',e=>e.scrollIntoView({block:'center'}));await p.click('#p1 .play');let off=0,n=0,lineOk=true;
  for(let k=0;k<12;k++){await p.waitForTimeout(1000);const v=await p.evaluate(()=>{const x=document.querySelector('#p1 .ex[data-lit]');if(!x)return null;const r=x.getBoundingClientRect(),ph=x.querySelector('.ph'),pr=ph.getBoundingClientRect();
    return {in:r.top>=-2&&r.top<innerHeight-40,ph:pr.top>=r.top+1&&pr.bottom<=r.bottom-r.height*.12}});if(!v)continue;n++;if(!v.in)off++;if(!v.ph)lineOk=false}
  ok(n>=6&&off===0,`${W} piece 1 playing: the lit bar is on screen in ${n-off} of ${n} samples`);ok(lineOk,`${W} the moving line stays on the staves, clear of the pedal label`);await p.click('#p1 .play')}
 ok(await p.evaluate(()=>getComputedStyle(document.querySelector('.modes')).position!=='sticky'),W+' the Analysis/Practice switch is not sticky (covers nothing)');
 ok(await p.evaluate(()=>[...document.querySelectorAll('#tmap button,#map .mrow button')].every(b=>b.scrollWidth<=b.clientWidth+1)),W+' every map box shows its whole label');
 // ---- Slow is slower
 const dur=async slow=>{await p.$eval('#p3',e=>e.scrollIntoView());if(slow)await p.click('#p3 .slow');await p.click('#p3 .play');const t0=Date.now();await p.waitForFunction(()=>document.querySelector('#p3 .play').getAttribute('aria-pressed')==='false',null,{timeout:60000});const t=Date.now()-t0;if(slow)await p.click('#p3 .slow');return t};
 const d1=await dur(false),d2=await dur(true);ok(d2>d1*1.45,`${W} Slow plays slower (${d1} ms vs ${d2} ms)`);
 // ---- tap a bar: stopped, then while playing
 const n=(await p.$$('#p6 .ex')).length;await tap('#p6 .ex',n-1);await p.waitForTimeout(900);let L=await p.evaluate(lit('#p6'));
 ok(L.length===1&&L[0]===n-1&&await p.getAttribute('#p6 .play','aria-pressed')==='true',`${W} tap the last bar of piece 6 while stopped: plays from it (lit ${L})`);
 await tap('#p6 .ex',0);await p.waitForTimeout(700);L=await p.evaluate(lit('#p6'));ok(L.length===1&&L[0]===0,`${W} tap the first bar while playing: jumps back (lit ${L})`);
 await p.click('#p6 .play');
 // ---- the top map goes to its piece
 await tap('#tmap .pcs button[data-go="p9"]');await p.waitForTimeout(2500);
 const y9=await p.evaluate(()=>document.getElementById('p9').getBoundingClientRect().top);ok(Math.abs(y9)<140,`${W} top map box 9 goes to piece 9 (${Math.round(y9)} px)`);
 // ---- the whole: lights section and piece, follows the clock, tap jumps while playing
 await p.$eval('#whole',e=>e.scrollIntoView());await p.click('#wplay');await p.waitForTimeout(2500);
 let now=await p.textContent('#now');ok(/Now: A: .* · 1\. .* · bar 1/.test(now)&&await p.$$eval('#map .mrow.sec button.on',a=>a.length)===1,`${W} whole: A and piece 1 lit ("${now}")`);
 await tap('#map .pcs button[data-go="p15"]');await p.waitForTimeout(900);now=await p.textContent('#now');
 ok(/Home! Now: A: .* · 15\. .* · bar 51/.test(now)&&await p.getAttribute('#wplay','aria-pressed')==='true',`${W} whole: tap box 15 while playing jumps there ("${now}")`);
 await tap('#map .sec button',2);await p.waitForTimeout(900);now=await p.textContent('#now');ok(/Now: B: .* · 8\. .* · bar 27/.test(now),`${W} whole: tap B jumps to bar 27 ("${now}")`);
 if(w===1280){await p.waitForTimeout(1500);await p.screenshot({path:`${OUT}/whole-${w}.png`,clip:await p.$eval('#whole',e=>{const r=e.getBoundingClientRect();return{x:r.left-30,y:r.top+scrollY-10,width:r.width+60,height:620}}),fullPage:true})}
 await p.click('#wplay');
 // ---- every term has a card, every card's ▶ plays its own bars
 const keys=await p.evaluate(()=>{const C=JSON.parse(document.getElementById('cards').textContent);return {all:[...document.querySelectorAll('[data-t]')].every(e=>C[e.getAttribute('data-t')]),k:Object.keys(C).filter(k=>C[k].bars)}});
 ok(keys.all,W+' every term on the page has a card');
 const need=['compound','ninee','dottedbeat','tie','syncopation','duplet','rubato','arpeggio','pedal','pp','ppp','consordina','andante','temporubato','anime','enanimant','calmato','morendo','atempo','keysig','dflat','csminor'];
 ok(await p.evaluate(n=>{const C=JSON.parse(document.getElementById('cards').textContent);return n.every(k=>C[k])},need),W+' the required term cards exist ('+need.length+')');
 let cb=0;for(const k of (w===1280?keys.k:keys.k.slice(0,4))){await p.evaluate(k=>{const a=document.querySelectorAll('.chip[data-t="'+k+'"]');a[a.length-1].click()},k);await p.waitForTimeout(150);
  await p.click('#shc .play');await p.waitForTimeout(1700);const s=await p.evaluate(()=>{const b=document.querySelector('#shc .play');return {pr:b.getAttribute('aria-pressed'),beat:+b.getAttribute('data-beat'),s:+b.getAttribute('data-bs'),e:+b.getAttribute('data-be')}});
  if(!(s.pr==='true'&&s.beat>=s.s&&s.beat<s.e)){cb++;console.log('   card',k,JSON.stringify(s))}await p.click('#shc .play').catch(()=>{});await p.click('#shx')}
 ok(cb===0,`${W} every card's ▶ Hear it plays its own bars (${w===1280?keys.k.length:4} checked)`);
 // ---- Listen first
 await p.$eval('#go',e=>e.scrollIntoView());await p.click('#go');await p.waitForTimeout(6000);
 ok(await p.evaluate(()=>document.getElementById('txt').textContent.length>3),W+' Listen first: the caption shows a line ("'+await p.textContent('#txt')+'")');await p.click('#go');
 // ---- practice page
 await p.goto(P,{waitUntil:'load'});await p.waitForTimeout(500);
 ok(await p.$eval('meta[name=robots]',m=>m.content)==='noindex, nofollow'&&await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),W+' practice: noindex, no sideways scroll');
 const PR=await p.evaluate(()=>{const D=JSON.parse(document.getElementById('data').textContent);return D.items.map(it=>{const segs=it.rows.flatMap(r=>r.bars);let cont=true;for(let i=1;i<segs.length;i++)if(Math.abs(segs[i][0]-segs[i-1][1])>1e-9)cont=false;
  return {id:it.id,kind:it.kind,ok:Math.abs(segs[0][0]-it.s)<1e-9&&Math.abs(segs[segs.length-1][1]-it.e)<1e-9&&cont}})});
 ok(PR.filter(x=>x.kind==='piece').length===20&&PR.every(x=>x.ok),`${W} practice: 20 phrases + ${PR.length-20} joins, each strip = its own beats`);
 await p.click('#route [data-go="p5"]');await p.waitForTimeout(200);
 const q=await p.evaluate(()=>{const D=JSON.parse(document.getElementById('data').textContent),it=D.items.find(x=>x.id==='p5');return {ns:document.querySelectorAll('#roll .nt').length,want:D.notes.filter(n=>n[0]>=it.s&&n[0]<it.e).length}});
 ok(q.ns===q.want,`${W} practice: picture holds exactly the phrase's notes (${q.ns})`);
 await p.click('#speed [data-v="1"]');const pn=(await p.$$('#exs .ex')).length;await tap('#exs .ex',pn-1);await p.waitForTimeout(800);L=await p.evaluate(lit('#exs'));
 ok(await p.getAttribute('#play','aria-pressed')==='true'&&L.length===1&&L[0]===pn-1,`${W} practice: tap the last bar while stopped plays from it (lit ${L})`);
 await tap('#exs .ex',0);await p.waitForTimeout(600);L=await p.evaluate(lit('#exs'));ok(L.length===1&&L[0]===0,`${W} practice: tap bar 1 while playing jumps back (lit ${L})`);
 await p.click('#play');
 // practice speeds: 60 % takes longer than 100 % for the same phrase (steady count)
 const pd=async v=>{await p.click(`#speed [data-v="${v}"]`);await p.click('#route [data-go="p3"]');await p.waitForTimeout(150);await p.click('#play');const t0=Date.now();await p.waitForFunction(()=>document.getElementById('play').getAttribute('aria-pressed')==='false',null,{timeout:60000});return Date.now()-t0};
 const a1=await pd('1'),a6=await pd('0.6');ok(a6>a1*1.45,`${W} practice: 60 % slower than 100 % (${a1} vs ${a6} ms)`);
 // loop: after the end it starts again
 await p.click('#loop');await p.click('#speed [data-v="1"]');await p.click('#play');await p.waitForTimeout(a1+1500);ok(await p.getAttribute('#play','aria-pressed')==='true',`${W} practice: Loop plays it again`);await p.click('#play');await p.click('#loop');
 ok(errs.length===0,W+' no page errors '+errs.join(' | '));ok(fails.length===0,W+' no failed request '+fails.join(' | '));
 await c.close()}
await b.close();console.log(bad?'FAILED '+bad:'ALL OK');process.exit(bad?1:0)})();
