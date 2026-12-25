// stills of one chapter's lesson screen at given moments:  node sx.js <page name> <width> <height> <part:seconds,...> [tag]
// (parts count from 1). Time nearly stands still while each picture is taken, so a glide has ended and the lights are up.
const {open,chromium}=require('/home/claude/la/rig.js');const fs=require('fs');
const NAME=process.argv[2]||'p3',W=+(process.argv[3]||390),H=+(process.argv[4]||844),AT=(process.argv[5]||'1:5').split(',').map(s=>s.split(':').map(Number)),TAG=process.argv[6]||'';
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const [ctx,p]=await open(b,'learn/'+NAME+'-player-preview.html',W,H,{mobile:W<700,dpr:W<700?2:1,wait:3500});
 const F=()=>p.frames().find(f=>/index-preview/.test(f.url()));
 const dir=`/home/claude/la/shots/sx-${NAME}-${W}${TAG}`;fs.mkdirSync(dir,{recursive:true});
 await p.evaluate(()=>{const e=document.querySelector('.scrbox');if(e)scrollTo(0,Math.max(0,e.getBoundingClientRect().top+scrollY-8));});
 for(const [c,t] of AT){
  await F().evaluate(([i,t])=>{if(playing!==i){chain=true;play(i);}audio.playbackRate=0.07;audio.currentTime=Math.max(0,t-0.12);},[c-1,t]);
  await p.waitForTimeout(1750);
  const box=await p.evaluate(()=>{const r=document.querySelector('.scrbox').getBoundingClientRect();return {x:Math.max(0,r.left),y:Math.max(0,r.top),width:Math.min(r.width,innerWidth),height:Math.min(r.height,innerHeight-Math.max(0,r.top))}});
  const st=await F().evaluate(()=>{const s=pbScr.state();return {t:+s.t.toFixed(2),key:s.key,cam:s.cam&&s.cam.map(v=>+v.toFixed(3)),name:pbScr.name(),page:CH[ci].pages[pi]}});
  await p.screenshot({path:`${dir}/${c}-${String(Math.round(t*10)).padStart(4,'0')}.png`,clip:box});
  console.log(c+':'+t,JSON.stringify(st));
 }
 console.log('errors:',JSON.stringify(p._errs));await b.close();
})();
