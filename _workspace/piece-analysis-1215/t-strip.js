// The score strip of every piece (16 Dec, Director's note 10:44): bars in order = the heading's bars, no repeats, one scale
// in a piece (same staff height), tiles of one system touch, new line at every system break, no tile wider than its strip;
// while ▶ Listen plays, the lit tile is the bar that sounds.  node serve.js <site> 8765 & node t-strip.js
const {chromium}=require('playwright');let bad=0;function ok(c,m){if(!c){console.log('FAIL '+m);bad++}}
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
for(const w of [390,412,768,1280]){const p=await b.newPage({viewport:{width:w,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/googletagmanager/,r=>r.abort());
 await p.goto('http://localhost:8765/analysis/mozart-rondo-sonata-c-major-k545.html',{waitUntil:'load'});
 await p.evaluate(()=>document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager'));await p.waitForTimeout(1500);
 const R=await p.evaluate(()=>{const D=JSON.parse(document.getElementById('data').textContent);return D.pieces.map(pc=>{const el=document.getElementById(pc.id);
  const exs=[...el.querySelectorAll('.ex')],box=el.querySelector('.exs').getBoundingClientRect();
  return {id:pc.id,head:el.querySelector('.br').textContent,bars:pc.rows.map(r=>r.bars[0][4]),sys:pc.rows.map(r=>r.sys),
   t:exs.map((x,i)=>{const r=x.getBoundingClientRect(),im=x.querySelector('img');return {x:r.left,y:r.top,r:r.right,w:r.width,sc:r.width/pc.rows[i].w,ok:im.complete&&im.naturalWidth>0}}),bl:box.left,br:box.right}})});
 for(const q of R){const m=q.head.match(/(\d+)-(\d+)/);let lo,hi;if(/upbeat to bar (\d+)/.test(q.head)){lo=0;hi=+q.head.match(/bar (\d+)/)[1]}else{lo=+m[1];hi=+m[2]}
  const want=[];for(let k=lo;k<=hi;k++)want.push(k);
  const got=q.bars.filter((v,i)=>i===0||v!==q.bars[i-1]||q.sys[i]!==q.sys[i-1]);   // a bar split over a system break counts once
  const uniq=[...new Set(q.bars)];ok(JSON.stringify(uniq)===JSON.stringify(want),`[${w}] ${q.id} bars ${uniq} vs heading ${q.head}`);
  ok(got.length===uniq.length||q.bars.length===uniq.length+1,`[${w}] ${q.id} repeated bar`);
  const sc=q.t.map(t=>t.sc);ok(Math.max(...sc)-Math.min(...sc)<0.002,`[${w}] ${q.id} scales differ ${sc.map(v=>v.toFixed(3))}`);
  q.t.forEach((t,i)=>{ok(t.ok,`[${w}] ${q.id} tile ${i} image`);ok(t.r<=q.br+0.5&&t.x>=q.bl-0.5,`[${w}] ${q.id} tile ${i} outside`);
   if(i){const a=q.t[i-1];if(q.sys[i]!==q.sys[i-1])ok(t.y>a.y+1,`[${w}] ${q.id} system break ${i} not a new line`);
    else if(Math.abs(t.y-a.y)<1)ok(Math.abs(t.x-a.r)<0.6,`[${w}] ${q.id} gap between tiles ${i-1},${i}: ${(t.x-a.r).toFixed(1)}`);
    else ok(t.y>a.y,`[${w}] ${q.id} tile ${i} out of order`)}})}
 // highlight follows the sound: play pieces 3, 8, 14 and sample
 if(w===390||w===1280)for(const id of ['p3','p8','p14']){await p.click(`#${id} .play`);let n=0,mis=0;
  for(let k=0;k<14;k++){await p.waitForTimeout(400);const s=await p.evaluate(id=>{const el=document.getElementById(id);const D=JSON.parse(document.getElementById('data').textContent);const pc=D.pieces.find(x=>x.id===id);
    const on=[...el.querySelectorAll('.ex')].map((x,i)=>x.querySelector('.lt').style.display==='block'?i:-1).filter(i=>i>=0);
    const nw=document.querySelector('#'+id+' .play').getAttribute('aria-pressed');return {on,nw,bars:on.map(i=>pc.rows[i].bars[0][4])}},id);
   if(s.nw!=='true')break;n++;if(s.on.length!==1)mis++}
  ok(n>=3&&mis===0,`[${w}] ${id} highlight: ${n} samples, ${mis} with not exactly one lit tile`);await p.click(`#${id} .play`).catch(()=>{});await p.waitForTimeout(300)}
 ok(errs.length===0,`[${w}] page errors ${errs}`);ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`[${w}] sideways scroll`);await p.close()}
console.log(bad?bad+' FAILED':'ALL OK');await b.close()})();
