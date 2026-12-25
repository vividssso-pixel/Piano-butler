// one chapter's lesson screen, line by line:  node t7.js <page name, e.g. p2> [right answers 0-10]
const {open,chromium}=require('/home/claude/la/rig.js');
const NAME=process.argv[2]||'p2',GOOD=process.argv[3]===undefined?9:+process.argv[3];
const out=[];const ok=(n,c,x)=>{out.push((c?'OK  ':'BAD ')+n+(x!==undefined?'  '+JSON.stringify(x):''))};
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const F=p=>p.frames().find(f=>/index-preview/.test(f.url()));
 // 1. the still and the reserved height
 for(const [w,h] of [[320,568],[390,844],[768,1024],[1280,800],[844,390],[568,320]]){
  const [ctx,p]=await open(b,'about:blank',w,h,{mobile:w<700||h<500,dpr:1,wait:50});
  let hold=true;await ctx.route('**/index-preview.html*',async r=>{while(hold)await new Promise(z=>setTimeout(z,50));r.fallback()});
  p.goto('http://pb.test/learn/'+NAME+'-player-preview.html').catch(()=>{});await p.waitForTimeout(1500);
  const pre=await p.evaluate(()=>{const f=document.getElementById('rl'),im=document.querySelector('.scrbox .ph img'),ph=im.getBoundingClientRect();return {h:f.offsetHeight,ph:[Math.round(ph.left),Math.round(ph.top+scrollY),Math.round(ph.width),Math.round(ph.height)],ok:im.naturalWidth>0}});
  hold=false;await p.waitForTimeout(3500);
  const post=await p.evaluate(()=>{const f=document.getElementById('rl'),r=f.getBoundingClientRect(),d=f.contentWindow.document,im=[...d.querySelectorAll('.scf')].find(e=>e.style.display==='block').getBoundingClientRect(),g=d.getElementById('scrgo').getBoundingClientRect();
   const small=[...d.querySelectorAll('#scrbar button,#scrgo')].filter(e=>e.offsetParent).map(e=>{const b=e.getBoundingClientRect();return [e.id,Math.round(b.width),Math.round(b.height)]}).filter(x=>x[1]<44||x[2]<44);
   return {h:f.offsetHeight,fig:[Math.round(im.left+r.left),Math.round(im.top+r.top+scrollY),Math.round(im.width),Math.round(im.height)],go:Math.round(g.bottom+r.top),docW:document.documentElement.scrollWidth,fW:d.documentElement.scrollWidth-f.clientWidth,small,cam:f.contentWindow.pbScr.state().cam,cap:d.getElementById('sub').textContent}});
  const d=k=>Math.abs(pre.ph[k]-post.fig[k]);
  ok(`${w}x${h} still = first picture, height reserved`,pre.ok&&Math.abs(pre.h-post.h)<=2&&d(0)<=2&&d(1)<=2&&d(2)<=3,[pre.h,post.h,pre.ph,post.fig]);
  ok(`${w}x${h} Play on the first screen, no sideways scroll, controls 44+`,post.go<=h&&post.docW<=w&&post.fW<=0&&!post.small.length,[post.go,post.docW,post.fW,post.small]);
  if(w===390)console.log('idle cam',JSON.stringify(post.cam),'| caption:',post.cap);
  await ctx.close();}
 // 2. every line: the picture, the camera, the lit keys inside the screen
 for(const [w,h,tag] of [[390,844,'m'],[1280,800,'d']]){
  const [ctx,p]=await open(b,'learn/'+NAME+'-player-preview.html',w,h,{mobile:w<700,dpr:w<700?2:1,wait:3500});
  const plan=await F(p).evaluate(()=>CH[ci].clips.map((k,i)=>k.l.map((l,j)=>({i,j,t0:l.t0,t1:l.t1,who:l.who,lens:!!l.lens,tx:(l.text||'').slice(0,38),ts:[...new Set((l.mk||[]).filter(m=>m.k!=='hi').map(m=>+(m.t+0.2).toFixed(2)))].slice(0,3)}))).flat());
  const hand=await p.evaluate(()=>(window.PB_LESSON&&PB_LESSON.cam)||{});   // lines whose camera is set by hand: some of the lit keys may be outside the view on purpose
  const PG=await p.evaluate(()=>(window.PB_LESSON&&PB_LESSON.pic)||{});for(const L of plan)if(PG[L.i+':'+L.j])L.lens=false;   // an example's line said over a chapter picture
  const PC=await p.evaluate(()=>(window.PB_LESSON&&PB_LESSON.popcam)||{});   // the same for an example's part named for this line
  let bad=0,rows=[],subH=new Set(),frameH=new Set();
  for(const L of plan){const times=L.ts.length?L.ts.filter(t=>t<L.t1):[L.t0+Math.min(1.2,(L.t1-L.t0)/2)];
   for(const t of times){
    await F(p).evaluate(([i,t])=>{if(playing!==i){chain=true;play(i);}audio.currentTime=t;audio.playbackRate=0.07;},[L.i,t]);await p.waitForTimeout(1050);   // time nearly stands still while a glide ends, so a short line is still the line looked at
    const r=await F(p).evaluate(()=>{const s=document.getElementById('zoom').getBoundingClientRect(),st=pbScr.state();
     // a lit key counts as on the screen when all of its width and at least 55% of its height are (a close view leaves the tops of the keys out); a badge or an example must be whole
     const inS=e=>{const r=e.getBoundingClientRect();if(!r.width)return false;const whole=r.left>=s.left-2&&r.right<=s.right+2&&r.top>=s.top-2&&r.bottom<=s.bottom+2;if(whole)return true;if(!/mkkey|mkblk|mknt/.test(e.className))return false;const iy=Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top);return r.left>=s.left-2&&r.right<=s.right+2&&iy>=0.55*r.height};
     const cover=e=>{const r=e.getBoundingClientRect();const ix=Math.min(r.right,s.right)-Math.max(r.left,s.left),iy=Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top);return ix>0.5*s.width&&iy>0.25*s.height};
     const pg=[...document.querySelectorAll('#ov2 .mkkey,#ov2 .mkblk,#ov2 .mknote')],pop=[...document.querySelectorAll('.mkpop .mkkey,.mkpop .mkblk,.mkpop .mknote')],im=document.querySelector('#lens .popl img');
     
     const bd=[...document.querySelectorAll('.mkbadge')].filter(e=>getComputedStyle(e).display!=='none');
     return {key:st.key,cam:st.cam&&st.cam.map(v=>+v.toFixed(3)),pg:pg.length,pgIn:pg.filter(inS).length,pop:pop.length,popIn:pop.filter(inS).length,popImg:im?cover(im):null,wait:!!document.querySelector('#lens .popl.wait'),badge:bd.map(e=>e.textContent.trim()).join(','),bdOut:bd.filter(e=>!inS(e)).length,name:pbScr.name(),subH:document.getElementById('sub').offsetHeight}});
    subH.add(r.subH);frameH.add(await p.evaluate(()=>document.getElementById('rl').offsetHeight));
    if(await F(p).evaluate(()=>[...document.querySelectorAll('#veil .vl')].some(e=>e.getClientRects().length>0))){bad++;rows.push(L.i+1+':'+L.j+' a "later" cover lies over the picture  <-- BAD');}
    const lensOk=!L.lens||(r.key==='lens'&&r.popImg===true&&!r.wait&&(r.pop===r.popIn||r.popIn>0&&!!(PC[L.i+':'+L.j]))&&(!r.bdOut||!!PC[L.i+':'+L.j]));const figOk=L.lens||(/^f\d/.test(r.key)&&(hand[L.i+':'+L.j]?(r.pg===0||r.pgIn>=Math.min(3,r.pg))&&(!r.bdOut||typeof hand[L.i+':'+L.j][0][1]==='string'):(r.pg===r.pgIn&&!r.bdOut)));   // a camera set by hand may leave some of many lit keys outside, never all of them
    if(!(lensOk&&figOk))bad++;
    if(tag==='m')rows.push(`${L.i+1}:${L.j} ${t.toFixed(1)}s ${L.who.padEnd(5)} ${r.key}${r.cam&&!L.lens?' x'+r.cam[0]+'+'+r.cam[2]:''} lit ${L.lens?r.popIn+'/'+r.pop+' on the example':r.pgIn+'/'+r.pg}${r.badge?' ['+r.badge+']':''}${lensOk&&figOk?'':'  <-- BAD'} | ${L.tx}`);
   }}
  ok(`${tag}: every line shows its picture with the lit keys inside the screen`,bad===0,bad);ok(`${tag}: caption box and player keep one height`,subH.size===1&&frameH.size===1,[[...subH],[...frameH]]);
  if(tag==='m')console.log(rows.join('\n'));
  // 3. end -> drill -> result
  await F(p).evaluate(()=>{audio.playbackRate=1;const n=CH[ci].clips.length-1;chain=true;play(n);audio.playbackRate=1;});await p.waitForTimeout(500);await F(p).evaluate(()=>{audio.currentTime=audio.duration-0.6});await p.waitForTimeout(7500);
  const dr=()=>p.frames().find(f=>/drills\.html/.test(f.url()));
  const kind=await dr().evaluate(()=>{const c=[...document.querySelectorAll('.pb-main .card')].find(c=>/Question\s*\d+/.test(c.textContent));return c?(c.querySelector('button.choice-btn')?'choice':'tap')+' | '+c.innerText.replace(/\n+/g,' | ').slice(0,90):'no card'});
  let done=0;
  for(let q=0;q<10;q++){const good=q<GOOD;
   const did=await dr().evaluate((good)=>{const card=[...document.querySelectorAll('.pb-main .card')].find(c=>/Question\s*\d+/.test(c.textContent));if(!card)return 'nocard';const L='CDEFGAB';
    const cb=[...card.querySelectorAll('button.choice-btn')];
    // "treble or bass?": the clef is a letter of the music font in the picture
    if(cb.length===2&&cb.every(x=>/clef/i.test(x.textContent))){const g=[...card.querySelectorAll('svg text')].map(t=>t.textContent).join('');const bass=g.indexOf('\u{1D122}')>=0,treble=g.indexOf('\u{1D11E}')>=0;if(bass===treble)return 'noclef:'+JSON.stringify(g);const want=(bass===good)?/bass/i:/treble/i;cb.find(x=>want.test(x.textContent)).click();return 'choice';}
    // "name this note": the note's place between the staff's five lines, and the clef (a letter of the music font)
    if(cb.length===7&&/Name this note/i.test(card.innerText)){const sv=card.querySelector('svg'),ly=[...sv.querySelectorAll('line')].filter(l=>Math.abs(l.getBBox().height)<0.6&&l.getBBox().width>100).map(l=>+l.getAttribute('y1')).sort((a,b)=>a-b),el=[...sv.querySelectorAll('ellipse')][0],bass=/\u{1D122}/u.test(sv.textContent);
     if(ly.length!==5||!el)return 'nostaff:'+ly.length;const cy=el.getAttribute('cy')?+el.getAttribute('cy'):0,m=el.getCTM(),sm=sv.querySelector('line').getCTM(),y=(cy*m.d+el.getAttribute('cx')*m.b+m.f-sm.f)/sm.d;const st=Math.round((ly[4]-y)/((ly[4]-ly[0])/8)),want=L[(((bass?4:2)+st)%7+7)%7],i=L.indexOf(want);
     cb.find(x=>x.textContent.trim()===(good?want:L[(i+3)%7])).click();return 'choice';}
    const keys=[...card.querySelector('svg').querySelectorAll('rect')].filter(r=>+r.getAttribute('height')>100);
    if(cb.length){const i=keys.findIndex(r=>r.getAttribute('stroke')==='#e4572e');const want=good?L[i%7]:L[(i+3)%7];cb.find(x=>x.textContent.trim()===want).click();return 'choice';}
    // "tap this exact note": the note's step number (data-d, C0 = 0) on a keyboard of 21 white keys from C3
    const nd=card.querySelector('svg ellipse[data-d]');if(nd&&/exact note/i.test(card.innerText)){const wk=[...card.querySelectorAll('svg g[data-key] rect')].filter(r=>+r.getAttribute('height')>100);const i=+nd.getAttribute('data-d')-21,k=wk[good?i:(i+2)%wk.length];if(!k)return 'nokey:'+i+' of '+wk.length;const r=k.getBoundingClientRect();return {x:r.left+r.width/2,y:r.bottom-8};}
    const m=card.innerText.match(/\n\s*([A-G])\s*(\n|$)/);if(!m)return 'noletter:'+card.innerText.slice(0,60);const idx=L.indexOf(m[1]);const k=keys[good?idx:(idx+3)%7];const r=k.getBoundingClientRect();
    return {x:r.left+r.width/2,y:r.bottom-12};},good);
   if(did&&did.x!==undefined){const fr=await p.evaluate(()=>{const r=document.getElementById('dr').getBoundingClientRect();return [r.left,r.top]});await p.evaluate(y=>{const r=document.getElementById('dr').getBoundingClientRect();if(r.top+y>innerHeight-40||r.top+y<60)scrollBy(0,r.top+y-innerHeight/2)},did.y);const fr2=await p.evaluate(()=>{const r=document.getElementById('dr').getBoundingClientRect();return [r.left,r.top]});await p.mouse.click(fr2[0]+did.x,fr2[1]+did.y);}
   else if(typeof did==='string'&&did!=='choice'){console.log('drill:',did);break;}
   await p.waitForTimeout(450);
   await dr().evaluate(()=>{const b=[...document.querySelectorAll('.pb-main .card button')].filter(x=>x.offsetParent&&/next|finish|see/i.test(x.textContent));if(b[0])b[0].click()});await p.waitForTimeout(550);done++;}
  await p.waitForTimeout(1500);
  const res=await p.evaluate(()=>{const r=document.getElementById('drres'),t=document.getElementById('dr').contentDocument.querySelector('.pb-main .card').innerText.replace(/\n+/g,' | ');return {card:t.slice(0,60),hidden:r.hidden,text:r.innerText.replace(/\n+/g,' | '),small:[...r.querySelectorAll('a,button')].map(e=>{const b=e.getBoundingClientRect();return [Math.round(b.width),Math.round(b.height)]}).filter(x=>x[1]<44),docW:document.documentElement.scrollWidth}});
  const m=res.card.match(/Finished\s*\|?\s*(\d+)/);const sc=m?+m[1]:-1;
  ok(`${tag}: drill (${kind.split(' | ')[0]}) finished ${sc}/10, result on the page`,sc===GOOD&&!res.hidden&&(GOOD>=8?/Next:/.test(res.text):/Get 8/.test(res.text))&&!res.small.length&&res.docW<=w,res);
  if(tag==='m'){console.log('drill:',kind);await p.locator('#drres').scrollIntoViewIfNeeded();await p.evaluate(()=>scrollBy(0,120));await p.waitForTimeout(400);await p.screenshot({path:`shots/${NAME}-result.png`});}
  ok(`${tag}: no errors`,p._errs.length===0,p._errs.slice(0,2));
  await ctx.close();}
 console.log(out.join('\n'));await b.close();
})().catch(e=>{console.log(out.join('\n'));console.error('FAIL',e.message.slice(0,400));process.exit(1)});
