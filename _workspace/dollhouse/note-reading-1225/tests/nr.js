const pw=require('playwright');const {mk}=require('../lad.js');const fs=require('fs');
const lv=(d,n)=>'http://pb.test/drills.html?drill='+d+'&tab=drill&level='+n;
(async()=>{const b=await pw.chromium.launch();const W=+(process.env.W||390),KO=process.env.KO;let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};fs.mkdirSync('ea/nr',{recursive:true});
for(const [d,n] of [['whole-staff',1],['whole-staff',3],['whole-staff',5],['whole-staff',7],['staff',7],['ledger-lines',3],['ledger-lines',7]]){const {p,errs,ctx}=await mk(b,W);globalThis.x=0;
await p.goto(lv(d,n));await p.waitForTimeout(1800);if(KO){await p.click('button:has-text("한국어")');await p.waitForTimeout(900)}
const st=await p.$('button:has-text("Start"),button:has-text("시작")');if(st&&!(await p.$('.choice-btn,[data-staff-keys]'))){await st.click();await p.waitForTimeout(400)}
for(let r=0;r<2;r++){const keys=await p.$('[data-staff-keys]');const pre=`ea/nr/${process.env.DIR}-${KO||'en'}-${W}-${d}-${n}`;if(!r)await p.screenshot({path:pre+'-q.png'});
 const info=await p.evaluate(()=>({sw:document.documentElement.scrollWidth-innerWidth,kw:(document.querySelector('[data-staff-keys] rect')||{getBoundingClientRect:()=>({width:0})}).getBoundingClientRect().width,tag:[...document.querySelectorAll('[data-note-tag]')].map(x=>x.textContent).join(),clefs:document.querySelectorAll('[data-clef]').length}));
 ok(info.sw<=0,d+n+' scroll '+info.sw);
 if(keys)await p.click('[data-staff-keys] [data-key="'+(r?4:23)+'"]',{position:{x:6,y:r?60:60},force:true});else{const c=await p.$$('.choice-btn');await c[r%c.length].click()}
 await p.waitForTimeout(350);const txt=await p.evaluate(()=>document.body.innerText);const l=txt.split('\n').filter(x=>/Not right|Correct|아니에요|정답/.test(x)).join(' / ');ok(!/Not quite|\([A-G]\d/.test(l),'words '+l);if(!r)await p.screenshot({path:pre+'-a.png'});console.log(d,n,JSON.stringify(info),l);
 const nx=await p.$('button:has-text("Next"),button:has-text("다음")');if(nx)await nx.click().catch(()=>{});await p.waitForTimeout(2300)}
if(errs.length){bad++;console.log('ERR',errs.join('|'))}await ctx.close()}
console.log(bad?'BAD':'ALL OK');await b.close()})()
