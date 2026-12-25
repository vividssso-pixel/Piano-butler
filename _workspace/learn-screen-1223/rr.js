// one chapter's lesson screen at real speed:  node rr.js <page name> [width] [height] [from part] [to part]
// logs every 150 ms: the camera, the lit keys and badges against the screen's edges, blank frames; stills at each change.
const {open,chromium}=require('/home/claude/la/rig.js');const fs=require('fs');
const NAME=process.argv[2]||'p2',W=+(process.argv[3]||390),H=+(process.argv[4]||844),FROM=+(process.argv[5]||1),TO=+(process.argv[6]||99);
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const [ctx,p]=await open(b,'learn/'+NAME+'-player-preview.html',W,H,{mobile:W<700,dpr:W<700?2:1,wait:3500});
 const F=()=>p.frames().find(f=>/index-preview/.test(f.url()));
 const dir=`/home/claude/la/shots/rr-${NAME}-${W}${FROM>1?"-from"+FROM:""}`;fs.mkdirSync(dir,{recursive:true});
 const box=await p.evaluate(()=>{const r=document.querySelector('.scrbox').getBoundingClientRect();return {x:Math.max(0,r.left),y:Math.max(0,r.top+scrollY),width:r.width,height:Math.min(r.height,430)}});
 await F().evaluate(([a])=>{chain=true;play(a-1);},[FROM]);
 const log=[];let last={sig:'',name:'',pop:'',clip:-1},shots=0,t0=Date.now(),pend=[];
 const probe=()=>F().evaluate(()=>{const s=document.getElementById('zoom').getBoundingClientRect(),st=pbScr.state(),stg=document.getElementById('stage'),cs=getComputedStyle(stg);
   const vis=e=>{const r=e.getBoundingClientRect();if(!r.width)return null;const ix=Math.max(0,Math.min(r.right,s.right)-Math.max(r.left,s.left)),iy=Math.max(0,Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top));return [+(ix/r.width).toFixed(2),+(iy/r.height).toFixed(2),Math.round(r.left-s.left),Math.round(r.width)]};
   const marks=[...document.querySelectorAll('#ov2 .mkkey,#ov2 .mkblk,#ov2 .mknote,.mkpop .mkkey,.mkpop .mkblk')].map(vis).filter(Boolean);
   const badges=[...document.querySelectorAll('.mkbadge')].filter(e=>getComputedStyle(e).display!=='none').map(e=>{const v=vis(e);return v?[e.textContent.trim(),...v,Math.round(e.getBoundingClientRect().height)]:null}).filter(Boolean);
   const pw=document.querySelector('#lens .popw'),pl=document.querySelector('#lens .popl');const under=!!document.querySelector('.scghost')||(pl&&+getComputedStyle(pl).opacity>0.4);
   return {under,clip:st.playing,t:+st.t.toFixed(2),paused:st.paused,key:st.key,cam:st.cam&&st.cam.map(v=>+v.toFixed(3)),name:pbScr.name(),pop:JSON.stringify(pbScr.pop()),op:+cs.opacity,m:cs.transform,marks,badges,popr:pw?vis(pw):null,sub:document.getElementById('sub').textContent.slice(0,60),zl:document.documentElement.classList.contains('scr-zl'),zr:document.documentElement.classList.contains('scr-zr')}});
 let ended=false;
 while(!ended&&Date.now()-t0<235000){
  const r=await probe();r.w=Date.now()-t0;log.push(r);
  if(r.clip<0||r.clip+1>TO){ended=true;break;}
  const sig=r.key+'|'+JSON.stringify(r.cam)+'|'+r.pop;
  if(sig!==last.sig||r.name!==last.name||r.clip!==last.clip){pend.push({at:Date.now()+(sig!==last.sig?900:250),tag:`${String(r.clip+1)}-${String(Math.round(r.t*10)).padStart(4,'0')}${sig!==last.sig?'-cam':''}${r.name!==last.name&&r.name?'-'+r.name.replace(/\s+/g,''):''}`});last={sig,name:r.name,pop:r.pop,clip:r.clip};}
  const due=pend.filter(x=>x.at<=Date.now());pend=pend.filter(x=>x.at>Date.now());
  for(const d of due.slice(-1)){await p.screenshot({path:`${dir}/${String(++shots).padStart(2,'0')}_${d.tag}.png`,clip:box});}
  await p.waitForTimeout(150);
 }
 fs.writeFileSync(`${dir}/log.json`,JSON.stringify(log));
 // summary
 let cams=[],prev=null,blank=0,outM=0,outB=0,names=[];
 for(const r of log){const sig=r.key+'|'+JSON.stringify(r.cam)+'|'+r.pop;if(sig!==prev){cams.push(`${r.clip+1}@${r.t}s ${r.key} ${r.cam?('x'+r.cam[0]+'+'+r.cam[2]+' y'+r.cam[1]+'+'+r.cam[3]):''}${r.pop!=='null'?' cut'+r.pop:''} | ${r.sub}`);prev=sig;}
  if(r.op<0.9&&!r.under)blank++;
  for(const m of r.marks){if(m[0]<0.98||m[1]<0.55)outM++;}
  for(const bd of r.badges){if(bd[1]<0.99||bd[2]<0.99)outB++;}
  if(r.name&&(names.length===0||names[names.length-1].split(' @')[0]!==r.name))names.push(`${r.name} @${r.clip+1}:${r.t}`);}
 console.log(`${NAME} ${W}x${H}: ${log.length} states, ${(log[log.length-1].w/1000).toFixed(0)} s, ${shots} stills`);
 console.log('camera changes:',cams.length,'\n  '+cams.join('\n  '));
 console.log('frames where the picture is fading in over white (nothing under it):',blank,'| lit keys cut (under 98% across or 55% up):',outM,'| badges cut:',outB);
 console.log('names shown:',names.join(' · '));
 console.log('errors:',JSON.stringify(p._errs.slice(0,3)));
 await b.close();
})().catch(e=>{console.error('FAIL',e.message.slice(0,500));process.exit(1)});
