// her 23 Dec 22:28: the button under the lit key must not be the answer
const {open,chromium}=require('/home/claude/la/rig.js');
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 for(const [w,h] of [[1280,800],[768,1024],[390,844],[320,568]]){
  const [ctx,p]=await open(b,'learn/p1-player-preview.html',w,h,{mobile:w<700,dpr:1,wait:3000});
  await p.evaluate(()=>document.getElementById('drill').scrollIntoView());await p.waitForTimeout(6500);
  const dr=()=>p.frames().find(f=>/drills\.html/.test(f.url()));
  let byPos=0,seen=null;
  for(let q=0;q<10;q++){
   const r=await dr().evaluate(()=>{const card=[...document.querySelectorAll('.pb-main .card')].find(c=>/Question\s*\d+/.test(c.textContent));const keys=[...card.querySelector('svg').querySelectorAll('rect')].filter(r=>+r.getAttribute('height')>100);const lit=keys.find(r=>r.getAttribute('stroke')==='#e4572e').getBoundingClientRect();const cx=lit.left+lit.width/2;
     const bs=[...card.querySelectorAll('button.choice-btn')].map(x=>{const r=x.getBoundingClientRect();return {x:x,t:x.textContent.trim(),cx:r.left+r.width/2,cy:r.top,w:Math.round(r.width),h:Math.round(r.height)}});
     const rows=[...new Set(bs.map(b=>Math.round(b.cy)))].sort((a,b)=>a-b);const first=bs.filter(b=>Math.round(b.cy)===rows[0]);
     const under=first.slice().sort((a,b)=>Math.abs(a.cx-cx)-Math.abs(b.cx-cx))[0];   // the button right under the lit key
     const order=bs.slice().sort((a,b)=>a.cy-b.cy||a.cx-b.cx).map(b=>b.t).join('');
     const gap=Math.round(rows[0]-card.querySelector('svg').getBoundingClientRect().bottom);const kb=card.querySelector('svg').getBoundingClientRect();
     const info={order,rows:rows.length,size:[bs[0].w,bs[0].h],gap,rowW:Math.round(Math.max(...first.map(b=>b.cx+b.w/2))-Math.min(...first.map(b=>b.cx-b.w/2))),kbW:Math.round(kb.width),sideways:document.documentElement.scrollWidth>document.documentElement.clientWidth+1};
     under.x.click();return info});
   if(!seen)seen=r;await p.waitForTimeout(350);
   const st=await dr().evaluate(()=>{const c=[...document.querySelectorAll('.pb-main .card')].find(c=>/Question\s*\d+/.test(c.textContent));const m=c.textContent.match(/(\d+) correct/);const b=[...c.querySelectorAll('button')].filter(x=>x.offsetParent&&/next|finish|see/i.test(x.textContent));if(b[0])b[0].click();return m?+m[1]:-1});
   byPos=Math.max(byPos,st);await p.waitForTimeout(450);}
  await p.waitForTimeout(1200);
  const fin=await p.evaluate(()=>{const t=document.getElementById('dr').contentDocument.querySelector('.pb-main .card').textContent;const m=t.match(/Finished\s*(\d+)\s*\/\s*10/);return m?+m[1]:t.slice(0,40)});
  console.log(`${w}x${h}`,JSON.stringify(seen),'score by "the button under the lit key":',fin,'errs',p._errs.length);
  await ctx.close();}
 await b.close();
})().catch(e=>{console.error('FAIL',e.message.slice(0,300));process.exit(1)});
