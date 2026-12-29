// a newcomer's walk: every page that is not a question page, as pictures; WHO=v a visitor, s her student; W the width
const pw=require('playwright');const {mk}=require('../lad.js');const sl=ms=>new Promise(r=>setTimeout(r,ms));const W=+(process.env.W||390),WHO=process.env.WHO||'v',D='/tmp/tour';
(async()=>{const b=await pw.chromium.launch();const {p,errs}=await mk(b,W);await p.setViewportSize({width:W,height:W===320?568:W===390?664:800});if(WHO==='s')await p.addInitScript(()=>localStorage.setItem('pb_link_token_v1','a'.repeat(40)));let n=0;const S=async(x)=>{await sl(350);const s=await p.evaluate(()=>[document.documentElement.scrollWidth-innerWidth,document.documentElement.scrollHeight]);if(s[0]>0)console.log('SIDE',x,s);console.log(String(++n).padStart(2,'0'),x,'h',s[1]);await p.screenshot({path:`${D}/${W}${WHO}-${String(n).padStart(2,'0')}-${x}.png`,fullPage:true})};
const U='http://pb.test/ear-training/'+(WHO==='v'?'?visitor=1':'');const go=async()=>{await p.goto(U);await sl(1600)};
await go();await S('home');await p.click('[data-ear-do="test"]').catch(()=>p.click('[data-ear-check-start]'));await S('check');
for(let i=0;i<16&&!(await p.$('[data-ear-result]'));i++){await sl(700);await p.click('[data-ear-check-dunno]').catch(()=>{});if(i===0)await S('check2')}await S('result');
await go();await S('home2');await p.click('[data-ear-do="day"]');await S('day');
await go();await p.click('[data-ear-do="exam"]');await S('grades');await p.click('[data-ear-grade="Grade 3"]');await S('g3');const m=await p.$('[data-aural="mock-start"]');if(m){await m.click();await S('mock1');}
await go();await p.click('[data-ear-do="own"]');await S('own');
for(const k of ['rhythm','sing','chords']){await p.click(`[data-ear-skill-card="${k}"]`);await S('skill-'+k);await p.goBack();await sl(300)}
await p.click('[data-ear-read]');await S('read');await p.goBack();
await go();await p.click('[data-ear-do="exam"]');await p.click('[data-ear-grade="Grade 8"]');await S('g8');
console.log(errs.join()||'no errors');await b.close()})()
