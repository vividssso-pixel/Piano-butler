// the plain reader (Read & listen) at given moments of one chapter:  node rd.js <chapter key> <width> <height> <clip:seconds,...>
// one picture per moment, with the page and its lights as a reader sees them.
const {open,chromium}=require('/home/claude/la/rig.js');const fs=require('fs');
const KEY=process.argv[2]||'P3',W=+(process.argv[3]||1280),H=+(process.argv[4]||800),AT=(process.argv[5]||'2:3').split(',').map(s=>s.split(':').map(Number));
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const [ctx,p]=await open(b,(process.env.RD_PAGE||'books/read/index-preview.html')+'#'+KEY,W,H,{mobile:W<700,dpr:W<700?2:1,wait:2500});
 const dir=`/home/claude/la/shots/rd-${KEY}-${W}${process.env.RD_TAG||''}`;fs.mkdirSync(dir,{recursive:true});
 const out=[];
 for(const [c,t] of AT){
  await p.evaluate(([c,t])=>{if(playing!==c){chain=true;play(c);}audio.currentTime=t;audio.playbackRate=0.07;},[c,t]);
  await p.waitForTimeout(1900);
  const st=await p.evaluate(()=>({page:CH[ci].pages[pi],t:+audio.currentTime.toFixed(2),sub:document.getElementById('sub').textContent.slice(0,70),marks:[...document.querySelectorAll('#ov2 .mkhi,#ov2 .mkblk,#ov2 .mknote,#ov2 .mkkey')].map(e=>{const r=e.getBoundingClientRect();return e.className.replace(/ now/,'*')+' '+Math.round(r.left)+','+Math.round(r.top)+' '+Math.round(r.width)+'x'+Math.round(r.height)}),hl:!!document.querySelector('#ov .hl')}));
  const f=`${dir}/${c}-${String(Math.round(t*10)).padStart(4,'0')}.png`;await p.screenshot({path:f});out.push([c,t,st]);
  console.log(c+':'+t,'page',st.page,'|',st.sub,'|',st.marks.join(' ; '));
 }
 console.log('errors:',JSON.stringify(p._errs));await b.close();
})();
