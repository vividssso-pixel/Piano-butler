// Pictures for her (deviceScaleFactor 2): node pics.js <out dir>   (node serve.js <site> 8765 & first)
const {chromium}=require('playwright');const fs=require('fs');const OUT=process.argv[2];fs.mkdirSync(OUT,{recursive:true});
const A='http://localhost:8765/analysis/debussy-clair-de-lune.html';
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const shot=async(p,sel,file,pad)=>{pad=pad||8;const r=await p.$eval(sel,e=>{const r=e.getBoundingClientRect();return{x:r.left,y:r.top+scrollY,width:r.width,height:r.height}});
  await p.screenshot({path:OUT+'/'+file,fullPage:true,clip:{x:Math.max(0,r.x-pad),y:Math.max(0,r.y-pad),width:Math.min(r.width+2*pad,p.viewportSize().width),height:r.height+2*pad}})};
 for(const [w,touch] of [[390,true],[1280,false]]){const c=await b.newContext({viewport:{width:w,height:900},deviceScaleFactor:2,isMobile:touch,hasTouch:touch});const p=await c.newPage();
  await p.route(/googletagmanager/,r=>r.abort());await p.goto(A,{waitUntil:'load'});await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await p.waitForTimeout(1200);
  await p.evaluate(()=>{const m=document.querySelector('.modes');if(m)m.style.position='static'});
  // 01 the top: title, map, Listen first
  const top=await p.evaluate(()=>{const a=document.querySelector('.kick').getBoundingClientRect(),z=document.querySelector('.listen').getBoundingClientRect();return{y:a.top+scrollY-10,h:z.bottom-a.top+20}});
  await p.screenshot({path:`${OUT}/01-top-map-${w}.png`,fullPage:true,clip:{x:0,y:top.y,width:w,height:top.h}});
  if(w===1280){
   // 02 one piece while playing
   await p.$eval('#p8',e=>e.scrollIntoView());await p.click('#p8 .play');await p.waitForTimeout(6500);await shot(p,'#p8','02-piece-8-playing-1280.png');await p.click('#p8 .play');
   // 03 the rhythm grids while playing
   for(const [i,mode,t] of [[1,'steady',3500],[2,'rubato',5200],[3,'slow',4200],[4,'steady',4800]]){await p.$eval('#r'+i,e=>e.scrollIntoView());await p.click(`#r${i} .spd button[data-v="${mode}"]`);await p.click(`#r${i} .play`);await p.waitForTimeout(t);
    await shot(p,'#r'+i,`03-rhythm-${i}-playing-${mode}-1280.png`);await p.click(`#r${i} .play`);await p.waitForTimeout(200)}
   // 04 the whole map while playing (jump to bar 51 so the return is lit)
   await p.$eval('#whole',e=>e.scrollIntoView());await p.click('#wplay');await p.waitForTimeout(800);await p.click('#map .pcs button[data-go="p15"]');await p.waitForTimeout(4000);
   const r=await p.evaluate(()=>{const a=document.getElementById('whole').getBoundingClientRect(),z=document.querySelector('#whole ~ .bar').getBoundingClientRect();return{y:a.top+scrollY-10,h:z.bottom-a.top+20}});
   await p.screenshot({path:`${OUT}/04-whole-map-playing-1280.png`,fullPage:true,clip:{x:250,y:r.y,width:780,height:r.h}});await p.click('#wplay')}
  else{await p.$eval('#p8',e=>e.scrollIntoView());await p.click('#p8 .play');await p.waitForTimeout(6500);await shot(p,'#p8','02-piece-8-playing-390.png',4);await p.click('#p8 .play');
   await p.$eval('#r2',e=>e.scrollIntoView());await p.click('#r2 .play');await p.waitForTimeout(5000);await shot(p,'#r2','03-rhythm-2-playing-steady-390.png',4);await p.click('#r2 .play')}
  // 05 practice
  const q=await c.newPage();await q.route(/googletagmanager/,r=>r.abort());await q.goto(A.replace('.html','-practice.html')+'#p8',{waitUntil:'load'});await q.waitForTimeout(800);
  await q.evaluate(()=>{const m=document.querySelector('.modes');if(m)m.style.position='static'});await q.click('#play');await q.waitForTimeout(4000);if(w===390)await q.$eval('#kno',e=>e.scrollIntoView());
  await q.screenshot({path:`${OUT}/05-practice-${w}.png`,fullPage:false});await q.click('#play');
  await c.close()}
 await b.close();console.log('done')})();
