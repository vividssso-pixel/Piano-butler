const {open,chromium}=require('/home/claude/la/rig.js');
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 // BEFORE, phone
 {const [ctx,p]=await open(b,'learn/p1.html',390,844,{mobile:true,dpr:3,wait:5000});
  await p.screenshot({path:'shots/B1-first.png'});
  const fr=p.frames().find(f=>/index-preview/.test(f.url()));
  const y=await p.evaluate(()=>{const f=document.getElementById('rl');const b=f.contentWindow.document.getElementById('all').getBoundingClientRect();return Math.round(b.top+f.getBoundingClientRect().top+scrollY)});
  console.log('before: Play button y',y,'= screens',(y/844).toFixed(2));
  await p.evaluate(y=>scrollTo(0,y-200),y); await fr.evaluate(()=>{chain=true;play(3);}); await p.waitForTimeout(600); await fr.evaluate(()=>{audio.currentTime=3.0}); await p.waitForTimeout(1500);
  const pop=await p.evaluate(()=>{const f=document.getElementById('rl'),r=f.getBoundingClientRect(),im=f.contentWindow.document.querySelector('#lens .popl');if(!im)return null;const q=im.getBoundingClientRect();return [Math.round(q.top+r.top),Math.round(q.bottom+r.top)]});
  console.log('before: example picture viewport y',JSON.stringify(pop),'(visible screen 0..844)');
  await p.screenshot({path:'shots/B2-example.png'}); await ctx.close();}
 // AFTER, phone
 {const [ctx,p]=await open(b,'learn/p1-player-preview.html',390,844,{mobile:true,dpr:3,wait:4000});
  await p.screenshot({path:'shots/A1-first.png'});
  const fr=p.frames().find(f=>/index-preview/.test(f.url()));
  await fr.evaluate(()=>{chain=true;play(3);}); await p.waitForTimeout(600); await fr.evaluate(()=>{audio.currentTime=3.0}); await p.waitForTimeout(1500);
  const pop=await p.evaluate(()=>{const f=document.getElementById('rl'),r=f.getBoundingClientRect(),im=f.contentWindow.document.querySelector('#lens .popl img');const q=im.getBoundingClientRect();return [Math.round(q.top+r.top),Math.round(q.bottom+r.top)]});
  console.log('after: example picture viewport y',JSON.stringify(pop));
  await p.screenshot({path:'shots/A2-example.png'});
  await fr.evaluate(()=>{play(1);}); await p.waitForTimeout(500); await fr.evaluate(()=>{audio.currentTime=8.3}); await p.waitForTimeout(1300); await p.screenshot({path:'shots/A3-families.png'});
  await fr.evaluate(()=>{play(2);}); await p.waitForTimeout(500); await fr.evaluate(()=>{audio.currentTime=17.0}); await p.waitForTimeout(1300); await p.screenshot({path:'shots/A4-letters.png'});
  await ctx.close();}
 // laptop
 {const [ctx,p]=await open(b,'learn/p1.html',1280,800,{wait:5000});await p.screenshot({path:'shots/B5-laptop.png'});
  const y=await p.evaluate(()=>{const f=document.getElementById('rl');const b=f.contentWindow.document.getElementById('all').getBoundingClientRect();return Math.round(b.top+f.getBoundingClientRect().top+scrollY)});console.log('before laptop: Play y',y,(y/800).toFixed(2));await ctx.close();}
 {const [ctx,p]=await open(b,'learn/p1-player-preview.html',1280,800,{wait:4000});await p.screenshot({path:'shots/A5-laptop.png'});await ctx.close();}
 await b.close();
})().catch(e=>{console.error('FAIL',e.message);process.exit(1)});
