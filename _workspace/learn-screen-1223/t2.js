const {open,chromium}=require('/home/claude/la/rig.js');
const W=+process.argv[2]||390,H=+process.argv[3]||844,TAG=process.argv[4]||'m',GOOD=+process.argv[5]||0;   // GOOD = how many questions to answer right
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const mob=W<700;const [ctx,p]=await open(b,'learn/p1-player-preview.html',W,H,{mobile:mob,dpr:mob?3:1,wait:3500});
 const fr=()=>p.frames().find(f=>/index-preview/.test(f.url()));
 const geo=async()=>p.evaluate(()=>{const f=document.getElementById('rl'),r=f.getBoundingClientRect(),d=f.contentWindow.document;const q=s=>{const e=d.querySelector(s);if(!e)return null;const b=e.getBoundingClientRect();return [Math.round(b.left+r.left),Math.round(b.top+r.top+scrollY),Math.round(b.width),Math.round(b.height)]};
   const small=[...d.querySelectorAll('#scrbar button,#scrgo,.clip')].filter(e=>e.offsetParent).map(e=>{const b=e.getBoundingClientRect();return [e.id||e.className,Math.round(b.width),Math.round(b.height)]}).filter(x=>x[1]<44||x[2]<44);
   return {frame:[Math.round(r.top+scrollY),Math.round(r.height)],go:q('#scrgo'),sheet:q('#zoom'),sub:q('#sub'),play:q('#sbPlay'),small,docW:document.documentElement.scrollWidth,fW:d.documentElement.scrollWidth,fw:f.clientWidth,state:f.contentWindow.pbScr.state()}});
 const g0=await geo(); console.log(TAG,'IDLE',JSON.stringify(g0)); await p.screenshot({path:`shots/${TAG}-idle.png`});
 // long caption (clip 7 line 1, 227 chars): the lit words stay inside the box
 await fr().evaluate(()=>{chain=true;play(6);}); await p.waitForTimeout(700);
 for(const t of [1.0,7.0,12.5]){await fr().evaluate(t=>{audio.currentTime=t},t);await p.waitForTimeout(900);
   const c=await fr().evaluate(()=>{const s=document.getElementById('sub'),m=s.querySelector('mark');const sr=s.getBoundingClientRect(),mr=m&&m.getBoundingClientRect();return {scroll:Math.round(s.scrollTop),h:s.clientHeight,sh:s.scrollHeight,markIn:mr?(mr.top>=sr.top-1&&mr.bottom<=sr.bottom+1):null,mark:m&&m.textContent.slice(0,40)}});console.log(TAG,'caption t='+t,JSON.stringify(c));}
 await p.screenshot({path:`shots/${TAG}-c7.png`});
 const g1=await geo(); console.log(TAG,'PLAYING frame',JSON.stringify(g1.frame),'play',JSON.stringify(g1.play));
 // pop inside the screen, marks on it
 const pop=await fr().evaluate(()=>{const s=document.getElementById('zoom').getBoundingClientRect(),im=document.querySelector('#lens .popl img');if(!im)return null;const r=im.getBoundingClientRect();return {sheet:[Math.round(s.width),Math.round(s.height)],img:[Math.round(r.left-s.left),Math.round(r.top-s.top),Math.round(r.width),Math.round(r.height)],inside:r.left>=s.left-1&&r.right<=s.right+1&&r.top>=s.top-1&&r.bottom<=s.bottom+1}});console.log(TAG,'POP',JSON.stringify(pop));
 await fr().evaluate(()=>{audio.currentTime=16.0}); await p.waitForTimeout(900);
 const mk=await fr().evaluate(()=>{const im=document.querySelector('#lens .popl img').getBoundingClientRect();return [...document.querySelectorAll('.mkpop .mkblk,.mkpop .mkkey')].map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.left-im.left),Math.round(r.top-im.top),Math.round(r.width),Math.round(r.height)]})});console.log(TAG,'POP MARKS',JSON.stringify(mk));
 await p.screenshot({path:`shots/${TAG}-c7-mark.png`});
 // pause: the picture stays, no overlay
 await p.frameLocator('#rl').locator('#sbPlay').click(); await p.waitForTimeout(400);
 console.log(TAG,'PAUSED',JSON.stringify(await fr().evaluate(()=>({paused:audio.paused,go:getComputedStyle(document.getElementById('scrgo')).display,lab:document.getElementById('sbPlay').getAttribute('aria-label')}))));
 // speed, prev / next line
 await p.frameLocator('#rl').locator('#sbRate').click(); await p.frameLocator('#rl').locator('#sbPrev').click(); await p.waitForTimeout(500);
 console.log(TAG,'RATE+PREV',JSON.stringify(await fr().evaluate(()=>({rate:audio.playbackRate,txt:document.getElementById('sbRate').textContent,t:audio.currentTime,paused:audio.paused}))));
 await p.frameLocator('#rl').locator('#sbRate').click();await p.frameLocator('#rl').locator('#sbRate').click();await p.frameLocator('#rl').locator('#sbRate').click();
 // parts list
 await p.frameLocator('#rl').locator('#sbParts').click(); await p.waitForTimeout(600); const g2=await geo(); console.log(TAG,'PARTS OPEN frame',JSON.stringify(g2.frame),'small',JSON.stringify(g2.small)); await p.screenshot({path:`shots/${TAG}-parts.png`});
 await p.frameLocator('#rl').locator('#sbParts').click(); await p.waitForTimeout(600); console.log(TAG,'PARTS SHUT frame',JSON.stringify((await geo()).frame));
 // book page
 await p.frameLocator('#rl').locator('#sbPage').click(); await p.waitForTimeout(900);
 console.log(TAG,'PAGE',JSON.stringify(await p.evaluate(()=>{const o=document.getElementById('pgov');return {on:o&&o.classList.contains('on'),imgs:[...o.querySelectorAll('img')].map(i=>[i.getAttribute('data-n'),i.naturalWidth,Math.round(i.getBoundingClientRect().width)])}}))); await p.screenshot({path:`shots/${TAG}-page.png`});
 await p.locator('#pgov .x').click();
 // end of the chapter: the page goes to the drill, the drill loads
 await fr().evaluate(()=>{audio.pause();chain=true;play(6);}); await p.waitForTimeout(500); await fr().evaluate(()=>{audio.currentTime=audio.duration-0.8}); await p.waitForTimeout(7000);
 console.log(TAG,'END',JSON.stringify(await p.evaluate(()=>({scrollY:Math.round(scrollY),drillTop:Math.round(document.getElementById('drill').getBoundingClientRect().top),loaded:!document.getElementById('dr').hidden,done:localStorage.getItem('pb_learn_done_v1'),state:document.getElementById('rl').contentWindow.pbScr.state()}))));
 // the drill
 const dr=()=>p.frames().find(f=>/drills\.html/.test(f.url()));
 for(let q=0;q<10;q++){const r=await dr().evaluate((good)=>{const card=[...document.querySelectorAll('.pb-main .card')].find(c=>/Question\s*\d+/.test(c.textContent));if(!card)return 'nocard';const rects=[...card.querySelector('svg').querySelectorAll('rect')].filter(r=>+r.getAttribute('height')>100);const i=rects.findIndex(r=>r.getAttribute('stroke')==='#e4572e');const L='CDEFGAB';const want=good?L[i]:L[(i+3)%7];const bt=[...card.querySelectorAll('button.choice-btn')].find(x=>x.textContent.trim()===want);const r=bt.getBoundingClientRect();bt.click();return [want,Math.round(r.width),Math.round(r.height)]},q<GOOD);
   if(q===0)console.log(TAG,'choice',JSON.stringify(r));
   await p.waitForTimeout(450);
   const nx=await dr().evaluate(()=>{const b=[...document.querySelectorAll('.pb-main .card button')].filter(x=>x.offsetParent&&/next|continue|finish|see/i.test(x.textContent));if(b[0]){b[0].click();return b[0].textContent.trim()}return null});
   if(q===0)console.log(TAG,'after answer',JSON.stringify(nx));
   await p.waitForTimeout(700);}
 await p.waitForTimeout(1800);
 const res=await p.evaluate(()=>{const r=document.getElementById('drres');return {hidden:r.hidden,cls:r.className,text:r.innerText.replace(/\n+/g,' | '),btn:[...r.querySelectorAll('a,button')].map(e=>{const b=e.getBoundingClientRect();return [e.textContent.trim().slice(0,24),Math.round(b.width),Math.round(b.height)]}),docW:document.documentElement.scrollWidth}});
 console.log(TAG,'RESULT',JSON.stringify(res));
 await p.locator('#drres').scrollIntoViewIfNeeded(); await p.evaluate(()=>scrollBy(0,140)); await p.waitForTimeout(500); await p.screenshot({path:`shots/${TAG}-result-${GOOD}.png`});
 if(GOOD<8){ // hear part 2 again, then go again
   await p.locator('#drres .rb button').first().click(); await p.waitForTimeout(1500);
   console.log(TAG,'HEAR AGAIN',JSON.stringify(await p.evaluate(()=>({state:document.getElementById('rl').contentWindow.pbScr.state(),frameTop:Math.round(document.getElementById('rl').getBoundingClientRect().top)}))));
   await fr().evaluate(()=>audio.pause());
   await p.locator('#drres [data-a=again]').click(); await p.waitForTimeout(1500);
   console.log(TAG,'GO AGAIN',JSON.stringify(await p.evaluate(()=>({resHidden:document.getElementById('drres').hidden,card:(document.getElementById('dr').contentDocument.querySelector('.pb-main .card')||{}).textContent.slice(0,40)}))));
 }
 console.log(TAG,'errs',JSON.stringify(p._errs),'events',JSON.stringify(await p.evaluate(()=>(window.dataLayer||[]).filter(a=>a[0]==='event').map(a=>a[1]+(a[2]&&a[2].score!=null?':'+a[2].score:'')))));
 await b.close();
})().catch(e=>{console.error('FAIL',e.message);process.exit(1)});
