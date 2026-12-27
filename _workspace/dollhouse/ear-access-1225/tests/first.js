// DIR=L77 W=390 node ea/first.js : a visitor's first test of every grade (p68). STU=1: a student link, nothing locked
const pw=require('playwright');const {mk}=require('../lad.js');const W=+(process.env.W||390),STU=process.env.STU,G4=process.env.G4,sl=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{const b=await pw.chromium.launch();let bad=0,opened=0,locks=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};const {p,errs}=await mk(b,W);
if(STU)await p.addInitScript(()=>localStorage.setItem('pb_link_token_v1','a'.repeat(40)));
await p.goto('http://pb.test/ear-training/'+(G4?'grade-4/':'')+(STU?'':'?visitor=1'));await p.waitForSelector(G4?'[data-ear-grade-page]':'[data-ear-home]',{timeout:60000});await sl(600);
const side=async n=>ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'side '+n);
const gs=G4?['Grade 4']:await p.$$eval('[data-ear-grade]',x=>x.map(e=>e.dataset.earGrade));ok(G4||gs.length===9,'nine grades');
for(const g of gs){if(!G4)await p.click(`[data-ear-grade="${g}"]`);await sl(250);const rows=await p.$$eval('[data-ear-test-row]',x=>x.map(e=>[e.dataset.earTestRow,e.dataset.testShut,!!e.querySelector('[data-ear-lock]'),+e.dataset.steps]));
 console.log(g,rows.map(r=>r[1]==='1'?'lock':'open'+r[3]).join(' '));ok(!(await p.$('[data-ear-soon]')),g+' soon by itself');
 await p.screenshot({path:`/tmp/f68-${STU?'s':'v'}-${W}-${g.replace(' ','')}.png`,fullPage:true});
 for(let i=0;i<rows.length;i++){const [id,shut,lk,n]=rows[i];ok((shut==='1')===lk,g+i+' lock drawn');if(STU)ok(shut==='0',g+i+' shut for a student');else if(i===0)ok(shut==='0',g+' first shut');else if(!(g==='Grade 2'&&i===2))ok(shut==='1',g+' '+(i+1)+' open');
  await p.click(`[data-ear-test-row="${id}"]`);await sl(200);
  if(shut==='1'){locks++;ok((await p.$$('[data-ear-soon]')).length===1,g+i+' one soon');ok(!(await p.$('[data-step-open]')),g+i+' opened');ok(/first test of every grade/.test(await p.innerText('[data-ear-soon]')),'words');await side(g+' soon');if(g==='Grade 3'&&i===1)await p.screenshot({path:`/tmp/f68-soon-${W}.png`,fullPage:true});if(i===rows.length-1){await p.click(`[data-ear-test-row="${id}"]`);await sl(100);ok(!(await p.$('[data-ear-soon]')),'soon closes')}continue}
  // open: every step on its own page
  ok(await p.$('[data-ep-back]'),g+i+' starts on a step');await p.click('[data-ep-back]');await sl(200);const st=await p.$$eval('[data-step]',x=>x.map(e=>[e.dataset.step,e.dataset.shut]));ok(st.length===n&&st.every(x=>x[1]==='0'),g+i+' steps '+JSON.stringify(st));if(i===0&&g==='Grade 3')await p.screenshot({path:`/tmp/f68-list-${W}.png`,fullPage:true});
  for(const [k] of st){await p.click(`[data-step="${k}"]`);await sl(350);ok(await p.$('[data-step-open]')&&!(await p.$('[data-ear-soon]')),g+' '+k+' did not open');opened++;await side(g+k);await p.click('[data-ep-back]');await sl(150)}
  await p.click('button.ghost-btn:has-text("←")');await sl(200)}
 if(!STU){await p.click('[data-aural="mock-start"]');await sl(150);ok(await p.$('[data-ear-soon^="mock"]')&&!(await p.$('[data-ear-grade-mode="mock"]')),g+' mock');ok((await p.$$('[data-ear-soon]')).length===1,g+' soon twice')}
 await side(g);if(!G4){await p.click('button:has-text("← Ear training")');await sl(200)}}
if(!STU&&!G4){ // Today: random histories with the first tests' steps in them; never a step a visitor cannot open
 const r=await p.evaluate(()=>{const R=Math.random,first=[];EAR_GRADES.forEach(g=>earGradeTests(g)[0].path.forEach(q=>first.push(q)));const all=first.concat(EAR_SKILLS.map(x=>earSteps(x)[0]));let n=0,none=0;const wrong=[];
  for(let i=0;i<400;i++){const a={};localStorage.removeItem(REC_KEY);const now=Date.now();
   all.forEach(q=>{if(R()<0.55){const h=[];let at=now-R()*20*864e5;for(let k=0;k<1+R()*3;k++){h.push([at,R()<0.5?10:4]);at+=R()*5*864e5;if(at>now)break}a[q.d+':'+q.n]=h}});
   window.__h=a;const o=earHist;const ear=R()<0.5?{at:now-R()*5*864e5,start:Object.fromEntries(EAR_SKILLS.map(x=>[x.id,Math.floor(R()*3)]))}:null;
   const keep=getRecord;getRecord=(d,m,k)=>{const h=a[d+':'+m];return h?{history:h.map(x=>({at:x[0],score:x[1]})),best:Math.max(...h.map(x=>x[1])),lastAt:h[h.length-1][0]}:null};
   let used=[];for(let k=0;k<6;k++){const c=earPick({full:false,ear,exam:EAR_GRADES[i%9],used,now});if(!c){none++;break}n++;if(!earFree(c.q.d,c.q.n))wrong.push(c.q.d+':'+c.q.n);used.push(c)}getRecord=keep}
  return{n,none,wrong:wrong.length}});console.log('today picks',JSON.stringify(r));ok(r.n>1500&&!r.wrong,'today sends to a lock')}
if(errs.length)console.log(errs.join('|'));console.log(W,STU?'student':'visitor','opened',opened,'locked rows',locks,bad||errs.length?'BAD '+bad:'ALL OK');await b.close()})()
