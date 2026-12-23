const {open,chromium}=require('/home/claude/la/rig.js');
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 // widths
 for(const [w,h] of [[320,568],[360,740],[390,844],[768,1024],[1280,800]]){
  const [ctx,p]=await open(b,'learn/p1-player-preview.html',w,h,{mobile:w<700,dpr:2,wait:3000});
  const g=await p.evaluate(()=>{const f=document.getElementById('rl'),r=f.getBoundingClientRect(),d=f.contentWindow.document;const y=s=>{const e=d.querySelector(s).getBoundingClientRect();return [Math.round(e.top+r.top),Math.round(e.bottom+r.top),Math.round(e.width),Math.round(e.height)]};
   const small=[...d.querySelectorAll('#scrbar button,#scrgo')].filter(e=>e.offsetParent).map(e=>{const b=e.getBoundingClientRect();return [e.id,Math.round(b.width),Math.round(b.height)]}).filter(x=>x[1]<44||x[2]<44);
   const over=[...d.querySelectorAll('#scrbar button')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.id);
   const tap=[...document.querySelectorAll('main a,main button')].filter(e=>e.offsetParent).map(e=>{const b=e.getBoundingClientRect();return [e.textContent.trim().slice(0,16),Math.round(b.width),Math.round(b.height)]}).filter(x=>x[2]<44);
   return {mode:d.documentElement.className,frame:[Math.round(r.top),Math.round(r.height)],go:y('#scrgo'),play:y('#sbPlay'),small,over,tap,docW:document.documentElement.scrollWidth,fW:d.documentElement.scrollWidth-f.clientWidth}});
  console.log(w+'x'+h,JSON.stringify(g),'firstScreenPlay',g.go[1]<=h,'barPlay',g.play[1]<=h,'errs',p._errs.length);
  if(w===320||w===768){await p.screenshot({path:`shots/w${w}.png`});}
  await ctx.close();
 }
 // dark system setting: the screen stays light
 {const ctx=await b.newContext({viewport:{width:390,height:844},colorScheme:'dark'});await ctx.close();}
 {const [ctx,p]=await open(b,'learn/p1-player-preview.html',390,844,{mobile:true,dpr:2,wait:500});await p.emulateMedia({colorScheme:'dark'});await p.waitForTimeout(2500);
  console.log('DARK',JSON.stringify(await p.evaluate(()=>{const d=document.getElementById('rl').contentWindow.document;return {bg:getComputedStyle(d.body).backgroundColor,ink:getComputedStyle(d.getElementById('sub')).color,theme:d.documentElement.getAttribute('data-theme')}})));await ctx.close();}
 // the helper file missing: the old reader shows after the wait
 {const [ctx,p]=await open(b,'about:blank',390,844,{mobile:true,dpr:2,wait:100});await ctx.route('**/lesson-screen.js*',r=>r.abort());await p.goto('http://pb.test/learn/p1-player-preview.html');await p.waitForTimeout(7200);
  console.log('NO SCRIPT',JSON.stringify(await p.evaluate(()=>{const f=document.getElementById('rl');return {wait:document.documentElement.classList.contains('scr-wait'),vis:getComputedStyle(f).visibility,mode:f.contentWindow.document.documentElement.className,h:f.offsetHeight,play:!!f.contentWindow.document.getElementById('all')}})));await ctx.close();}
 // real time: the end of part 1 runs into part 2
 {const [ctx,p]=await open(b,'learn/p1-player-preview.html',390,844,{mobile:true,dpr:2,wait:3000});
  await p.frameLocator('#rl').locator('#zoom').click({position:{x:40,y:20}});await p.waitForTimeout(800);
  const fr=p.frames().find(f=>/index-preview/.test(f.url()));await fr.evaluate(()=>{audio.currentTime=25.0});
  const seen=[];for(let i=0;i<9;i++){await p.waitForTimeout(1000);seen.push(await fr.evaluate(()=>{const s=pbScr.state();return s.playing+':'+s.key+':'+s.t.toFixed(1)+':'+document.querySelectorAll('.mkkey,.mkblk').length}))}
  console.log('RUN',seen.join('  '));
  console.log('EVENTS',JSON.stringify(await p.evaluate(()=>(window.dataLayer||[]).filter(a=>a[0]==='event').map(a=>a[1]+(a[2]&&a[2].held?'(held)':'')))),'errs',JSON.stringify(p._errs));
  // tap on the stage pauses; tap again resumes
  await p.frameLocator('#rl').locator('#zoom').click({position:{x:40,y:20}});await p.waitForTimeout(300);const a=await fr.evaluate(()=>audio.paused);await p.frameLocator('#rl').locator('#zoom').click({position:{x:40,y:20}});await p.waitForTimeout(300);const c=await fr.evaluate(()=>audio.paused);console.log('STAGE TAP paused then playing:',a,!c,'tabs',ctx.pages().length);
  await ctx.close();}
 await b.close();
})().catch(e=>{console.error('FAIL',e.message);process.exit(1)});
