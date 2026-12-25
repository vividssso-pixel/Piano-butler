// a student opens every step of every ladder on its own page: PART=0..3
const pw=require('playwright');const {mk}=require('../lad.js');const {curQ,sl}=require('./flow.js');const W=+(process.env.W||390),PART=+(process.env.PART||0),OF=+(process.env.OF||4);
(async()=>{const b=await pw.chromium.launch();const {p,errs}=await mk(b,W);await p.setViewportSize({width:W,height:W>700?800:760});await p.addInitScript(()=>{localStorage.setItem('pb_link_token_v1','a'.repeat(40));localStorage.setItem('pb_link_name_v1','Test')});
await p.goto('http://pb.test/ear-training/');await sl(3000);let i=0,bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
await p.click('[data-ear-skills]');await sl(250);for(const id of await p.$$eval('[data-ear-skill-card]',x=>x.map(e=>e.getAttribute('data-ear-skill-card')))){await p.click(`[data-ear-skill-card="${id}"]`);await sl(200);const N=(await p.$$('[data-step]')).length;
for(let k=0;k<N;k++,i++){if(i%OF!==PART)continue;await (await p.$$('[data-step]'))[k].click();await sl(450);const nm=id+(k+1);
ok(await p.$('[data-ep-top]')&&!(await p.$('[data-step]'))&&!(await p.isVisible('[data-ear-sign]')),nm+' not alone');
const pl=await p.$('[data-ep-play],[data-hp-play],[data-wp-play]');const before=await p.evaluate(()=>[...document.querySelectorAll('.choice-btn')].filter(e=>getComputedStyle(e).visibility!=='hidden').length);ok(!pl||!before,nm+' answers before play');
if(pl){await pl.click();await sl(process.env.T?+process.env.T:3800);}
const info=await p.evaluate(()=>{const e=document.querySelector('[data-ep]');const r=e.getBoundingClientRect();return{h:Math.round(r.height),sw:document.documentElement.scrollWidth-innerWidth,t:e.innerText.replace(/\n+/g,' | ').slice(0,170),ch:document.querySelectorAll('.choice-btn').length}});
ok(info.sw<=0,nm+' side '+info.sw);console.log(nm,pl?'play':'pad','h'+info.h,'c'+info.ch,info.t);await p.screenshot({path:`ea/all-${W}-${String(i).padStart(2,'0')}.png`});
await p.click('[data-ep-back]');await sl(200);ok(await p.$('[data-step]'),nm+' back has no list');}
await p.click('[data-skill-back]');await sl(200);}
console.log(errs.join('|'));console.log(bad||errs.length?'BAD':'ALL OK');await b.close()})()
