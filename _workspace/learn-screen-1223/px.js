// one example after another (the end of a part with an example, into the next part with another): is the new
// picture ever drawn in the old one's place?   node px.js <page name> <part from 1> <from second> [width] [height]
// every animation frame: the example's picture file, its wrapper's place and cut, whether it can be seen, the ghosts.
const {open,chromium}=require('/home/claude/la/rig.js');
const NAME=process.argv[2]||'p3',PART=+(process.argv[3]||4),FROM=+(process.argv[4]||17),W=+(process.argv[5]||390),H=+(process.argv[6]||844);
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const [ctx,p]=await open(b,'learn/'+NAME+'-player-preview.html',W,H,{mobile:W<700,dpr:W<700?2:1,wait:3500});
 const F=()=>p.frames().find(f=>/index-preview/.test(f.url()));
 await F().evaluate(([a,t])=>{window.__px=[];chain=true;play(a-1);audio.currentTime=t;const n0=a-1;
   // sampled right after every animation-frame callback of the page has run (the reader's own frame and the screen's
   // hook included), so the last sample of a frame is what that frame paints
   const raf=window.requestAnimationFrame.bind(window);let fid=0;
   window.requestAnimationFrame=cb=>raf(ts=>{cb(ts);if(window.__pxOn)snap(ts);});
   const snap=(ts)=>{const s=pbScr.state(),box=document.querySelector('#lens .popl'),w=box&&box.querySelector('.popw:not(.scgone):not(.scold)'),im=w&&w.querySelector('img');
     const row=[s.playing,+audio.currentTime.toFixed(3),im?im.src.replace(/^.*\//,'').replace(/\?.*$/,''):'',im?im.naturalWidth+'x'+im.naturalHeight:'',w?w.style.transform:'',w?w.style.clipPath:'',w?(w.style.visibility||'visible'):'',w?w.style.width+' '+w.style.height:'',box?+getComputedStyle(box).opacity:-1,box?box.querySelectorAll('.scgone,.scold').length:0,s.key];
     row.push(ts);if(__px.length&&__px[__px.length-1][11]===ts)__px[__px.length-1]=row;else __px.push(row);
     if(!((s.playing===n0||s.playing===n0+1&&audio.currentTime<4)&&__px.length<3000)){window.__pxOn=false;window.__pxDone=true;}};
   window.__pxOn=true;},[PART,FROM]);
 const t0=Date.now();while(Date.now()-t0<60000){if(await F().evaluate(()=>!!window.__pxDone))break;await p.waitForTimeout(400);}
 const L=await F().evaluate(()=>__px);
 // wrong: a picture in a wrapper that has another picture's shape (stretched), or the first frame of a new picture
 // still at the place and cut of the picture before it
 let bad=0,prev='',prevSrc='',prevPlace='';const seen=[];
 for(const r of L){const sig=r[2]+'|'+r[4]+'|'+r[5]+'|'+r[7]+'|'+r[6],place=r[4]+'|'+r[5]+'|'+r[7];
   if(sig!==prev){seen.push(`${r[0]+1}@${r[1]} ${r[2]} ${r[3]} ${r[6]} op${r[8]} ghosts${r[9]} | ${r[4]} | ${r[5].slice(0,60)} | ${r[7]}`);prev=sig;}
   if(r[2]&&r[6]==='visible'&&r[8]>0.05){
     const [nw,nh]=r[3].split('x').map(Number),[ww,wh]=r[7].split(' ').map(parseFloat);
     if(nw&&ww&&Math.abs(ww/wh-nw/nh)>0.02)bad++;                       // stretched
     else if(prevSrc&&r[2]!==prevSrc&&place===prevPlace)bad++;         // the new picture where the old one was
     prevSrc=r[2];prevPlace=place;}}
 console.log(seen.join('\n'));
 console.log(`${NAME} from part ${PART} at ${FROM} s, ${W}x${H}: ${L.length} frames; frames with a picture drawn where it does not end up: ${bad}; errors ${JSON.stringify(p._errs)}`);await b.close();
})();
