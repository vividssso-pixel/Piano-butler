// Practice mode (16 Dec 2026): every piece and join opens with its own bars; play lights the sounding bar and keys;
// one hand dims the other; three ✓ move the speed up; the mark is kept after a reload and colours the route;
// Analysis <-> Practice carry the piece.  node serve.js <site> 8765 & node t-practice.js
const {chromium}=require('playwright');let bad=0;function ok(c,m){console.log((c?'ok  ':'FAIL')+' '+m);if(!c)bad++}
const U='http://localhost:8765/analysis/mozart-rondo-sonata-c-major-k545-practice.html';
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
for(const [w,touch] of [[390,true],[1280,false]]){const W=`[${w}]`;const ctxB=await b.newContext({viewport:{width:w,height:900},isMobile:touch,hasTouch:touch});
 const p=await ctxB.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/googletagmanager/,r=>r.abort());
 await p.goto(U,{waitUntil:'load'});await p.waitForTimeout(500);
 ok(await p.$eval('meta[name=robots]',m=>m.content)==='noindex, nofollow',W+' noindex');
 const items=await p.evaluate(()=>JSON.parse(document.getElementById('data').textContent).order);ok(items.length===35,W+' 35 items (18 phrases, 17 joins)');
 for(const id of items){await p.evaluate(id=>{location.hash='';},id);await p.click(`#route [data-go="${id}"]`);await p.waitForTimeout(120);
  const r=await p.evaluate(()=>{const D=JSON.parse(document.getElementById('data').textContent);const id=location.hash.slice(1),it=D.items.find(x=>x.id===id);
   const imgs=[...document.querySelectorAll('#exs img')];const bars=it.rows.map(x=>x.bar);
   const want=[];const bo=b=>b<1?0:Math.floor((b-1)/2)+1;for(let k=bo(it.s);k<=bo(it.e-0.001);k++)want.push(k);
   return {id,ok:imgs.length===it.rows.length&&JSON.stringify([...new Set(bars)])===JSON.stringify(want),bars:[...new Set(bars)],want,
    rects:document.querySelectorAll('#roll .nt').length,keys:document.querySelectorAll('#kb rect').length,title:document.getElementById('ktitle').textContent,
    sw:document.documentElement.scrollWidth-innerWidth}});
  ok(r.ok&&r.rects>0&&r.keys>=7&&r.title&&r.sw<=0,`${W} ${id} bars ${r.bars} (want ${r.want}), ${r.rects} notes, ${r.keys} keys, no sideways scroll`)}
 // play piece 1 at 100 %: lights one tile, lit keys, ends by itself
 await p.click('#route [data-go="p1"]');await p.click('#speed [data-v="1"]');await p.click('#play');let lit=0,keys=0;
 for(let k=0;k<10;k++){await p.waitForTimeout(300);const s=await p.evaluate(()=>({t:[...document.querySelectorAll('#exs .lt')].filter(x=>x.style.display==='block').length,
   k:[...document.querySelectorAll('#kb rect')].filter(r=>/#e4572e|#5b5fb0/.test(r.getAttribute('fill'))&&r.getAttribute('height')==='92').length}));if(s.t===1)lit++;if(s.k>0)keys++}
 ok(lit>=8&&keys>=5,W+` p1 playing: one lit tile in ${lit}/10, lit white keys in ${keys}/10`);
 await p.waitForTimeout(2500);ok(await p.$eval('#play',e=>e.getAttribute('aria-pressed'))==='false',W+' p1 ends by itself');
 // hands: Right dims left-hand notes
 await p.click('#hands [data-v="0"]');const op=await p.evaluate(()=>{const g=[...document.querySelectorAll('#roll .nt rect')];return {nav:g.filter(r=>r.getAttribute('fill')==='#26296b').map(r=>r.getAttribute('opacity')),cor:g.filter(r=>r.getAttribute('fill')==='#e4572e').map(r=>r.getAttribute('opacity'))}});
 ok(op.nav.every(o=>o==='.15')&&op.cor.every(o=>o!=='.15'),W+' Right hand: left-hand notes dimmed');
 await p.click('#play');await p.waitForTimeout(1500);const lk=await p.evaluate(()=>[...document.querySelectorAll('#kb rect')].filter(r=>r.getAttribute('fill')==='#5b5fb0').length);
 ok(lk===0,W+' Right hand: no left-hand key lit');await p.click('#play');await p.click('#hands [data-v="both"]');
 // names toggle
 await p.click('#names');ok(await p.evaluate(()=>[...document.querySelectorAll('#roll .nn')].every(t=>t.style.display==='none')),W+' names off hides names');await p.click('#names');
 // three right -> faster
 await p.click('#speed [data-v="0.6"]');for(let i=0;i<3;i++)await p.click('#right');
 ok(await p.$eval('#speed [data-v="0.8"]',e=>e.getAttribute('aria-pressed'))==='true',W+' three ✓ at 60% moves to 80%');
 ok(/80%/.test(await p.textContent('#msg')),W+' message says 80%');await p.click('#slip');
 // loop keeps going
 await p.click('#route [data-go="j1"]');await p.click('#speed [data-v="1"]');await p.click('#loop');await p.click('#play');await p.waitForTimeout(4200);
 ok(await p.$eval('#play',e=>e.getAttribute('aria-pressed'))==='true',W+' loop still playing after 4 s (j1 is 4 beats)');await p.click('#play');await p.click('#loop');
 // mark and reload
 await p.click('#route [data-go="p2"]');await p.click('#log [data-v="2"]');await p.click('#route [data-go="j2"]');await p.click('#log [data-v="3"]');
 await p.click('#hands [data-v="1"]');await p.click('#speed [data-v="0.8"]');
 await p.reload({waitUntil:'load'});await p.waitForTimeout(400);
 ok(await p.$eval('#hands [data-v="1"]',e=>e.getAttribute('aria-pressed'))==='true'&&await p.$eval('#speed [data-v="0.8"]',e=>e.getAttribute('aria-pressed'))==='true',W+' hands and speed kept after reload');await p.click('#hands [data-v="both"]');
 const cls=await p.evaluate(()=>({p2:document.querySelector('#route [data-go="p2"]').className,j2:document.querySelector('#route [data-go="j2"]').className,h:location.hash}));
 ok(/l2/.test(cls.p2)&&/l3/.test(cls.j2),W+` marks kept after reload (${cls.p2} / ${cls.j2})`);ok(cls.h==='#j2',W+' reload keeps the item');
 ok(/today/.test(await p.textContent('#since')),W+' "Last time: comfortable, today"');
 // modes
 await p.click('#route [data-go="j3"]');ok(/k545\.html#p3$/.test(await p.$eval('#toA',a=>a.href)),W+' Analysis link from join 3 goes to piece 3');
 await p.goto(U.replace('-practice',''),{waitUntil:'load'});ok(await p.$$eval('a[href$="-practice.html#p5"]',a=>a.length)===1,W+' analysis piece 5 links to its practice');
 ok(await p.$$eval('.modes a[href*="-practice.html"]',a=>a.length)===1,W+' analysis has the mode switch');
 await p.evaluate(()=>document.getElementById('p7').scrollIntoView());await p.waitForTimeout(300);ok(/-practice\.html#p7$/.test(await p.$eval('.modes a',a=>a.href)),W+' the Practice switch follows the piece in view (p7)');
 ok(errs.length===0,W+' no page errors '+errs);await ctxB.close()}
console.log(bad?bad+' FAILED':'ALL OK');await b.close()})();
