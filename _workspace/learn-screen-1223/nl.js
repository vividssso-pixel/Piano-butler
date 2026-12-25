// lights that must stay lit across lines: in every painted frame between two moments of a part, are N note lights fully up?
//   node nl.js <page name> <part from 1> <from second> <to second> <number of lights> [width] [height]
const {open,chromium}=require('/home/claude/la/rig.js');
const NAME=process.argv[2]||'p3',PART=+(process.argv[3]||3),A=+(process.argv[4]||16.9),B=+(process.argv[5]||30.4),N=+(process.argv[6]||2),W=+(process.argv[7]||390),H=+(process.argv[8]||844);
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const [ctx,p]=await open(b,'learn/'+NAME+'-player-preview.html',W,H,{mobile:W<700,dpr:W<700?2:1,wait:3500});
 const F=()=>p.frames().find(f=>/index-preview/.test(f.url()));
 await F().evaluate(([part,a,bb])=>{window.__nl=[];chain=false;play(part-1);audio.currentTime=Math.max(0,a-0.6);
   const raf=window.requestAnimationFrame.bind(window);
   window.requestAnimationFrame=cb=>raf(ts=>{cb(ts);const t=audio.currentTime;if(t>=a&&t<=bb){const up=[...document.querySelectorAll('#ov2 .mknote')].filter(e=>+getComputedStyle(e).opacity>=0.95&&getComputedStyle(e).display!=='none').length;
     if(__nl.length&&__nl[__nl.length-1][2]===ts)__nl[__nl.length-1]=[+t.toFixed(3),up,ts];else __nl.push([+t.toFixed(3),up,ts]);}if(t>bb||pbScr.state().playing<0)window.__nlDone=true;});},[PART,A,B]);
 const t0=Date.now();while(Date.now()-t0<60000){if(await F().evaluate(()=>!!window.__nlDone))break;await p.waitForTimeout(400);}
 const L=await F().evaluate(()=>__nl);const low=L.filter(r=>r[1]<N);
 console.log(`${NAME} part ${PART}, ${A} to ${B} s, ${W}x${H}: ${L.length} frames, ${low.length} with fewer than ${N} lights fully up`+(low.length?': at '+[...new Set(low.map(r=>r[0].toFixed(1)))].slice(0,12).join(', '):'')+`; errors ${JSON.stringify(p._errs)}`);await b.close();
})();
