const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});let bad=0;
for(const w of [320,390,1280]){const p=await b.newPage({viewport:{width:w,height:900}});p.on('pageerror',e=>{bad++;console.log(e.message)});await p.goto('file://'+__dirname+'/sample.html');
if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth)){bad++;console.log(w,'sideways')}
if(w==390)for(const i of [0,1]){await p.locator('button').nth(i).click();const n=await p.locator('section').nth(i).locator('li').count(),seen=new Set(),end=Date.now()+45000;
 while(Date.now()<end){const r=await p.evaluate(i=>{const s=document.querySelectorAll('section')[i],a=s.querySelector('audio');return [[...s.querySelectorAll('li')].map((l,k)=>l.classList.contains('on')?k:-1).filter(k=>k>=0),a.paused]},i);if(r[0].length>1)bad++;r[0].forEach(k=>seen.add(k));if(r[1])break;await p.waitForTimeout(90)}
 console.log('clip',i+1,seen.size+'/'+n,'lines lit');if(seen.size!=n)bad++}
await p.screenshot({path:'/tmp/s'+w+'.png',fullPage:true})}
console.log(bad?'BAD '+bad:'ALL OK');await b.close()})()
