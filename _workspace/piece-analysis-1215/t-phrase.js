// Director's note 16 Dec 15:03: (1) practice chunks are whole phrases and hold exactly their own notes (strip, picture,
// sound); (2) a tap on a bar of the score jumps the sound there at once, also while playing (practice and analysis; the
// whole-piece map too while it plays); (3) the compact map at the top. Real playback, 390 touch and 1280 mouse.
// node serve.js <site> 8765 & node t-phrase.js
const {chromium}=require('playwright');let bad=0;function ok(c,m){console.log((c?'ok  ':'FAIL')+' '+m);if(!c)bad++}
const A='http://localhost:8765/analysis/mozart-rondo-sonata-c-major-k545.html',P=A.replace('.html','-practice.html');
const lit=(sel)=>`[...document.querySelectorAll('${sel} .ex')].map((x,i)=>x.querySelector('.lt').style.display==='block'?i:-1).filter(i=>i>=0)`;
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
for(const [w,touch] of [[390,true],[1280,false]]){const W=`[${w}]`;const c=await b.newContext({viewport:{width:w,height:900},isMobile:touch,hasTouch:touch});
 const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/googletagmanager/,r=>r.abort());
 const tap=async(sel,i)=>{const el=(await p.$$(sel))[i];await el.scrollIntoViewIfNeeded();const bx=await el.boundingBox();const x=bx.x+bx.width*0.6,y=bx.y+bx.height/2;if(touch)await p.touchscreen.tap(x,y);else await p.mouse.click(x,y)};
 // ---- (1) phrases: every item's strip starts and ends at its own beats; notes = exactly its own
 await p.goto(P,{waitUntil:'load'});await p.waitForTimeout(400);
 const R=await p.evaluate(()=>{const D=JSON.parse(document.getElementById('data').textContent);return D.items.map(it=>{const segs=it.rows.flatMap(r=>r.bars);
  const lo=Math.min(...segs.map(s=>s[0])),hi=Math.max(...segs.map(s=>s[1]));let cont=true;for(let i=1;i<segs.length;i++)if(Math.abs(segs[i][0]-segs[i-1][1])>1e-9)cont=false;
  return {id:it.id,s:it.s,e:it.e,lo,hi,cont,kind:it.kind,inside:segs.every(s=>s[0]>=it.s-1e-9&&s[1]<=it.e+1e-9)}})});
 ok(R.filter(x=>x.kind==='piece').length===18,W+' 18 phrases');
 ok(await p.evaluate(()=>JSON.parse(document.getElementById('data').textContent).items.every(it=>it.rows.every(r=>/\/ph-/.test(r.src)))),W+' practice tiles are their own files (ph-*), never the analysis pieces\' files');
 const END=R[R.length-1].e;R.forEach(x=>ok(Math.abs(x.lo-x.s)<1e-9&&(Math.abs(x.hi-x.e)<1e-9||(x.e===Math.max(...R.map(r=>r.e))&&x.hi-x.e<=1))&&x.cont&&(x.inside||x.e===Math.max(...R.map(r=>r.e))),`${W} ${x.id} strip covers beats ${x.lo}-${x.hi} = ${x.s}-${x.e}, no gaps, nothing outside`));
 for(const id of ['p2','p3','j1']){await p.click(`#route [data-go="${id}"]`);await p.waitForTimeout(200);
  const q=await p.evaluate(()=>{const D=JSON.parse(document.getElementById('data').textContent),it=D.items.find(x=>x.id===location.hash.slice(1));
   const ns=[...document.querySelectorAll('#roll .nt')].length,want=D.notes.filter(n=>n[0]>=it.s&&n[0]<it.e).length;return {ns,want}});
  ok(q.ns===q.want,`${W} ${id} picture ${q.ns} notes = its own ${q.want}`)}
 // ---- (2a) practice: tap while playing jumps; tap while stopped starts there
 await p.click('#route [data-go="p6"]');await p.waitForTimeout(200);await p.click('#speed [data-v="1"]');
 const nt=(await p.$$('#exs .ex')).length;await tap('#exs .ex',nt-1);await p.waitForTimeout(700);
 let L=await p.evaluate(lit('#exs'));ok(await p.getAttribute('#play','aria-pressed')==='true'&&L.length===1&&L[0]===nt-1,`${W} practice: tap the last bar while stopped plays from it (lit ${L})`);
 await tap('#exs .ex',1);await p.waitForTimeout(500);L=await p.evaluate(lit('#exs'));
 ok(L.length===1&&L[0]===1&&await p.getAttribute('#play','aria-pressed')==='true',`${W} practice: tap bar 2 while playing jumps back to it (lit ${L})`);
 await p.click('#play');
 // ---- (3) the compact map at the top
 await p.goto(A,{waitUntil:'load'});await p.waitForTimeout(400);
 const T=await p.evaluate(()=>{const t=document.getElementById('tmap'),h1=document.querySelector('h1'),go=document.getElementById('go');
  return {ok:!!t,after:!!t&&(h1.compareDocumentPosition(t)&4)>0,before:!!t&&(t.compareDocumentPosition(go)&4)>0,secs:t?t.querySelectorAll('.sec button').length:0,
   pcs:t?[...new Set([...t.querySelectorAll('.pcs button')].map(x=>x.textContent))].length:0,line:t?t.querySelector('p').textContent:'',sw:document.documentElement.scrollWidth-innerWidth,
   y:t?t.getBoundingClientRect().top:0}});
 ok(T.ok&&T.after&&T.before&&T.secs===7&&T.pcs===14&&/This is the whole piece/.test(T.line)&&T.sw<=0,`${W} top map under the title, before Listen first: ${T.secs} parts, ${T.pcs} pieces, "${T.line}"`);
 await tap('#tmap .pcs button[data-go="p9"]',0);await p.waitForTimeout(3000);
 const y9=await p.evaluate(()=>document.getElementById('p9').getBoundingClientRect().top);ok(Math.abs(y9)<120,`${W} top map box 9 goes to piece 9 (top at ${Math.round(y9)} px)`);
 // ---- (2b) analysis: tap a bar while a piece plays
 const n6=(await p.$$('#p6 .ex')).length;await p.click('#p6 .play');await p.waitForTimeout(900);await tap('#p6 .ex',n6-2);await p.waitForTimeout(500);
 L=await p.evaluate(lit('#p6'));ok(L.length===1&&L[0]===n6-2&&await p.getAttribute('#p6 .play','aria-pressed')==='true',`${W} analysis: tap bar ${n6-1} of piece 6 while playing jumps there (lit ${L})`);
 await tap('#p6 .ex',0);await p.waitForTimeout(500);L=await p.evaluate(lit('#p6'));ok(L.length===1&&L[0]===0,`${W} analysis: tap the first bar jumps back (lit ${L})`);
 await p.click('#p6 .play');await p.waitForTimeout(200);
 // ---- (2c) the whole: while it plays, a tap on the map jumps there
 await p.click('#wplay');await p.waitForTimeout(1500);await tap('#map .pcs button[data-go="p12"]',0);await p.waitForTimeout(700);
 let now=await p.textContent('#now');ok(/· 12\. /.test(now)&&await p.getAttribute('#wplay','aria-pressed')==='true',`${W} whole: tap box 12 while playing jumps there ("${now}")`);
 await tap('#map .sec button',1);await p.waitForTimeout(700);now=await p.textContent('#now');ok(/A: .*repeat|· 1\. /.test(now),`${W} whole: tap the repeated A jumps to the second time through ("${now}")`);
 await p.click('#wplay');
 ok(errs.length===0,W+' no page errors '+errs.join(' | '));await c.close()}
await b.close();console.log(bad?bad+' FAILED':'ALL OK')})();
