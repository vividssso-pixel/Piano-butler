const {open,chromium}=require('/home/claude/la/rig.js');
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const [ctx,p]=await open(b,'learn/p1-player-preview.html',390,844,{mobile:true,dpr:3,wait:3500});
 const info=async()=>p.evaluate(()=>{const f=document.getElementById('rl'),r=f.getBoundingClientRect(),w=f.contentWindow,d=w.document;
   const q=s=>{const e=d.querySelector(s);if(!e)return null;const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top+r.top),Math.round(b.width),Math.round(b.height),getComputedStyle(e).display]};
   return {wait:document.documentElement.classList.contains('scr-wait'),frame:[Math.round(r.top),Math.round(r.height)],scr:d.documentElement.className,state:w.pbScr&&w.pbScr.state(),go:q('#scrgo'),sheet:q('#zoom'),sub:q('#sub'),bar:q('#scrbar'),play:q('#sbPlay'),parts:d.getElementById('sbParts')&&d.getElementById('sbParts').textContent,cap:d.getElementById('sub').textContent,docW:document.documentElement.scrollWidth,fdocW:d.documentElement.scrollWidth,pageH:document.documentElement.scrollHeight,drillLoaded:!document.getElementById('dr').hidden}});
 console.log('IDLE',JSON.stringify(await info()));
 await p.screenshot({path:'shots/n-idle.png'});
 console.log('errs',JSON.stringify(p._errs),'bytes',p._req.reduce((a,x)=>a+x[1],0),'reqs',p._req.length,'appjs',p._req.some(x=>/drills\.app/.test(x[0])));
 // play
 await p.frameLocator('#rl').locator('#scrgo').click();
 await p.waitForTimeout(5200);
 console.log('PLAY5',JSON.stringify(await info()));
 await p.screenshot({path:'shots/n-play1.png'});
 const fr=p.frames().find(f=>/index-preview/.test(f.url()));
 const at=async(clip,t,name)=>{await fr.evaluate(([c,t])=>{chain=true;play(c);audio.currentTime=t;},[clip,t]);await p.waitForTimeout(1300);const i=await info();console.log(name,JSON.stringify({state:i.state,cap:i.cap.slice(0,70),parts:i.parts,frame:i.frame,play:i.play}));await p.screenshot({path:'shots/n-'+name+'.png'});};
 await at(1,6.0,'c2-families'); await at(1,19.6,'c2-rule'); await at(2,15.5,'c3-letters'); await at(2,33,'c3-trap'); await at(3,3,'c4-q'); await at(3,15,'c4-a'); await at(6,5,'c7-long'); await at(6,20,'c7-play');
 console.log('errs',JSON.stringify(p._errs));
 await b.close();
})().catch(e=>{console.error('FAIL',e.message);process.exit(1)});
