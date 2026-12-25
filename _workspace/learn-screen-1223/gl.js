// every camera move of a part, at real speed: does the picture glide (many steps on the way) or jump (one step)?
//   node gl.js <page name> <part from 1> [width] [height]
// samples the stage's transform every animation frame; a change of the camera's box on the same picture must pass
// through at least 8 different transforms and take 0.5 to 1.0 s.
const {open,chromium}=require('/home/claude/la/rig.js');
const NAME=process.argv[2]||'p3',PART=+(process.argv[3]||2),W=+(process.argv[4]||390),H=+(process.argv[5]||844);
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const [ctx,p]=await open(b,'learn/'+NAME+'-player-preview.html',W,H,{mobile:W<700,dpr:W<700?2:1,wait:3500});
 const F=()=>p.frames().find(f=>/index-preview/.test(f.url()));
 await F().evaluate(([a])=>{window.__gl=[];chain=false;play(a-1);const st=document.getElementById('stage');
   const tick=()=>{const s=pbScr.state();if(s.playing>=0||__gl.length<5){__gl.push([+audio.currentTime.toFixed(3),performance.now(),getComputedStyle(st).transform,s.key,JSON.stringify(s.cam)]);requestAnimationFrame(tick);}else window.__glDone=true;};requestAnimationFrame(tick);},[PART]);
 const t0=Date.now();while(Date.now()-t0<60000){if(await F().evaluate(()=>!!window.__glDone))break;await p.waitForTimeout(500);}
 const L=await F().evaluate(()=>__gl);let bad=0,n=0;
 for(let i=1;i<L.length;i++){
  if(L[i][4]!==L[i-1][4]&&L[i][3]===L[i-1][3]&&/^f/.test(L[i][3])){   // the box changed on the same picture
   const set=new Set();let j=i,end=L[i][1];for(;j<L.length&&L[j][1]-L[i][1]<1300;j++){set.add(L[j][2]);if(L[j][2]!==L[Math.max(i,j-1)][2])end=L[j][1];}
   const ok=set.size>=8&&end-L[i][1]>=450&&end-L[i][1]<=1050;n++;if(!ok)bad++;
   console.log((ok?'OK  ':'BAD ')+`part ${PART} at ${L[i][0]} s: ${L[i-1][4]} -> ${L[i][4]} | ${set.size} steps in ${Math.round(end-L[i][1])} ms`);
  }}
 console.log(`${NAME} part ${PART} ${W}x${H}: ${n} moves on one picture, ${bad} not gliding; errors ${JSON.stringify(p._errs)}`);await b.close();
})();
