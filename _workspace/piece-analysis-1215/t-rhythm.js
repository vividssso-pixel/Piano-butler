// (timed on the AUDIO clock, window.PB_NOW: the headless audio clock drifts against the wall clock; tolerance 100 ms)
// The rhythm layer of Clair de lune (her 16 Dec 16:20): four grids, each at three speeds (Slow = steady count at 60 %,
// As written = steady base tempo, With rubato = tempo.json). Real playback; samples the lit cell and the beat many
// times a second and checks them against the clock of that speed; the count line (her words, when counting.md exists)
// lights the same cell. 390 touch and 1280 mouse.  node serve.js <site> 8765 &  node t-rhythm.js [shots dir]
const {chromium}=require('playwright');const fs=require('fs');const OUT=process.argv[2]||'/tmp/cdl-shots';fs.mkdirSync(OUT,{recursive:true});
let bad=0;function ok(c,m){console.log((c?'ok  ':'FAIL')+' '+m);if(!c)bad++}
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
for(const [w,touch] of [[390,true],[1280,false]]){const W=`[${w}]`;
 const c=await b.newContext({viewport:{width:w,height:900},isMobile:touch,hasTouch:touch,deviceScaleFactor:2});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/googletagmanager/,r=>r.abort());
 await p.goto('http://localhost:8765/analysis/debussy-clair-de-lune.html',{waitUntil:'load'});await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await p.waitForTimeout(800);
 const D=await p.evaluate(()=>{const D=JSON.parse(document.getElementById('data').textContent);return {rh:D.rhythm,rub:D.rub,steady:D.steady,slow:D.slow,count:D.count}});
 const mk=pts=>({sec:b=>{for(let i=1;i<pts.length;i++)if(b<=pts[i][0]){const a=pts[i-1],c=pts[i];return a[1]+(c[1]-a[1])*(b-a[0])/(c[0]-a[0])}return pts[pts.length-1][1]}});
 const CL={rubato:mk(D.rub),steady:mk(D.steady)};
 for(const R of D.rh){const id=R.id,durs={};
  for(const mode of ['slow','steady','rubato']){await p.$eval('#'+id,e=>e.scrollIntoView());await p.click(`#${id} .spd button[data-v="${mode}"]`);await p.click(`#${id} .play`);
   const S=[];for(let k=0;k<700;k++){await p.waitForTimeout(30);const s=await p.evaluate(id=>{const el=document.getElementById(id),g=el.querySelector('.gph'),spans=[...el.querySelectorAll('.grid text.cw')];
     return {pr:el.querySelector('.play').getAttribute('aria-pressed'),cell:el.hasAttribute('data-cell')?+el.getAttribute('data-cell'):null,beat:el.hasAttribute('data-beat')?+el.getAttribute('data-beat'):null,
      gx:+g.getAttribute('x'),gon:g.getAttribute('opacity'),sp:spans.findIndex(x=>x.classList.contains('on')),nsp:spans.length,tile:[...el.querySelectorAll('.ex')].filter(x=>x.querySelector('.lt').style.display==='block').length,t:window.PB_NOW()}},id);
    if(s.pr!=='true')break;if(s.cell!==null)S.push(s)}
   durs[mode]=S.length?S[S.length-1].t-S[0].t:0;
   const firsts={};S.forEach(s=>{const bt=Math.floor(s.beat+1e-6);if(firsts[bt]===undefined)firsts[bt]=s.t});(R.bt=R.bt||{})[mode]=firsts;
   const C=R.cells,okCell=S.every(s=>{const f=(s.beat-R.s)*C,k=Math.max(0,Math.min((R.e-R.s)*C-1,Math.floor(f+1e-6)));return s.cell===k||(Math.abs(f-Math.round(f))<0.01&&Math.abs(s.cell-Math.round(f))<=1&&Math.abs(s.cell-k)<=1)})   /* data-beat is rounded to 1/1000 */,mono=S.every((s,i)=>!i||s.beat>=S[i-1].beat-1e-6),tiles=S.every(s=>s.tile===1);
   const cnt=D.count?S.every(s=>s.sp===s.cell):true;
   // the clock: the beat sampled must follow this speed's clock (time between first and last sample)
   const clk=mode==='rubato'?CL.rubato:CL.steady,rate=mode==='slow'?D.slow:1,a=S[0],S2=S.filter(s=>s.beat<R.e-0.02),z=S2[S2.length-1];   // the last frames hold the end beat while the sound rings out
   const want=(clk.sec(z.beat)-clk.sec(a.beat))/rate*1000,got=z.t-a.t,err=Math.abs(want-got);
   ok(S.length>20&&okCell&&mono&&tiles&&cnt&&err<100&&a.cell<=1&&z.cell>=(R.e-R.s)*C-2,`${W} ${id} ${mode}: ${S.length} samples, cells ${a.cell}->${z.cell} in time with the ${mode==='rubato'?'rubato':'steady'} clock (off ${Math.round(err)} ms), one score tile lit${okCell&&mono&&tiles?'':' [cell '+okCell+' mono '+mono+' tiles '+S.filter(s=>s.tile!==1).map(s=>s.tile+'@'+s.beat).join(',')+' bad cells '+S.filter(s=>s.cell!==Math.floor((s.beat-R.s)*C+1e-6)).map(s=>s.cell+'@'+s.beat).slice(0,4).join(',')+']'}${D.count?', count word = cell':' (count words: TODO until counting.md)'}`);
   if(mode==='steady'&&w===390){}
   await p.waitForTimeout(150)}
  {const a=R.bt.steady,z=R.bt.rubato,ks=Object.keys(a).map(Number).filter(k=>a[k+1]!==undefined&&z[k]!==undefined&&z[k+1]!==undefined);const dd=ks.map(k=>Math.abs((z[k+1]-z[k])-(a[k+1]-a[k])));
   ok(dd.length>0&&Math.max(...dd)>90,`${W} ${id}: With rubato differs from As written (beat lengths differ by up to ${Math.round(Math.max(...dd))} ms)`)}
  ok(durs.slow>durs.steady*1.45,`${W} ${id}: Slow (${Math.round(durs.slow)} ms) is slower than As written (${Math.round(durs.steady)} ms)`)}
 ok(errs.length===0,W+' no page errors '+errs.join(' | '));await c.close()}
await b.close();console.log(bad?'FAILED '+bad:'ALL OK');process.exit(bad?1:0)})();
