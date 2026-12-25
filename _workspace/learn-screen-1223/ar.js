// the screen's shape at six sizes (a hand-set camera box counts on 2 : 1):  node ar.js <page name>
const {open,chromium}=require('/home/claude/la/rig.js');
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 for(const [w,h] of [[320,568],[390,844],[768,1024],[1280,800],[844,390],[568,320]]){
  const [ctx,p]=await open(b,'learn/'+(process.argv[2]||'p3')+'-player-preview.html',w,h,{mobile:w<900&&h<900||w<700,dpr:1,wait:3000});
  const f=p.frames().find(f=>/index-preview/.test(f.url()));
  const r=await f.evaluate(()=>{const s=document.getElementById('zoom'),st=document.getElementById('stage');return [s.clientWidth,s.clientHeight,+(s.clientWidth/s.clientHeight).toFixed(3),st.clientWidth,st.clientHeight]});
  console.log(w+'x'+h,JSON.stringify(r));await ctx.close();}
 await b.close();})();
