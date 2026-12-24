// the camera's move at real speed: the stage's own transform, frame by frame, round one change  node g7.js [page] [part] [from second]
const {open,chromium}=require('/home/claude/la/rig.js');
const NAME=process.argv[2]||'p2',PART=+(process.argv[3]||1),T=+(process.argv[4]||7.3);
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 for(const [w,h] of [[390,844],[1280,800]]){
 const [ctx,p]=await open(b,'learn/'+NAME+'-player-preview.html',w,h,{mobile:w<700,dpr:w<700?2:1,wait:3500});
 const F=p.frames().find(f=>/index-preview/.test(f.url()));
 await F.evaluate(([i,t])=>{chain=true;play(i);audio.currentTime=t;},[PART-1,T]);
 const r=await F.evaluate(()=>new Promise(res=>{const st=document.getElementById('stage'),out=[],t0=performance.now();(function f(){const m=new DOMMatrixReadOnly(getComputedStyle(st).transform);out.push([Math.round(performance.now()-t0),+m.a.toFixed(3),Math.round(m.e),Math.round(m.f),+getComputedStyle(st).opacity]);if(performance.now()-t0<1900)requestAnimationFrame(f);else res(out)})()}));
 // the stretch where the scale changes
 let i0=r.findIndex((x,i)=>i&&x[1]!==r[i-1][1]),i1=r.length-1;while(i1>0&&r[i1][1]===r[i1-1][1])i1--;
 const seg=r.slice(Math.max(0,i0-1),i1+1);const steps=seg.map((x,i)=>i?+(x[1]-seg[i-1][1]).toFixed(3):0).slice(1);
 const mono=steps.every(d=>d>=-0.002)||steps.every(d=>d<=0.002);const maxStep=Math.max(...steps.map(Math.abs));
 console.log(`${w}: frames ${r.length}; the move: ${seg.length-1} frames, ${seg.length?seg[seg.length-1][0]-seg[0][0]:0} ms, scale ${seg[0]&&seg[0][1]} -> ${seg.length&&seg[seg.length-1][1]}; one way only: ${mono}; biggest step ${maxStep}; opacity min ${Math.min(...r.map(x=>x[4]))}`);
 console.log('   every 4th frame [ms, scale, x]:',JSON.stringify(seg.filter((x,i)=>i%4===0).map(x=>[x[0],x[1],x[2]])));
 await ctx.close();}
 await b.close()})().catch(e=>{console.error('FAIL',e.message);process.exit(1)});
