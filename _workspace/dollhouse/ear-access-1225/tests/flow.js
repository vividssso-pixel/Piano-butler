// a visitor's (or FULL=1 a student's) way through a step: DIR=L61 SKILL=rhythm RIGHT=5
const pw=require('playwright');const {mk}=require('../lad.js');const W=+(process.env.W||390),H=+(process.env.H||760);const sl=ms=>new Promise(r=>setTimeout(r,ms));
const curQ=(p)=>p.evaluate(()=>{const r=document.getElementById('root'),k=Object.keys(r).find(k=>k.startsWith('__reactContainer$')),st=[r[k].stateNode.current];let f0=null;while(st.length){const f=st.pop();if(f.memoizedProps&&f.memoizedProps.q&&f.memoizedProps.onAnswer&&typeof f.type==='function')f0=f.memoizedProps;if(f.sibling)st.push(f.sibling);if(f.child)st.push(f.child)}return f0&&{answer:f0.q.answer,choices:f0.q.choices,kind:f0.q.kind}});
module.exports={curQ,sl};
if(require.main===module)(async()=>{const b=await pw.chromium.launch();const {p,errs}=await mk(b,W);await p.setViewportSize({width:W,height:H});
if(process.env.FULL)await p.addInitScript(()=>{localStorage.setItem('pb_link_token_v1','a'.repeat(40));localStorage.setItem('pb_link_name_v1','Test')});
await p.goto('http://pb.test/ear-training/');await sl(3000);const id=process.env.SKILL||'rhythm',R=+(process.env.RIGHT||5);let n=0;const shot=async(x)=>{await p.screenshot({path:`ea/fl-${id}-${W}-${n++}-${x}.png`})};
await shot('home');await p.click('[data-ear-next-go]');await sl(500);await shot('ask');
for(let k=0;k<5;k++){const pl=await p.$('[data-ep-play],[data-hp-play]');await pl.click();await sl(k===0?1200:300);if(k===0)await shot('heard');const q=await curQ(p);const btns=await p.$$('.choice-btn');const want=k<R?q.choices.indexOf(q.answer):(q.choices.indexOf(q.answer)+1)%q.choices.length;await btns[want].click();await sl(450);if(k===0||k===R)await shot(k<R?'right':'wrong');const nx=await p.$('[data-ep-foot] button');if(nx)await nx.click();await sl(450);}
await sl(300);await shot('end');await sl(2600);await shot('end2');console.log((await p.$eval('[data-ear-end]',e=>e.innerText)).replace(/\n+/g,' | '));
await p.click('[data-ep-next]');await sl(900);await shot('next');console.log('after next:',(await p.evaluate(()=>document.querySelector('[data-ear-only]').innerText)).replace(/\n+/g,' | ').slice(0,200));
await p.goBack();await sl(500);console.log('back 1:',p.url(),(await p.evaluate(()=>document.querySelector('[data-ear-only]').innerText)).replace(/\n+/g,' | ').slice(0,120));await p.goBack();await sl(500);console.log('back 2:',p.url(),(await p.evaluate(()=>(document.querySelector('[data-ear-home]')?'HOME ':'')+history.length)));
console.log('errs',errs.join('|'));await b.close()})()
