const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;const ok=(c,m)=>{console.log((c?'OK ':'FAIL ')+m);if(!c)bad++};
for(const w of [390,1280]){
 const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:2});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 const reqs=[];p.on('request',r=>{if(/audio\/piano/.test(r.url()))reqs.push(r.url())});
 await p.goto('http://localhost:8765/learn/s1-six-preview.html',{waitUntil:'load'});
 await p.evaluate(()=>{window._ev=[];window.gtag=function(){if(arguments[0]==='event')window._ev.push([arguments[1],arguments[2]]);};});
 await p.waitForTimeout(2500);
 const sw=await p.evaluate(()=>document.documentElement.scrollWidth);ok(sw<=w,`${w} no sideways scroll ${sw}`);
 ok(reqs.length===0,`${w} no audio before a press`);
 const secs=await p.evaluate(()=>[...document.querySelectorAll('main > section')].map(s=>s.id).join(','));ok(secs==='q1,idea,listen,try,good,check',`${w} sections ${secs}`);
 const boxes=await p.evaluate(()=>{const out=new Set();document.querySelectorAll('main *').forEach(e=>{const c=getComputedStyle(e);if(e.offsetParent===null&&e.tagName!=='DETAILS')return;const bw=['Top','Right','Bottom','Left'].filter(s=>parseFloat(c['border'+s+'Width'])>0&&c['border'+s+'Style']!=='none');if(bw.length)out.add((e.className||e.tagName)+':'+bw.join('')+':'+c.borderLeftColor)});return [...out]});
 console.log(w,'bordered:',boxes.join(' | '));
 ok(await p.evaluate(()=>!document.getElementById('gtk').open),`${w} good to know collapsed`);
 await p.screenshot({path:`./s1-six-${w}-full.png`,fullPage:true});
 await p.screenshot({path:`./s1-six-${w}-top.png`});
 // play G white
 await p.click('[data-play="gw"]');const seen=[];for(let i=0;i<24;i++){await p.waitForTimeout(250);const on=await p.evaluate(()=>[...document.querySelectorAll('#kb .on')].map(d=>+d.dataset.m));if(on.length&&seen[seen.length-1]!==on[0])seen.push(on[0]);}
 await p.waitForTimeout(1000);ok(JSON.stringify(seen)==='[67,69,71,72,74,76,77,79]',`${w} G white order ${seen}`);
 ok((await p.evaluate(()=>[...document.querySelectorAll('#kb .mark')].map(d=>d.textContent).join()))==='F',`${w} F marked`);
 await p.click('#gtk summary');await p.click('#rv1 summary');
 const as=await p.$$('.ans summary');for(const a of as)await a.click();
 await p.waitForTimeout(400);
 const t=await p.evaluate(()=>document.querySelector('.ans:last-of-type').textContent);
 ok(/Chopin left it until/.test(await p.evaluate(()=>document.querySelectorAll('.ans')[2].textContent)),`${w} Q3 reveals Chopin`);
 const ev=await p.evaluate(()=>window._ev.map(e=>e[0]+(e[1].held?'+h':'')+(e[1].page==='s1-six'?'+p':'')));console.log(w,'events',ev.join(','));
 await p.screenshot({path:`./s1-six-${w}-open-full.png`,fullPage:true});
 ok(errs.length===0,`${w} no page errors ${errs}`);
}
await b.close();console.log(bad?'FAILS '+bad:'ALL OK');})();
