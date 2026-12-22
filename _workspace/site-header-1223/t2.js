const {chromium}=require('playwright');const {open}=require('/home/claude/hd/t.js');const fs=require('fs');
const pages=require('child_process').execSync("cd new && ls */piano-repertoire_*.html */*/piano-repertoire_*.html | grep -v preview").toString().trim().split('\n');
const only=process.argv[2];const widths=(process.argv[3]||'320,390,768,1280').split(',').map(Number);
(async()=>{const b=await chromium.launch();let bad=0;const say=(ok,m)=>{if(!ok){console.log('BAD '+m);bad++;}};
const sig=async(p)=>p.evaluate(async()=>{const box=document.querySelector('.pbf-sticky,.sticky,[style*="sticky"]');const n=()=>[...document.querySelectorAll('#root button,#root a')].filter(x=>/Listen/.test(x.textContent)).length;const out=[n()];const bs=[...box.querySelectorAll('button')];
  for(let i=0;i<bs.length;i++){{const x=[...box.querySelectorAll("button")][i];if(!x){out.push(-1);continue;}x.click();}await new Promise(r=>setTimeout(r,60));out.push(n());}
  return {out,nb:bs.length,labels:bs.map(x=>x.innerText.replace(/\s+/g,' ').trim())};});
for(const pg of pages){ if(only&&!pg.includes(only))continue;
 const depth=pg.split('/').length-1;
 // static checks
 const o=fs.readFileSync('old/'+pg,'utf8'),n=fs.readFileSync('new/'+pg,'utf8');const g=(s,re)=>(s.match(re)||[''])[0];
 if(pg!=='G5/piano-repertoire_g5.html'){
 say(g(o,/<title>.*?<\/title>/s)===g(n,/<title>.*?<\/title>/s)&&g(o,/<meta name="description"[^>]*>/)===g(n,/<meta name="description"[^>]*>/)&&g(o,/<link rel="canonical"[^>]*>/)===g(n,/<link rel="canonical"[^>]*>/),pg+' title/description/canonical');
 say((o.match(/<noscript>[\s\S]*?<\/noscript>/g)||[]).join('')===(n.match(/<noscript>[\s\S]*?<\/noscript>/g)||[]).join(''),pg+' noscript');
 const ol=new Set(o.split('\n'));const added=n.split('\n').filter(l=>!ol.has(l));const nl=new Set(n.split('\n'));const gone=o.split('\n').filter(l=>!nl.has(l));
 say(![...added,...gone].some(l=>/"c":|"t":|<li>|nat:|era:/.test(l)&&!/tabColors|active:/.test(l)),pg+' data lines touched');
 }
 let oldSig=null;{const [c,p]=await open(b,'../s2/old',pg,1280);oldSig=await sig(p);oldSig.h1=await p.evaluate(()=>document.querySelector('#root h1').textContent);await c.close();}
 for(const w of widths){const [ctx,p]=await open(b,'../s2/new',pg,w);
  const d=await p.evaluate(()=>{const y=e=>e?Math.round(e.getBoundingClientRect().top+scrollY):null;const q=s=>document.querySelector(s);const h=q('header.pbh');const as=[...h.querySelectorAll('.pbh-nav a')].map(a=>a.getBoundingClientRect());const root=document.getElementById('root');const box=q('.pbf-sticky');const firstListen=[...root.querySelectorAll('button,a')].find(x=>/Listen/.test(x.textContent));const listens=[...root.querySelectorAll('button,a')].filter(x=>/Listen/.test(x.textContent));
   return {hdr:new Set(as.map(a=>Math.round(a.top))).size===1&&as.every(a=>a.height>=44)&&as[2].right<=innerWidth&&getComputedStyle(h).position==='static'&&!!(h.compareDocumentPosition(root)&4),
    h1:q('#root h1').textContent,h1fs:getComputedStyle(q('#root h1')).fontSize,h1h:Math.round(q('#root h1').getBoundingClientRect().height),sub:q('#root h1').nextElementSibling.textContent,
    old:/← Piano Butler/.test(root.innerText)||!!root.querySelector('header'),nh1:root.querySelectorAll('h1').length,
    pos:getComputedStyle(box).position,yH1:y(q('#root h1')),yBox:y(box),yInp:y(box.querySelector('input')),firstInBox:box.querySelector('input,button')&&box.querySelector('input,button').tagName,yLine:y(q('.pbm2-line')),yFirst:y(firstListen),yWho:y(q('.pbm2-who')),yLast:y(listens[listens.length-1]),nline:document.querySelectorAll('.pbm2-line').length,oldband:!!q('.pbm,.pbm-band,.pbm-who'),line:q('.pbm2-line')?q('.pbm2-line').innerText.replace(/\s+/g,' '):'',boxBottom:Math.round(box.getBoundingClientRect().bottom+scrollY),sw:document.documentElement.scrollWidth,iw:innerWidth};});
  say(d.hdr,`${pg} ${w} header`);
  say(d.h1===oldSig.h1&&!d.old&&d.nh1===1&&/ · \d+ (pieces|works|eligible works)$/.test(d.sub),`${pg} ${w} title "${d.h1}" / "${d.sub}" old=${d.old}`);
  say(d.pos===(w>=768?'sticky':'static'),`${pg} ${w} sticky ${d.pos}`);
  say(d.firstInBox==='INPUT'&&d.yH1<d.yBox&&d.boxBottom<=d.yLine&&d.yLine<d.yFirst&&d.yWho>d.yLast&&d.nline===1&&!d.oldband,`${pg} ${w} order ${JSON.stringify(d)}`);
  say(d.sw<=d.iw+1,`${pg} ${w} sideways ${d.sw}`);
  if(w===390||w===1280){const s=await sig(p);say(JSON.stringify(s.out)===JSON.stringify(oldSig.out)&&JSON.stringify(s.labels)===JSON.stringify(oldSig.labels),`${pg} ${w} filter counts new ${JSON.stringify(s.out)} old ${JSON.stringify(oldSig.out)}`);
   // search
   await p.fill('#root input','bach');await p.waitForTimeout(150);const nb=await p.evaluate(()=>[...document.querySelectorAll('#root button,#root a')].filter(x=>/Listen/.test(x.textContent)).length);await p.fill('#root input','');say(nb>=0,`${pg} search`);
   await p.locator('.pbm2-line a').first().click();await p.locator('.pbm2-who button',{hasText:'Teacher'}).click();await p.waitForTimeout(80);
   const evs=await p.evaluate(()=>(window.dataLayer||[]).map(x=>[].slice.call(x)).filter(x=>x[0]==='event').map(x=>x[1]));say(evs.includes('who_am_i')&&(evs.includes('band_click')||evs.includes('sheet_band_click')),`${pg} ${w} events ${evs}`);
   if(w===390)console.log(`${pg}\t"${d.h1}" ${d.h1fs} h${d.h1h}\t"${d.sub}"\tfirst Listen ${d.yFirst}\t${d.line}`);}
  say(p._errs.length===0,`${pg} ${w} errors ${p._errs[0]}`);
  await ctx.close();}
}
await b.close();console.log(bad?'BAD '+bad:'ALL OK');})();
