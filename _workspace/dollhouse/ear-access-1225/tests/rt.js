const pw=require('playwright');const {mk}=require('../lad.js');const {curQ,sl}=require('./flow.js');(async()=>{const b=await pw.chromium.launch();let bad=0;
for(const W of [320,390,1280]){const {p,errs}=await mk(b,W);await p.setViewportSize({width:W,height:760});await p.goto('http://pb.test/ear-training/?visitor=1');await sl(2500);
if(W===320)console.log(await p.evaluate(()=>{let n=0,x=0;for(let i=1;i<6;i++)for(let j=1;j<6;j++)for(let k=1;k<6;k++)for(let l=1;l<6;l++){const e=ertEvents([i,j,k,l]);n++;if(!e.every(v=>[v.at,v.len,...v.keys].every(Number.isFinite)))x++}return n+' tunes, broken '+x+', '+(16*60/ERW_BPM).toFixed(1)+' s; '+LS_T4.map(a=>a.join('')).join(' ')}));
await p.click('[data-ear-skills]');await sl(250);await p.click('[data-ear-skill-card="sing"]');await sl(200);await p.click('[data-step]');await sl(400);
for(let k=0;k<5;k++){await (await p.$('[data-ep-play]')).click();await sl(200);const q=await curQ(p);await (await p.$$('.choice-btn'))[q.choices.indexOf(q.answer)].click();await sl(200);await (await p.$('[data-ep-foot] button')).click();await sl(250);}
await sl(2200);const st=await p.getAttribute('[data-ear-reward]','data-ear-reward'),side=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);await p.screenshot({path:`ea/rt-${W}.png`});
await sl(8500);const off=await p.getAttribute('[data-ear-reward]','data-ear-reward');await p.click('[data-ear-reward]');await sl(300);const re=await p.getAttribute('[data-ear-reward]','data-ear-reward');await p.click('[data-ep-next]');await sl(400);const cap=await p.innerText('[data-ep-cap]');
const ok=st==='on'&&off==='off'&&re==='on'&&side<=0&&!errs.length&&/step 1/.test(cap);if(!ok)bad++;console.log(W,st,off,re,side,cap,errs.join('|'));}
console.log(bad?'BAD':'ALL OK');await b.close()})()
