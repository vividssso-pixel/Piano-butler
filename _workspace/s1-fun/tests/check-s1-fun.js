const {chromium}=require('playwright');
(async()=>{
const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
let bad=0;const ok=(c,m)=>{console.log((c?'OK ':'FAIL ')+m);if(!c)bad++};
for(const w of [320,412,1280]){
 const p=await b.newPage({viewport:{width:w,height:900}});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 const reqs=[];p.on('request',r=>{if(/audio\/piano/.test(r.url()))reqs.push(r.url())});
 await p.goto('http://localhost:8765/learn/s1-fun-preview.html',{waitUntil:'load'});
 await p.evaluate(()=>{window._ev=[];const g=window.gtag;window.gtag=function(){if(arguments[0]==='event')window._ev.push([arguments[1],arguments[2]]);};});
 await p.waitForTimeout(500);
 const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
 ok(sw<=w,`${w}: no sideways scroll (${sw})`);
 ok(reqs.length===0,`${w}: no audio before a press`);
 const order=await p.evaluate(()=>[...document.querySelectorAll('main > *')].map(e=>e.id||e.className||e.tagName).join(' | '));
 if(w===412)console.log(order);
 // keyboard inside its box
 const kb=await p.evaluate(()=>{const k=document.getElementById('kb').getBoundingClientRect();return [...document.querySelectorAll('#kb > div')].every(d=>{const r=d.getBoundingClientRect();return r.left>=k.left-1&&r.right<=k.right+1})&&document.querySelectorAll('#kb .w').length===12&&document.querySelectorAll('#kb .bk').length===8});
 ok(kb,`${w}: keyboard 12 white + 8 black inside`);
 // play G white
 await p.click('[data-play="gw"]');
 const seen=[];for(let i=0;i<24;i++){await p.waitForTimeout(250);const on=await p.evaluate(()=>[...document.querySelectorAll('#kb .on')].map(d=>+d.dataset.m));if(on.length&&seen[seen.length-1]!==on[0])seen.push(on[0]);}
 await p.waitForTimeout(1000);
 ok(JSON.stringify(seen)===JSON.stringify([67,69,71,72,74,76,77,79]),`${w}: G white lit order ${seen}`);
 const mark=await p.evaluate(()=>[...document.querySelectorAll('#kb .mark')].map(d=>d.textContent));
 ok(mark.join()==='F',`${w}: F marked after (${mark})`);
 ok(reqs.length>0,`${w}: samples fetched on press (${reqs.length})`);
 await p.click('[data-play="gs"]');await p.waitForTimeout(600);
 await p.click('[data-play="gs"]');await p.waitForTimeout(200);
 const cleared=await p.evaluate(()=>document.querySelectorAll('#kb .on').length===0&&document.querySelector('[data-play="gs"]').textContent.startsWith('▶'));
 ok(cleared,`${w}: Stop clears`);
 // true or not
 await p.click('.tcard[data-k="mozart"] [data-g="true"]');
 await p.click('.tcard[data-k="plants"] [data-g="not"]');
 const t=await p.evaluate(()=>[...document.querySelectorAll('.tcard')].map(c=>c.classList.contains('done')+':'+c.querySelector('.you').textContent+':'+getComputedStyle(c.querySelector('.ans')).display));
 ok(t.every(x=>x.startsWith('true')&&!x.endsWith('none')),`${w}: true/not reveal ${t}`);
 // scale finder overlay
 await p.click('#sfo');await p.waitForTimeout(300);
 const ov=await p.evaluate(()=>({on:document.getElementById('pbd').classList.contains('on'),src:document.querySelector('#pbd iframe').getAttribute('src')}));
 ok(ov.on&&/tool=scale-finder&site=1&key=D&from=learn$/.test(ov.src),`${w}: scale finder overlay ${ov.src}`);
 await p.click('#pbd .x');
 const ev=await p.evaluate(()=>window._ev);
 ok(ev.length>=5&&ev.every(e=>e[1].held===true&&e[1].page==='s1-fun'),`${w}: events held ${ev.map(e=>e[0]).join(',')}`);
 ok(errs.length===0,`${w}: no page errors ${errs}`);
 const sw2=await p.evaluate(()=>document.documentElement.scrollWidth);ok(sw2<=w,`${w}: no sideways scroll after (${sw2})`);
 await p.evaluate(()=>{document.querySelectorAll('iframe').forEach(f=>f.style.height='120px')});
 await p.screenshot({path:`/home/claude/sf/shot-${w}.png`,fullPage:true});
 await p.close();
}
console.log(bad?'FAILURES '+bad:'ALL OK');await b.close();})();
