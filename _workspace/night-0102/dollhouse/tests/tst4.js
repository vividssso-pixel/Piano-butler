const pw=require('playwright'),fs=require('fs'),path=require('path');
const types={'.html':'text/html','.js':'application/javascript','.css':'text/css','.webp':'image/webp','.json':'application/json'};
(async()=>{const b=await pw.chromium.launch();
 for(const [tag,root] of [['before','/home/claude/w/base'],['after','/home/claude/w/t1']]) for(const KO of [0,1]){
  const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2});
  await ctx.route('**/*',r=>{const u=new URL(r.request().url());if(u.host.includes('cdnjs')){const f=u.pathname.includes('react-dom')?'react-dom/umd/react-dom.production.min.js':'react/umd/react.production.min.js';return r.fulfill({body:fs.readFileSync('/home/claude/w/node_modules/'+f),contentType:'application/javascript'});}
   if(u.host==='pb.test'){const f=path.join(root,decodeURIComponent(u.pathname));if(fs.existsSync(f)&&fs.statSync(f).isFile())return r.fulfill({body:fs.readFileSync(f),contentType:types[path.extname(f)]||'application/octet-stream'});}return r.fulfill({status:404,body:''});});
  const p=await ctx.newPage();await p.goto('http://pb.test/drills.html?tool=arm-moves&teacher=1'+(KO?'&lang=ko':''));await p.waitForTimeout(4000+ (tag==='after'?1050:0));
  await (await p.$('[data-warm="ragdoll"]')).screenshot({path:`/home/claude/w/shots/card-${tag}${KO?'-ko':''}.png`});await ctx.close();}
 await b.close();})();
