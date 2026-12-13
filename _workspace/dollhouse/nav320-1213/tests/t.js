const { openPage, chromium } = require('./open.js');
(async()=>{const b=await chromium.launch();
 for (const q of ['?tool=metronome&site=1','?tool=scale-finder','?drill=listen-sing&site=1'])
 for (const dir of ['before','after']) for (const w of [320,360,375,390,1280]){
  const {ctx,p,errs}=await openPage(b,dir,w,800,q,2);
  const r=await p.evaluate(()=>{const sw=document.documentElement.scrollWidth-innerWidth; const nav=document.querySelector('nav[aria-label="Sections"]');
   let nv=null; if(nav){const as=[...nav.querySelectorAll('a')]; nv={rows:new Set(as.map(a=>Math.round(a.getBoundingClientRect().top))).size,right:Math.round(Math.max(...as.map(a=>a.getBoundingClientRect().right))),h:Math.round(nav.getBoundingClientRect().height)};}
   const row=document.querySelector('.md-row'), md=document.querySelector('.md'); let rw=null;
   if(row&&md){const mr=md.getBoundingClientRect(), cs=getComputedStyle(md); const btns=[...row.querySelectorAll('button')].map(x=>x.getBoundingClientRect()); rw={left:Math.round(btns[0].left-mr.left-parseFloat(cs.paddingLeft)),right:Math.round(mr.right-parseFloat(cs.paddingRight)-btns[2].right),w:btns.map(x=>Math.round(x.width)).join('/'),h:Math.round(btns[0].height)};
     const dial=document.querySelector('.md-dial').getBoundingClientRect(); rw.dial=[Math.round(dial.left-mr.left),Math.round(mr.right-dial.right)];}
   return {sw,nv,rw};});
  console.log(q.padEnd(28),dir.padEnd(6),w,JSON.stringify(r),errs.join('|').slice(0,120));
  if(w<=375 && q.includes('metronome')) await p.screenshot({path:`pics/metro-${w}-${dir}.png`});
  if(w===320 && !q.includes('metronome')) await p.screenshot({path:`pics/${q.includes('scale')?'sf':'ear'}-${w}-${dir}.png`});
  await ctx.close();}
 await b.close();})();
