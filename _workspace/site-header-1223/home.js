const {chromium}=require('playwright');const {open}=require('/home/claude/s3/rig.js');
(async()=>{const b=await chromium.launch();let bad=0;const say=(ok,m)=>{console.log((ok?'ok  ':'BAD ')+m);if(!ok)bad++;};
for(const pg of ['index.html','home-preview.html'])for(const w of [320,390,1280]){
 const [ctx,p]=await open(b,'new',pg,w,w<500?844:900);await p.waitForTimeout(1500);
 let d=await p.evaluate(()=>({extra:document.getElementById('pbh-extra').children.length,rootHeader:!!document.querySelector('#root header'),topnav:!!document.querySelector('.pb-topnav'),sh:document.documentElement.scrollHeight,ih:innerHeight,txt:document.getElementById('root').innerText.length}));
 say(d.extra===0&&!d.rootHeader&&!d.topnav&&d.txt>200,`${pg} ${w} no lists: ${JSON.stringify(d)}`);
 if(pg==='index.html'&&w!==320)await p.screenshot({path:`shots/home-${w}.png`});
 await p.evaluate(()=>{localStorage.setItem('pb_lists_v1',JSON.stringify([{id:'t1',name:'Test list',pieces:[]}]));window.dispatchEvent(new Event('pb_lists_changed'));});await p.waitForTimeout(300);
 d=await p.evaluate(()=>{const e=document.getElementById('pbh-extra');const bt=e.querySelector('button');if(!bt)return {none:true};const r=bt.getBoundingClientRect();const as=[...document.querySelectorAll('.pbh-nav a')].map(a=>a.getBoundingClientRect());const lg=document.querySelector('.pbh-logo').getBoundingClientRect();const hit=(a)=>!(r.right<a.left||r.left>a.right||r.bottom<a.top||r.top>a.bottom);
  return {text:bt.innerText.trim(),right:Math.round(r.right),top:Math.round(r.top),overlapNav:as.some(hit),overlapLogo:hit(lg),iw:innerWidth,oneLine:new Set(as.map(a=>Math.round(a.top))).size===1,sw:document.documentElement.scrollWidth,navRight:Math.round(as[2].right)};});
 say(!d.none&&d.text==='My Lists'&&d.right<=d.iw&&!d.overlapNav&&!d.overlapLogo&&d.oneLine&&d.sw<=d.iw+1,`${pg} ${w} My Lists button ${JSON.stringify(d)}`);
 if(pg==='index.html'&&w!==320)await p.screenshot({path:`shots/home-lists-${w}.png`,clip:{x:0,y:0,width:w,height:140}});
 await p.locator('#pbh-extra button').click();await p.waitForTimeout(300);
 const open2=await p.evaluate(()=>/Test list/.test(document.body.innerText));say(open2,`${pg} ${w} My Lists opens the panel`);
 // search still works
 say(p._errs.length===0,`${pg} ${w} errors ${p._errs.length} ${p._errs[0]||''}`);
 await ctx.close();}
await b.close();console.log(bad?'BAD '+bad:'ALL OK');})();
