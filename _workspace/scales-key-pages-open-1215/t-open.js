// 15 Dec: the 28 OPEN key pages + scales.html. Static server on :8824 at a root holding the open files.
const { chromium } = require('playwright'); const fs=require('fs');
const slugs=fs.readdirSync(process.argv[2]).filter(f=>/^scale-.*-(major|minor)\.html$/.test(f)).map(f=>f.slice(6,-5));
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const bad=[];let n=0;
 const seen=new Set(),links=new Set();
 for(const s of slugs)for(const w of [412,1280]){const p=await b.newPage({viewport:{width:w,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route(/googletagmanager|fonts\.g/,x=>x.abort());
    await p.goto(`http://localhost:8824/printables/scale-${s}.html`);
  const m=await p.evaluate(()=>({robots:document.querySelector('meta[name=robots]').content,canon:document.querySelector('link[rel=canonical]').href,sx:document.documentElement.scrollWidth-innerWidth,
    links:[...document.querySelectorAll('a[href]')].map(a=>a.href)}));
  m.links.forEach(l=>links.add(l));
  // staff on request
  const sb=p.locator('button.stb:visible').first(); let staff='none';
  if(await sb.count()){await sb.click();await p.waitForTimeout(300);staff=await p.evaluate(()=>{const s=document.querySelector('.stfw');if(!s)return 'nowrap';const r=s.getBoundingClientRect();const svg=[...s.querySelectorAll('svg')].find(v=>v.getBoundingClientRect().width>100&&v.getBoundingClientRect().height>40);return r.height>40&&svg?'shown':'h'+Math.round(r.height);});}
  // sound: ▶ Up and down starts, lights keys, event without held
  await p.locator('button.play[data-what=up]:visible').first().click();await p.waitForTimeout(2500);
  const snd=await p.evaluate(()=>({lit:document.querySelectorAll('.on,.lit,[class*="lit"]').length,ev:(window.dataLayer||[]).filter(e=>e&&e[0]==='event').map(e=>[e[1],e[2]&&e[2].held])}));
  const play=snd.ev.find(e=>e[0]==='scale_play');
  const ok=m.robots==='index, follow'&&m.canon===`https://thepianobutler.com/printables/scale-${s}.html`&&m.sx<=0&&!errs.length&&staff==='shown'&&play&&play[1]===undefined&&snd.lit>0;
  if(!ok)bad.push({s,w,...m,links:undefined,staff,snd,errs});n++;await p.close();}
 // scales.html
 for(const w of [320,412,1280]){const p=await b.newPage({viewport:{width:w,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route(/googletagmanager|fonts\.g/,x=>x.abort());await p.goto('http://localhost:8824/printables/scales.html');
  const m=await p.evaluate(()=>({sx:document.documentElement.scrollWidth-innerWidth,n:document.querySelectorAll('.kgrid a').length,
   over:[...document.querySelectorAll('.kgrid li')].filter(li=>li.scrollWidth>li.clientWidth+1).length,links:[...document.querySelectorAll('a[href]')].map(a=>a.href)}));
  m.links.forEach(l=>links.add(l));
  await p.locator('#keys').scrollIntoViewIfNeeded();await p.screenshot({path:`/home/claude/r/shots/scales-${w}.png`,fullPage:true});
  console.log('scales.html',w,'sx',m.sx,'key links',m.n,'cells overflowing',m.over,'errors',errs.length);await p.close();}
 // every same-site link resolves
 const req=await b.newContext();const nb=[];
 for(const l of links){if(!l.startsWith('http://localhost:8824'))continue;const u=l.split('#')[0];if(seen.has(u))continue;seen.add(u);
  const path=new URL(u).pathname;if(/^\/(drills\.html|index\.html|printables\.html)$/.test(path))continue; // not in the test root; exist in the repo
  const r=await req.request.get(u);if(r.status()!==200)nb.push(r.status()+' '+u);}
 console.log('pages checked',n,'problems',bad.length,JSON.stringify(bad).slice(0,1500));console.log('local links',seen.size,'broken',nb);
 await b.close();})();
