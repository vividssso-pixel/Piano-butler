// Private piece pages in a browser (1 Jan 2027). Build a site first, e.g. PB_PAGE_SECRET=<64 hex> python3 .github/build-site.py _site,
// then: SITE=_site SECRET=<the same> node t-private.js analysis/<page>.html ...  (the .full.html beside each page, for the piece count: copy the original there)
// Checks at 390 and 1280: visitor shell (piece 1, price), student link -> key -> full page, again from the kept key, revoked, a wrong key (no loop).
// private piece pages: visitor shell, student link -> key -> full page, cache, revoke, tampered key
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs'); const crypto=require('crypto');
const ROOT=process.env.SITE||'_site', SECRET=process.env.SECRET||'test-secret-not-real', STU='k'.repeat(40);
const pages=process.argv.slice(2);
let allow=true; const calls=[];
const fails=[]; const ok=(c,m)=>{ if(!c) fails.push(m); console.log((c?'OK   ':'FAIL ')+m); };
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
async function ctxNew(w){const ctx=await b.newContext({viewport:{width:w,height:900},ignoreHTTPSErrors:true});
 await ctx.route('**/*',async r=>{const u=r.request().url();
  if(u.includes('supabase.co/rest/v1/rpc/')){const fn=u.split('/rpc/')[1];let a={};try{a=JSON.parse(r.request().postData()||'{}')}catch(e){} calls.push(fn);
   let out=null;
   if(fn==='pb_can_open') out=allow && a.p_token===STU;
   else if(fn==='pb_page_key') out=(allow&&a.p_token===STU)?crypto.createHmac('sha256',SECRET).update(a.p_id+'|'+a.p_v).digest('hex'):null;
   else if(fn==='pb_my_access') out={who:'student'}; else if(fn==='pb_student_info') out={name:'Mia'};
   else if(fn==='pb_products_public') out=[]; else if(fn==='pb_shop_test') out=true;
   return r.fulfill({contentType:'application/json',body:JSON.stringify(out)});}
  if(u.startsWith('https://t.test/')){const f=path.join(ROOT,decodeURIComponent(new URL(u).pathname));return fs.existsSync(f)?r.fulfill({path:f}):r.fulfill({status:404,body:''});}
  return r.fulfill({status:204,body:''});});
 return ctx;}
async function state(p){return p.evaluate(()=>({pieces:document.querySelectorAll('section.piece').length,buy:!!document.getElementById('pbBuy'),locked:document.documentElement.classList.contains('pbL'),wait:document.documentElement.classList.contains('pbWait'),full:!document.querySelector('script[data-full]'),yours:(document.getElementById('pbYours')||{}).textContent||'',lines:(window.D&&D.lines||[]).filter(l=>l&&(l.wide||[]).length).length,sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,tabs:document.querySelectorAll('.ptab').length,lp:document.querySelectorAll('.lp').length}))}
for(const pg of pages){ const fullHtml=fs.readFileSync(path.join(ROOT,pg.replace('.html','.full.html')),'utf8'); const fullPieces=(fullHtml.match(/<section class="piece"/g)||[]).length, free=+(fullHtml.match(/data-free="(\d+)"/)||[0,1])[1], whole=fullHtml.includes('id="listenFirst"');   // free 0: the story only (the shell keeps piece 1, unseen)
 for(const w of [390,1280]){ allow=true;
  const ctx=await ctxNew(w); const p=await ctx.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message.slice(0,140))); p.on('dialog',d=>{errs.push('dialog '+d.message());d.dismiss()});
  // A visitor
  await p.goto('https://t.test/'+pg); await p.waitForTimeout(2500);
  const lb=await p.$('#listenFirst')||await p.$('#pPlay'); if(lb){await lb.click().catch(()=>{}); await p.waitForTimeout(1500);}
  const lock2=await p.$('.lp[data-p="'+free+'"], .ptab[data-lock]'); if(lock2){await lock2.click({force:true}).catch(()=>{}); await p.waitForTimeout(800);}
  let s=await state(p);
  ok(s.buy&&!s.full&&s.pieces===(whole?Math.max(1,free):0)&&(whole&&free?s.lines>free:s.lines===Math.max(1,free))&&!(await p.$eval('#pbBuy',()=>{const e=document.querySelector('#piece1,#pPlay');return !!e.offsetParent}).catch(()=>false))===(free===0)&&s.sw<=s.cw+1&&!errs.length, `${pg} @${w} visitor: shell, price, the free pieces only (pieces ${s.pieces}, lines ${s.lines}) ${errs.join('|')}`);
  // B student link
  calls.length=0; await p.goto('about:blank'); await p.goto('https://t.test/'+pg+'#k='+STU); await p.waitForTimeout(6000); s=await state(p);
  ok(s.full&&!s.buy&&!s.locked&&!s.wait&&s.pieces===fullPieces&&(s.lines>1||fullPieces===0)&&!errs.length&&s.sw<=s.cw+1, `${pg} @${w} student link: full page written in (pieces ${s.pieces}/${fullPieces}, lines ${s.lines}, yours "${s.yours}", tabs ${s.tabs}) ${errs.join('|')}`);
  ok(p.url().indexOf('#k=')<0, 'the token is not left in the address');
  // C again: straight from the kept key
  calls.length=0; await p.reload(); await p.waitForTimeout(4000); s=await state(p);
  ok(s.full&&!s.buy&&!s.wait&&calls.indexOf('pb_page_key')<0&&!errs.length, `${pg} @${w} again: opens from the kept key, no key asked (${calls.join(',')})`);
  // D revoked
  allow=false; await p.reload(); await p.waitForTimeout(4500); s=await state(p);
  const kept=await p.evaluate(id=>localStorage.getItem('pb_piece_key_v1:'+id), (fullHtml.match(/data-id="([^"]+)"/)||[])[1]);
  ok(s.locked&&!kept&&!errs.length, `${pg} @${w} revoked: locked again and the key forgotten`);
  await p.reload(); await p.waitForTimeout(2500); s=await state(p); ok(!s.full&&s.buy&&!errs.length,'then the shell');
  // E tampered key
  allow=true; await p.evaluate(([id,v])=>localStorage.setItem('pb_piece_key_v1:'+id,JSON.stringify({v:v,k:'0'.repeat(64)})), [(fullHtml.match(/data-id="([^"]+)"/)||[])[1], await p.evaluate(()=>document.querySelector('script[data-full]').dataset.v)]);
  await p.evaluate(()=>{try{localStorage.removeItem('pb_piece_link_v1')}catch(e){}});
  await p.reload(); await p.waitForTimeout(6000); s=await state(p);
  ok(!s.full&&s.buy&&!s.wait&&errs.filter(e=>!/dialog/.test(e)).length===0, `${pg} @${w} wrong key: back to the shell, no loop (${errs.join('|')})`);
  if(w===390&&pg.includes('k485.html')){}
  await ctx.close(); }}
console.log(fails.length?fails.length+' FAILED':'ALL OK'); await b.close();})();
