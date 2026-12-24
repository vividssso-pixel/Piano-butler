// the controls and a turned phone on one chapter's lesson screen:  node c7.js [page]
const {open,chromium}=require('/home/claude/la/rig.js');
const NAME=process.argv[2]||'p2';const out=[];const ok=(n,c,x)=>{out.push((c?'OK  ':'BAD ')+n+(x!==undefined?'  '+JSON.stringify(x):''))};
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const [ctx,p]=await open(b,'learn/'+NAME+'-player-preview.html',390,844,{mobile:true,dpr:2,wait:3500});
 const F=()=>p.frames().find(f=>/index-preview/.test(f.url()));const st=()=>F().evaluate(()=>pbScr.state());
 // 1. back one line from the first line of a part: the last line of the part before
 await F().evaluate(()=>{chain=true;play(2);});await p.waitForTimeout(1300);
 await F().evaluate(()=>document.getElementById('sbPrev').click());await p.waitForTimeout(1500);
 let s=await st();const last=await F().evaluate(()=>{const L=CH[ci].clips[1].l;return L[L.length-1].t0});
 ok('back one line on the first line of part 3: part 2, its last line',s.playing===1&&s.t>=last-0.2&&s.t<last+3,[s.playing,+s.t.toFixed(2),last]);
 await F().evaluate(()=>document.getElementById('sbNext').click());await p.waitForTimeout(1200);s=await st();
 ok('on one line from there: part 3',s.playing===2&&s.t<2.5,[s.playing,+s.t.toFixed(2)]);
 // 2. the camera on "And from one C to the next is an octave?": the five Cs stay, then the octave, at rest when C lights
 await F().evaluate(()=>{chain=true;play(1);audio.currentTime=11.2;});
 const seen=[];for(let i=0;i<70;i++){const r=await F().evaluate(()=>{const s=pbScr.state();return [s.playing,+s.t.toFixed(2),s.cam&&+s.cam[0].toFixed(3),s.cam&&+s.cam[2].toFixed(3),new DOMMatrixReadOnly(getComputedStyle(document.getElementById('stage')).transform).a.toFixed(2)]});seen.push(r);if(r[0]===2&&r[1]>4.6)break;await p.waitForTimeout(110);}
 const p3=seen.filter(r=>r[0]===2);const views=[...new Set(p3.map(r=>r[2]+'+'+r[3]))];const atC=p3.filter(r=>r[1]>=3.66&&r[1]<=3.95);const sc=[...new Set(atC.map(r=>r[4]))];
 ok('part 3 line 1: two views only (five Cs, then the octave), never the whole keyboard',views.length===2&&views[0]==='0.2+0.525'&&views[1]==='0.305+0.315',views);
 ok('the camera is at rest when C lights (3.69 s)',sc.length===1,[sc,atC.map(r=>r[1])]);
 // 3. the phone is turned while the talk runs, and turned back
 await F().evaluate(()=>{chain=true;play(1);audio.currentTime=3;});await p.waitForTimeout(700);
 await p.setViewportSize({width:844,height:390});await p.waitForTimeout(1300);
 let r=await p.evaluate(()=>{const f=document.getElementById('rl'),b=f.getBoundingClientRect(),z=f.contentDocument.getElementById('zoom').getBoundingClientRect(),c=f.contentDocument.getElementById('sub').getBoundingClientRect();return {top:Math.round(b.top+z.top),bottom:Math.round(b.top+z.bottom),cap:Math.round(b.top+c.bottom),h:innerHeight}});
 ok('on its side: the picture and the caption are on the screen',r.top>=0&&r.cap<=r.h,r);
 await p.setViewportSize({width:390,height:844});await p.waitForTimeout(1300);
 r=await p.evaluate(()=>{const f=document.getElementById('rl'),b=f.getBoundingClientRect(),z=f.contentDocument.getElementById('zoom').getBoundingClientRect(),c=f.contentDocument.getElementById('sub').getBoundingClientRect();return {top:Math.round(b.top+z.top),bottom:Math.round(b.top+z.bottom),cap:Math.round(b.top+c.bottom),h:innerHeight}});
 ok('turned back: the picture and the caption are on the screen',r.top>=0&&r.cap<=r.h,r);
 s=await st();ok('still playing after the turns',s.playing===1&&!s.paused,[s.playing,s.paused]);
 ok('no errors',p._errs.length===0,p._errs.slice(0,2));
 console.log(out.join('\n'));await b.close();
})().catch(e=>{console.log(out.join('\n'));console.error('FAIL',e.message.slice(0,400));process.exit(1)});
