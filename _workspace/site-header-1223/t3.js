const {chromium}=require('playwright');const {open}=require('/home/claude/s3/rig.js');const fs=require('fs');
const pages=['index.html','home-preview.html','practise.html','printables.html','diagnose.html','recommend.html','privacy.html','sight-reading.html',...fs.readdirSync('new/printables').filter(f=>f.endsWith('.html')).map(f=>'printables/'+f)].filter(p=>fs.readFileSync('new/'+p,'utf8').includes('class="pbh"'));
const only=process.argv[2];const widths=(process.argv[3]||'320,390,1280').split(',').map(Number);
(async()=>{const b=await chromium.launch();let bad=0,n=0;const say=(ok,m)=>{if(!ok){console.log('BAD '+m);bad++;}};
for(const pg of pages){if(only&&!new RegExp(only).test(pg))continue;n++;
 const o=fs.readFileSync('old/'+pg,'utf8'),nw=fs.readFileSync('new/'+pg,'utf8');const g=(s,re)=>(s.match(re)||[''])[0];
 say(g(o,/<title>.*?<\/title>/s)===g(nw,/<title>.*?<\/title>/s)&&g(o,/<meta name="description"[^>]*>/)===g(nw,/<meta name="description"[^>]*>/)&&g(o,/<link rel="canonical"[^>]*>/)===g(nw,/<link rel="canonical"[^>]*>/)&&g(o,/<meta name="robots"[^>]*>/)===g(nw,/<meta name="robots"[^>]*>/),pg+' head tags');
 let oh=null;{const [c,p]=await open(b,'old',pg,1280);await p.waitForTimeout(300);oh=await p.evaluate(()=>({h1:(document.querySelector('h1')||{}).textContent,errs:0,len:document.body.innerText.length}));oh.errs=p._errs.length;await c.close();}
 for(const w of widths){const [ctx,p]=await open(b,'new',pg,w);await p.waitForTimeout(300);
  const d=await p.evaluate(()=>{const h=document.querySelector('header.pbh');const as=[...h.querySelectorAll('.pbh-nav a')].map(a=>a.getBoundingClientRect());const r=h.getBoundingClientRect();const lg=h.querySelector('.pbh-logo').getBoundingClientRect();const cr=document.querySelector('.crumb');const h1=[...document.querySelectorAll('h1')].find(x=>!x.closest('noscript'));
   return {n:document.querySelectorAll('header.pbh').length,top:Math.round(r.top+scrollY),left:Math.round(r.left),wd:Math.round(r.width),ht:Math.round(r.height),oneLine:new Set(as.map(a=>Math.round(a.top))).size===1,tap:as.every(a=>a.height>=44),inside:as[2].right<=innerWidth+0.5&&as[0].left>=0&&lg.left>=0,pos:getComputedStyle(h).position,disp:getComputedStyle(h).display,crumbBelow:!cr||cr.getBoundingClientRect().top>=r.bottom-1,h1:h1&&h1.textContent,h1Below:!h1||h1.getBoundingClientRect().top>=r.bottom-1,on:(h.querySelector('.pbh-nav a.on')||{}).textContent||'',fs:getComputedStyle(as.length?h.querySelector('.pbh-nav a'):h).fontSize,lfs:getComputedStyle(h.querySelector('.pbh-logo')).fontSize,sw:document.documentElement.scrollWidth,iw:innerWidth,len:document.body.innerText.length,oldBack:/← Piano Butler|Back to search/.test(document.body.innerText.slice(0,400))};});
  say(d.n===1&&d.top===0&&d.left===0&&d.wd>=d.iw-1&&d.oneLine&&d.tap&&d.inside&&d.pos==='static'&&d.disp==='block'&&d.crumbBelow&&d.h1Below&&(w>860?d.ht>=88&&d.ht<=92&&d.fs==='19px'&&d.lfs==='30px':d.ht<=112&&d.lfs==='24px'),`${pg} ${w} header ${JSON.stringify(d)}`);
  say(d.h1===oh.h1,`${pg} ${w} h1 "${d.h1}" was "${oh.h1}"`);
  say(d.sw<=d.iw+1,`${pg} ${w} sideways ${d.sw}`);
  say(p._errs.length<=oh.errs,`${pg} ${w} errors ${p._errs.length} (old ${oh.errs}) ${p._errs[0]||''}`);
  if(w===390&&!/printables\/(scale-|technical)/.test(pg))console.log(`${pg}\ton="${d.on}" h=${d.ht} nav ${d.fs}\th1 "${(d.h1||'').slice(0,40)}"`);
  await ctx.close();}
}
await b.close();console.log(n+' pages; '+(bad?'BAD '+bad:'ALL OK'));})();
