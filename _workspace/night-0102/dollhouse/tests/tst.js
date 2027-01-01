const pw=require('playwright'),fs=require('fs'),path=require('path');
const ROOT=process.env.ROOT, OUT=process.env.OUT||'/home/claude/w/shots'; fs.mkdirSync(OUT,{recursive:true});
const types={'.html':'text/html','.js':'application/javascript','.css':'text/css','.webp':'image/webp','.json':'application/json','.mp3':'audio/mpeg','.png':'image/png','.svg':'image/svg+xml'};
async function mk(b,W){const ctx=await b.newContext({viewport:{width:W,height:W<500?844:900}});const errs=[];
 await ctx.route('**/*',r=>{const u=new URL(r.request().url());
  if(u.host.includes('cdnjs')){const f=u.pathname.includes('react-dom')?'react-dom/umd/react-dom.production.min.js':'react/umd/react.production.min.js';return r.fulfill({body:fs.readFileSync('/home/claude/w/node_modules/'+f),contentType:'application/javascript'});}
  if(u.host==='pb.test'){const f=path.join(process.env.ROOT,decodeURIComponent(u.pathname));if(fs.existsSync(f)&&fs.statSync(f).isFile())return r.fulfill({body:fs.readFileSync(f),contentType:types[path.extname(f)]||'application/octet-stream'});return r.fulfill({status:404,body:''});}
  return r.fulfill({status:204,body:''});});
 const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));return{ctx,p,errs};}
module.exports={mk};
if(require.main===module)(async()=>{const b=await pw.chromium.launch();let bad=0;const note=(ok,m)=>{if(!ok){bad++;console.log('FAIL',m)}};
 for(const W of [390,1280]) for(const KO of [0,1]){const sfx=W+(KO?'-ko':'');
  for(const [name,url,sel] of [['warm','/drills.html?tool=arm-moves&teacher=1','[data-warmups]']]){
   const o=await mk(b,W);await o.p.goto('http://pb.test'+url+(KO?'&lang=ko':''));await o.p.waitForTimeout(4500);
   if(KO){const kb=await o.p.$('button:has-text("한국어")');if(kb){await kb.click();await o.p.waitForTimeout(1300);}}
   const side=await o.p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);note(side<=0,sfx+' sideways '+side);
   const n=await o.p.evaluate(()=>document.querySelectorAll('[data-warm]').length);note(n===6,sfx+' six warm-ups '+n);
   const el=await o.p.$(sel); if(!el){note(false,sfx+' no '+sel);} else { await el.screenshot({path:`${OUT}/warm-${sfx}-a.png`}); await o.p.waitForTimeout(1000); await el.screenshot({path:`${OUT}/warm-${sfx}-b.png`}); }
   const txt=await o.p.evaluate(()=>document.body.innerText);note(!/Flop forward|털썩/.test(txt),sfx+' old words on the page');
   console.log(sfx, 'rag doll words:', (txt.match(/(Sit tall, arms[^\n]*|곧게 앉아 팔을[^\n]*)/)||['-'])[0].slice(0,90));
   note(o.errs.length===0,sfx+' errors '+o.errs.slice(0,2).join(' | '));await o.ctx.close();}}
 console.log(bad?'FAILURES '+bad:'ALL OK');await b.close();})();
