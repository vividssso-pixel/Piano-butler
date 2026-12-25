// the fresh reviewer's points (23 Dec), each as a check
const {open,chromium}=require('/home/claude/la/rig.js');
const out=[];const ok=(n,c,x)=>{out.push((c?'OK  ':'BAD ')+n+(x!==undefined?'  '+JSON.stringify(x):''))};
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const F=p=>p.frames().find(f=>/index-preview/.test(f.url()));
 { // reserved height = final height; the still is under the screen while it loads
  for(const [w,h] of [[320,568],[360,740],[390,844],[768,1024],[1280,800],[844,390]]){
   const [ctx,p]=await open(b,'about:blank',w,h,{mobile:w<800&&w!==768,dpr:1,wait:50});
   let hold=true;await ctx.route('**/index-preview.html*',async r=>{while(hold)await new Promise(z=>setTimeout(z,50));r.fallback()});
   p.goto('http://pb.test/learn/p1-player-preview.html').catch(()=>{});await p.waitForTimeout(1500);
   const pre=await p.evaluate(()=>{const f=document.getElementById('rl'),ph=document.querySelector('.scrbox .ph img').getBoundingClientRect();return {h:f.offsetHeight,wait:document.documentElement.classList.contains('scr-wait'),ph:[Math.round(ph.left),Math.round(ph.top+scrollY),Math.round(ph.width),Math.round(ph.height)],phLoaded:document.querySelector('.scrbox .ph img').naturalWidth>0}});
   hold=false;await p.waitForTimeout(3500);
   const post=await p.evaluate(()=>{const f=document.getElementById('rl'),r=f.getBoundingClientRect(),im=[...f.contentWindow.document.querySelectorAll('.scf')].find(e=>e.style.display==='block').getBoundingClientRect(),g=f.contentWindow.document.getElementById('scrgo').getBoundingClientRect();return {h:f.offsetHeight,fig:[Math.round(im.left+r.left),Math.round(im.top+r.top+scrollY),Math.round(im.width),Math.round(im.height)],goBottom:Math.round(g.bottom+r.top),docW:document.documentElement.scrollWidth}});
   const d=k=>Math.abs(pre.ph[k]-post.fig[k]);
   ok(`${w}x${h} reserved height = final`,Math.abs(pre.h-post.h)<=2,[pre.h,post.h]);ok(`${w}x${h} still sits where the picture comes`,pre.wait&&pre.phLoaded&&d(0)<=2&&d(1)<=2&&d(2)<=3,[pre.ph,post.fig]);
   ok(`${w}x${h} big Play on the first screen, no sideways scroll`,post.goBottom<=h&&post.docW<=w,[post.goBottom,post.docW]);await ctx.close();}
 }
 const [ctx,p]=await open(b,'learn/p1-player-preview.html',390,844,{mobile:true,dpr:2,wait:3500});
 const fl=p.frameLocator('#rl');
 // 1 arrows never change the chapter
 await fl.locator('#sbParts').focus();await p.keyboard.press('ArrowLeft');await p.keyboard.press('ArrowRight');await p.keyboard.press('ArrowRight');await p.waitForTimeout(300);
 ok('1 arrows, idle: still chapter 1',await F(p).evaluate(()=>CH[ci].k==='P1'&&location.hash==='#P1'));
 // 2 Space presses the focused button
 await fl.locator('#sbRate').focus();await p.keyboard.press('Space');await p.waitForTimeout(200);
 ok('2 Space on Speed changes the speed, does not play',await F(p).evaluate(()=>rate===1.2&&playing<0));
 await fl.locator('#sbParts').focus();await p.keyboard.press('Space');await p.waitForTimeout(200);
 ok('2 Space on the parts button opens the list',await F(p).evaluate(()=>document.documentElement.classList.contains('scr-parts')&&playing<0));
 // 4 a part from the list: list shut, screen in view
 await p.evaluate(()=>scrollTo(0,500));await fl.locator('.clip').nth(4).click();await p.waitForTimeout(1500);
 const g4=await p.evaluate(()=>{const f=document.getElementById('rl'),r=f.getBoundingClientRect();return {top:Math.round(r.top),shut:!f.contentWindow.document.documentElement.classList.contains('scr-parts'),st:f.contentWindow.pbScr.state()}});
 ok('4 the last part from the list: list shut, screen at the top, playing',g4.shut&&g4.top>=0&&g4.top<140&&g4.st.playing===4,g4);
 // 16 the last part has begun: the drill is being fetched
 ok('16 the drill is fetched when the last part begins',await p.evaluate(()=>!!document.getElementById('dr').getAttribute('src')));
 // 18 next on a part's last line goes on; back at a first line goes back; next greyed at the very end
 await F(p).evaluate(()=>{chain=true;play(1);});await p.waitForTimeout(400);await F(p).evaluate(()=>{audio.currentTime=22.0});await p.waitForTimeout(300);await fl.locator('#sbNext').click();await p.waitForTimeout(600);
 ok('18 next on the last line of part 2 starts part 3',await F(p).evaluate(()=>playing===2));
 await F(p).evaluate(()=>{audio.currentTime=0.1});await p.waitForTimeout(200);await fl.locator('#sbPrev').click();await p.waitForTimeout(600);
 ok('18 back on the first line of part 3 goes to part 2',await F(p).evaluate(()=>playing===1));
 await F(p).evaluate(()=>{play(4);});await p.waitForTimeout(400);await F(p).evaluate(()=>{audio.currentTime=31.5});await p.waitForTimeout(500);
 ok('18 next is greyed on the very last line',await F(p).evaluate(()=>document.getElementById('sbNext').disabled));
 // 1 arrows while playing step by line, same chapter
 await F(p).evaluate(()=>{play(2);});await p.waitForTimeout(400);await F(p).evaluate(()=>{audio.currentTime=1.0});await fl.locator('#sbPlay').focus();await p.keyboard.press('ArrowRight');await p.waitForTimeout(400);
 ok('1 arrow right while playing: next line, same chapter',await F(p).evaluate(()=>CH[ci].k==='P1'&&playing===2&&audio.currentTime>=4.2&&audio.currentTime<7),await F(p).evaluate(()=>audio.currentTime));
 // 7 the pictures of part 3
 const at=async t=>{await F(p).evaluate(t=>{audio.currentTime=t},t);await p.waitForTimeout(500);return F(p).evaluate(()=>pbScr.state().key)};
 const k7=[await at(21.0),await at(26.0),await at(33.0),await at(38.0)];ok('7 part 3: letters, walk left, the pattern, walk left',k7.join()==='f2,f3,f1,f3',k7);
 // 13 question to answer: the same picture element
 await F(p).evaluate(()=>{play(3);});await p.waitForTimeout(500);await F(p).evaluate(()=>{audio.currentTime=3});await p.waitForTimeout(500);await F(p).evaluate(()=>{document.querySelector('#lens .popl').__same=1});await F(p).evaluate(()=>{audio.currentTime=14});await p.waitForTimeout(600);
 ok('13 the answer takes the question\'s place in the same element',await F(p).evaluate(()=>{const x=document.querySelector('#lens .popl');return x.__same===1&&/P1-3\.webp/.test(x.querySelector('img').src)&&!x.classList.contains('wait')&&!x.title}));
 ok('8 every example fetched after the first Play',p._req.filter(x=>/pops\/P1-/.test(x[0])).length>=3,p._req.filter(x=>/pops\/P1-/.test(x[0])).length);
 // 20 the book page pauses the talk, keeps Tab, gives focus back
 await fl.locator('#sbPage').click();await p.waitForTimeout(500);await p.keyboard.press('Tab');await p.keyboard.press('Tab');
 const g20=await p.evaluate(()=>({on:document.getElementById('pgov').classList.contains('on'),paused:document.getElementById('rl').contentWindow.pbScr.state().paused,focus:document.activeElement.className}));
 await p.keyboard.press('Escape');await p.waitForTimeout(300);
 const g20b=await p.evaluate(()=>({on:document.getElementById('pgov').classList.contains('on'),act:document.activeElement.id,inner:document.getElementById('rl').contentWindow.document.activeElement.id}));
 ok('20 book page: talk paused, Tab stays on Close, Escape closes, focus back on the button',g20.on&&g20.paused&&g20.focus==='x'&&!g20b.on&&g20b.act==='rl'&&g20b.inner==='sbPage',[g20,g20b]);
 // 19 Space on the page
 await p.evaluate(()=>{document.activeElement.blur();document.getElementById('rl').contentWindow.document.activeElement.blur();window.focus()});await p.locator('h1').click();const y0=await p.evaluate(()=>scrollY);await p.keyboard.press('Space');await p.waitForTimeout(400);
 ok('19 Space on the page plays again, page does not scroll',await p.evaluate(y=>!document.getElementById('rl').contentWindow.pbScr.state().paused&&Math.abs(scrollY-y)<3,y0));
 await F(p).evaluate(()=>audio.pause());
 console.log(out.join('\n'));out.length=0;
 // 12 lead-in keeps the opening line
 const [c2,q]=await open(b,'learn/p1-player-preview.html',390,844,{mobile:true,dpr:2,wait:3500});
 await q.frameLocator('#rl').locator('#scrgo').click();await q.waitForTimeout(1200);
 ok('12 lead-in: the opening line stays until the first line',await F(q).evaluate(()=>/^Butler.*twos and threes/.test(document.getElementById('sub').textContent)&&audio.currentTime<3.2&&!audio.paused));
 // drill: fetched, waiting line, heights, result, hear again
 await q.evaluate(()=>document.getElementById('drill').scrollIntoView());await q.waitForTimeout(300);
 const w0=await q.evaluate(()=>({wait:!document.getElementById('drwait').hidden,off:document.getElementById('dr').classList.contains('off')}));
 await q.waitForTimeout(6000);const dr=()=>q.frames().find(f=>/drills\.html/.test(f.url()));
 const hs=[];const hh=()=>q.evaluate(()=>document.getElementById('dr').offsetHeight);
 ok('16 a line while the questions come, then the card',w0.wait&&w0.off&&await q.evaluate(()=>document.getElementById('drwait').hidden&&!document.getElementById('dr').classList.contains('off')),w0);
 let small=null;
 for(let i=0;i<10;i++){hs.push(await hh());const r=await dr().evaluate((good)=>{const card=[...document.querySelectorAll('.pb-main .card')].find(c=>/Question\s*\d+/.test(c.textContent));const rects=[...card.querySelector('svg').querySelectorAll('rect')].filter(r=>+r.getAttribute('height')>100);const i=rects.findIndex(r=>r.getAttribute('stroke')==='#e4572e');const L='CDEFGAB';const want=good?L[i]:L[(i+3)%7];const bs=[...card.querySelectorAll('button.choice-btn')];const sz=bs.map(x=>{const r=x.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height)]});bs.find(x=>x.textContent.trim()===want).click();return sz},i<3);
  if(!small)small=r;await q.waitForTimeout(400);hs.push(await hh());await dr().evaluate(()=>{const b=[...document.querySelectorAll('.pb-main .card button')].filter(x=>x.offsetParent&&/next|finish|see/i.test(x.textContent));if(b[0])b[0].click()});await q.waitForTimeout(600);}
 await q.waitForTimeout(1500);
 ok('9 letter buttons 44 px or more (390)',small.every(s=>s[0]>=44&&s[1]>=44),small[0]);
 const changes=hs.filter((v,i)=>i&&v!==hs[i-1]).length;ok('16 the drill box changes height at most once while the questions run',changes<=1,[...new Set(hs)]);
 const g3=await q.evaluate(()=>{const d=document.getElementById('dr'),r=document.getElementById('drres'),card=d.contentDocument.querySelector('.pb-main .card').getBoundingClientRect(),dt=d.getBoundingClientRect();return {gap:Math.round(r.getBoundingClientRect().top-(dt.top+card.bottom)),h:d.offsetHeight,text:r.innerText.replace(/\n+/g,' | ')}});
 ok('3 no hole between the score and the result',g3.gap<60,g3);
 ok('25 the score is said once',!/\d+ out of/.test(g3.text));
 await q.locator('#drres .rb button').first().click();await q.waitForTimeout(1200);await F(q).evaluate(()=>{audio.currentTime=audio.duration-0.5});await q.waitForTimeout(2500);
 ok('17 after the part: back at the result',await q.evaluate(()=>{const r=document.getElementById('drres').getBoundingClientRect();return r.top>0&&r.bottom<innerHeight+40&&document.getElementById('rl').contentWindow.pbScr.state().playing<0}));
 // 320: letters
 const [c3,s]=await open(b,'learn/p1-player-preview.html',320,568,{mobile:true,dpr:2,wait:3000});await s.evaluate(()=>document.getElementById('drill').scrollIntoView());await s.waitForTimeout(6500);
 const sz=await s.frames().find(f=>/drills\.html/.test(f.url())).evaluate(()=>[...document.querySelectorAll('button.choice-btn')].map(x=>{const r=x.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height)]}));
 ok('9 letter buttons 44 px or more (320)',sz.length===7&&sz.every(x=>x[0]>=44&&x[1]>=44),sz[0]);ok('320: no sideways scroll with the drill',await s.evaluate(()=>document.documentElement.scrollWidth<=320));
 // 8 a slow example: the picture before it stays, no white screen
 const [c4,u]=await open(b,'about:blank',390,844,{mobile:true,dpr:2,wait:50});await c4.route('**/pops/**',async r=>{await new Promise(z=>setTimeout(z,1800));r.fallback()});await u.goto('http://pb.test/learn/p1-player-preview.html');await u.waitForTimeout(3500);
 await F(u).evaluate(()=>{chain=true;play(3);});await u.waitForTimeout(900);
 const g8=await F(u).evaluate(()=>{const x=document.querySelector('#lens .popl');return {wait:x&&x.classList.contains('wait'),op:x&&getComputedStyle(x).opacity,fig:[...document.querySelectorAll('.scf')].some(e=>e.style.display==='block'),lensBg:getComputedStyle(document.getElementById('lens')).backgroundColor}});
 await u.waitForTimeout(2500);const g8b=await F(u).evaluate(()=>{const x=document.querySelector('#lens .popl');return {wait:x.classList.contains('wait'),op:getComputedStyle(x).opacity}});
 ok('8 slow example: the picture before it stays up, then the example fades in',g8.wait&&g8.op==='0'&&g8.fig&&/rgba\(0, 0, 0, 0\)/.test(g8.lensBg)&&!g8b.wait&&g8b.op==='1',[g8,g8b]);
 for(const z of [p,q,s,u])ok('no errors',z._errs.length===0,z._errs.slice(0,2));
 console.log(out.join('\n'));await b.close();
})().catch(e=>{console.log(out.join('\n'));console.error('FAIL',e.message.slice(0,400));process.exit(1)});
