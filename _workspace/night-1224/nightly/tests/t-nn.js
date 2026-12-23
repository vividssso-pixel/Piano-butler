const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const R='/home/claude/rig/node_modules/';
async function open(b,v,url,w,h){const ctx=await b.newContext({viewport:{width:w,height:h},isMobile:w<700,hasTouch:w<700,deviceScaleFactor:1});
 await ctx.route('**/*',r=>{const u=new URL(r.request().url());
  if(/react-dom/.test(u.pathname))return r.fulfill({path:R+'react-dom/umd/react-dom.production.min.js',contentType:'text/javascript'});
  if(/react\./.test(u.pathname)&&u.host.includes('cdnjs'))return r.fulfill({path:R+'react/umd/react.production.min.js',contentType:'text/javascript'});
  if(u.host==='pb.test'){const f=path.join('/home/claude/site',v,decodeURIComponent(u.pathname));if(fs.existsSync(f)&&fs.statSync(f).isFile())return r.fulfill({path:f});return r.fulfill({status:404,body:''});}
  return r.fulfill({status:204,body:''});});
 const p=await ctx.newPage();p._errs=[];p.on('pageerror',e=>p._errs.push(e.message));await p.goto('http://pb.test/'+url);await p.waitForTimeout(4000);return [ctx,p];}
module.exports={open,chromium};
if(require.main===module)(async()=>{const b=await chromium.launch();const out=[];
 for(const v of ['base','new'])for(const lv of [1,3])for(const [w,h] of [[1280,800],[768,1024],[390,844],[320,568]]){
  const [ctx,p]=await open(b,v,'drills.html?drill=note-names&tab=drill&level='+lv,w,h);
  let seen=null,score=-1;const k2n={k:0,n2k:0};
  for(let q=0;q<10;q++){
   const r=await p.evaluate(()=>{const card=[...document.querySelectorAll('.card')].find(c=>/Question\s*\d+/.test(c.textContent));if(!card)return {err:'nocard',t:document.body.innerText.slice(0,200)};
    const bs=[...card.querySelectorAll('button.choice-btn')].map(x=>{const r=x.getBoundingClientRect();return {x,t:x.textContent.trim(),cx:r.left+r.width/2,cy:r.top,w:Math.round(r.width),h:Math.round(r.height)}});
    if(bs.length!==7){const k=[...card.querySelectorAll('svg rect')].filter(r=>r.getBoundingClientRect().height>60)[0].getBoundingClientRect();return {kind:'name2key',x:k.left+k.width/2,y:k.top+k.height*0.85};}
    const svg=card.querySelector('svg');const keys=[...svg.querySelectorAll('rect')].filter(r=>r.getBoundingClientRect().height>60);const lit=keys.find(r=>r.getAttribute('fill')&&!/^(#fff|#ffffff|white|#26296b|#1a1a1a|#222|black)$/i.test(r.getAttribute('fill')))||keys.find(r=>r.getAttribute('stroke')==='#e4572e');
    if(!lit)return {err:'nolit',fills:keys.map(k=>k.getAttribute('fill')+'/'+k.getAttribute('stroke')).slice(0,20).join(' ')};
    const lr=lit.getBoundingClientRect(),cx=lr.left+lr.width/2;
    const rows=[...new Set(bs.map(b=>Math.round(b.cy)))].sort((a,b)=>a-b);const first=bs.filter(b=>Math.round(b.cy)===rows[0]);
    const under=first.slice().sort((a,b)=>Math.abs(a.cx-cx)-Math.abs(b.cx-cx))[0];
    const kb=svg.getBoundingClientRect();
    const info={order:bs.slice().sort((a,b)=>a.cy-b.cy||a.cx-b.cx).map(b=>b.t).join(''),rows:rows.length,size:[bs[0].w,bs[0].h],gap:Math.round(rows[0]-kb.bottom),rowW:Math.round(Math.max(...first.map(b=>b.cx+b.w/2))-Math.min(...first.map(b=>b.cx-b.w/2))),kbW:Math.round(kb.width),sideways:document.documentElement.scrollWidth>document.documentElement.clientWidth+1};
    under.x.click();return info});
   if(r.kind==='name2key'){await p.mouse.click(r.x,r.y);await p.waitForTimeout(300);await p.evaluate(()=>{const c=[...document.querySelectorAll('.card')].find(c=>/Question\s*\d+/.test(c.textContent));const b=c?[...c.querySelectorAll('button')].filter(x=>x.offsetParent&&/next|finish|see/i.test(x.textContent)):[];if(b[0])b[0].click();});await p.waitForTimeout(400);k2n.n2k++;continue;}
   k2n.k++;
   if(r.err){seen=r;break;}
   if(!seen)seen=r;await p.waitForTimeout(300);
   const st=await p.evaluate(()=>{const ok=!!document.querySelector('.card button.choice-btn.good');const c=[...document.querySelectorAll('.card')].find(c=>/Question\s*\d+/.test(c.textContent));const m=c&&c.textContent.match(/(\d+)\s*correct/);const b=c?[...c.querySelectorAll('button')].filter(x=>x.offsetParent&&/next|finish|see/i.test(x.textContent)):[];if(b[0])b[0].click();return ok&&!document.querySelector('.card button.choice-btn.bad')});
   if(st)score=(score<0?0:score)+1;await p.waitForTimeout(400);}
  const before=score;const fin=await p.evaluate(()=>{const m=document.body.innerText.match(/Finished\D{0,20}(\d+)\s*\/\s*(\d+)/);return m?m[1]+'/'+m[2]:null});
  console.log(v,'L'+lv,w+'x'+h,JSON.stringify(seen),'under-lit score:',fin||score,'key2name q',k2n.k,'name2key q',k2n.n2k,'errs',p._errs.length,p._errs[0]||'');
  if(v==='new'&&lv===1&&(w===390||w===1280))await p.screenshot({path:`/home/claude/shots/nn-L1-${w}.png`});
  await ctx.close();}
 await b.close();})().catch(e=>{console.error('FAIL',e.message.slice(0,400));process.exit(1)});
