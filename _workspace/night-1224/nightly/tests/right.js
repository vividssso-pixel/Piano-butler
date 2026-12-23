const {open,chromium}=require('./t-nn.js');
(async()=>{const b=await chromium.launch();
 for(const lang of ['','&lang=ko']){const [ctx,p]=await open(b,'new','drills.html?drill=note-names&tab=drill&level=1'+lang,390,844);
 for(let q=0;q<10;q++){await p.evaluate(()=>{const card=[...document.querySelectorAll('.card')].find(c=>/Question\s*\d+|문제/.test(c.textContent));const svg=card.querySelector('svg');const whites=[...svg.querySelectorAll('rect')].filter(r=>r.getBoundingClientRect().height>60).sort((a,b)=>a.getBoundingClientRect().left-b.getBoundingClientRect().left);
  const wk=whites.filter(r=>r.getBoundingClientRect().height>120);const lit=wk.findIndex(r=>r.getAttribute('stroke')==='#e4572e'||/fbe|fde|e4572e/i.test(r.getAttribute('fill')||''));
  const L='CDEFGAB'[lit];const btn=[...card.querySelectorAll('.nn-letters button')].find(x=>x.textContent.trim().startsWith(L)||x.textContent.includes(L));btn.click();});
  await p.waitForTimeout(300);await p.evaluate(()=>{const b=[...document.querySelectorAll('.card button')].filter(x=>x.offsetParent&&/next|finish|see|다음|결과/i.test(x.textContent));if(b[0])b[0].click();});await p.waitForTimeout(350);}
 console.log(lang||'en',(await p.evaluate(()=>document.querySelector('.card').innerText.replace(/\s+/g,' ').slice(0,80))),'errs',p._errs.length);await ctx.close();}
 await b.close();})().catch(e=>console.error('FAIL',e.message.slice(0,300)));
