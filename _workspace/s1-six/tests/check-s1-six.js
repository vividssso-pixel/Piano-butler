// learn/s1-six-preview.html, the new order (Director's note 15 Dec 23:16).
// node check-s1-six.js  (serves ../site on 8766; React for drills.html from local npm)
const {chromium,devices}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const ROOT=process.argv[2]||path.join(__dirname,'../site');const NM=process.argv[3]||path.join(__dirname,'../node_modules');
const types={'.html':'text/html; charset=utf-8','.js':'text/javascript','.webp':'image/webp','.woff2':'font/woff2','.json':'application/json'};
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0].split('#')[0]);const f=path.join(ROOT,u);
 fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});r.end(b)})}).listen(8766);
(async()=>{const b=await chromium.launch();let bad=0;const ok=(c,m)=>{console.log((c?'OK ':'FAIL ')+m);if(!c)bad++};
for(const [name,opt] of [['390',{viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}],['1280',{viewport:{width:1280,height:900},deviceScaleFactor:2}]]){
 const ctx=await b.newContext(opt);
 await ctx.route(/cdnjs\.cloudflare\.com.*react-dom/,r=>r.fulfill({path:NM+'/react-dom/umd/react-dom.production.min.js',contentType:'text/javascript'}));
 await ctx.route(/cdnjs\.cloudflare\.com.*\/react\.production/,r=>r.fulfill({path:NM+'/react/umd/react.production.min.js',contentType:'text/javascript'}));
 await ctx.route(/googletagmanager|fonts\.googleapis|fonts\.gstatic/,r=>r.fulfill({body:'',contentType:'text/css'}));
 const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.addInitScript(()=>{window._ev=[];});
 await p.goto('http://localhost:8766/learn/s1-six-preview.html',{waitUntil:'load'});
 await p.evaluate(()=>{window.gtag=function(){if(arguments[0]==='event')window._ev.push([arguments[1],arguments[2]]);};});
 await p.waitForTimeout(1500);
 const w=opt.viewport.width;
 const sw=await p.evaluate(()=>document.documentElement.scrollWidth);ok(sw<=w,`${name} no sideways scroll ${sw}`);
 const secs=await p.evaluate(()=>[...document.querySelectorAll('main > section')].map(s=>s.id).join(','));ok(secs==='pic,idea,first,listen,drill,close',`${name} sections ${secs}`);
 const labs=await p.evaluate(()=>[...document.querySelectorAll('.lab h2')].map(h=>h.textContent).join(' | '));console.log(name,'labels:',labs);
 const firstImg=await p.evaluate(()=>{const i=document.querySelector('#pic img');return i.complete&&i.naturalWidth>0?i.getAttribute('src'):'none'});ok(/S-major/.test(firstImg),`${name} picture first ${firstImg}`);
 const pre=await p.evaluate(()=>[...document.querySelectorAll('.pre li')].map(l=>l.querySelector('b').textContent+'>'+l.querySelector('a').getAttribute('href')).join(', '));ok(/Octave>p2.*Semitone>p7.*Tone>p7.*Sharp>p8.*Key signature>s3/.test(pre),`${name} prereqs ${pre}`);
 const boxes=await p.evaluate(()=>{const out=new Set();document.querySelectorAll('main *').forEach(e=>{const c=getComputedStyle(e);if(e.offsetParent===null&&e.tagName!=='DETAILS')return;const bw=['Top','Right','Bottom','Left'].filter(s=>parseFloat(c['border'+s+'Width'])>0&&c['border'+s+'Style']!=='none');if(bw.length===4||(bw.length===1&&bw[0]==='Left'))out.add((e.className||e.tagName)+':'+bw.join(''))});return [...out]});
 console.log(name,'boxes:',boxes.join(' | '));ok(boxes.every(x=>/^(nb|cb dlg):/.test(x)),`${name} only two box styles`);
 ok(await p.evaluate(()=>!document.getElementById('hk').open),`${name} hook answer closed at load`);
 await p.screenshot({path:`${__dirname}/s1-six-${name}-top.png`});
 // the drill: scroll to it, answer ten questions
 await p.locator('#drill').scrollIntoViewIfNeeded();await p.waitForTimeout(500);
 const fr=p.frameLocator('#dr');let got=false;
 for(let t=0;t<40&&!got;t++){await p.waitForTimeout(500);got=await p.evaluate(()=>{try{return /Question\s*1\s*\//.test(document.getElementById('dr').contentDocument.body.textContent)}catch(e){return false}});}
 ok(got,`${name} drill shows Question 1 inside the page`);
 const fh=await p.evaluate(()=>document.getElementById('dr').getBoundingClientRect().height);console.log(name,'drill frame height',fh);
 await p.screenshot({path:`${__dirname}/s1-six-${name}-drill.png`,fullPage:false});
 const frame=p.frame({url:/drills\.html/});
 let played=0;
 for(let q=0;q<60;q++){
  const txt=await frame.evaluate(()=>document.body.innerText);if(/Finished/.test(txt))break;
  // the keys of the scale are the ones not hatched; tap them from the red one, left to right
  const ids=await frame.evaluate(()=>{const card=[...document.querySelectorAll('.pb-main .card')].find(c=>/Question\s*\d+\s*\//.test(c.textContent));if(!card)return [];
    return [...card.querySelectorAll('g[data-ssc]')].map(g=>{const r=g.querySelector('rect');return {id:g.dataset.ssc,cx:+r.getAttribute('x')+(+r.getAttribute('width'))/2,f:r.getAttribute('fill')||''}}).filter(k=>!/tkOff/.test(k.f)).sort((a,b)=>a.cx-b.cx).map(k=>k.id)});
  if(!ids.length){const nb=await frame.$('xpath=//button[normalize-space()="Next" or starts-with(normalize-space(),"Next") or starts-with(normalize-space(),"Continue") or starts-with(normalize-space(),"See")]');if(nb){opt.hasTouch?await nb.tap():await nb.click();}await p.waitForTimeout(500);continue}
  const qn=(txt.match(/Question\s*(\d+)/)||[])[1];
  for(const id of ids){const g=await frame.$(`.pb-main .card g[data-ssc="${id}"]`);if(!g)break;if(opt.hasTouch)await g.tap();else await g.click();await p.waitForTimeout(120);}
  played++;await p.waitForTimeout(900);
  const nb=await frame.$('xpath=//button[starts-with(normalize-space(),"Next") or starts-with(normalize-space(),"Continue") or starts-with(normalize-space(),"See")]');if(nb){opt.hasTouch?await nb.tap():await nb.click();await p.waitForTimeout(500);}
  const qn2=((await frame.evaluate(()=>document.body.innerText)).match(/Question\s*(\d+)/)||[])[1];
  if(q===0)await p.screenshot({path:`${__dirname}/s1-six-${name}-drill-q1.png`});
 }
 console.log(name,'questions played',played);
 await p.waitForTimeout(1500);
 const res=await p.evaluate(()=>{const r=document.getElementById('drres');return r.hidden?'hidden':r.textContent});ok(/Your score: \d+ \/ 10/.test(res),`${name} result on the page: ${res}`);
 await p.locator('#drres').scrollIntoViewIfNeeded().catch(()=>{});await p.waitForTimeout(300);
 await p.screenshot({path:`${__dirname}/s1-six-${name}-result.png`});
 await p.click('#hk summary');const as=await p.$$('.ans summary');for(const a of as)await a.click();await p.waitForTimeout(300);
 ok(/left it until/.test(await p.evaluate(()=>document.getElementById('hk').textContent))&&await p.evaluate(()=>document.getElementById('hk').open),`${name} hook answer opens (Chopin)`);
 const ev=await p.evaluate(()=>window._ev.map(e=>e[0]+(e[1].held?'+h':'')+(e[1].page==='s1-six'?'+p':'')+(e[1].score!=null?'='+e[1].score:'')));console.log(name,'events',ev.join(','));
 ok(ev.some(e=>/^drill_done\+h\+p=\d+/.test(e))&&ev.some(e=>/^gtk_open\+h\+p/.test(e))&&ev.filter(e=>/^check_reveal\+h\+p/.test(e)).length===3,`${name} events held + page`);
 await p.screenshot({path:`${__dirname}/s1-six-${name}-full.png`,fullPage:true});
 const sw2=await p.evaluate(()=>document.documentElement.scrollWidth);ok(sw2<=w,`${name} no sideways scroll after opening ${sw2}`);
 ok(errs.length===0,`${name} no page errors ${errs.slice(0,3)}`);
 await ctx.close();
}
await b.close();srv.close();console.log(bad?'FAILS '+bad:'ALL OK');})();
