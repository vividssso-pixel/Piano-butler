const {chromium}=require('playwright');const B='http://localhost:8777';(async()=>{const b=await chromium.launch();let bad=0;
for(const w of [320,390,1280]){const p=await b.newPage({viewport:{width:w,height:900}});const er=[];p.on('pageerror',e=>er.push(e.message));await p.route(/googletagmanager|fonts\.g/,r=>r.abort());
for(const n of ['staff-and-clefs','notes-rests-and-rhythm','time-signatures-chart']){await p.goto(B+'/printables/'+n+'.html');const r=await p.evaluate(()=>({rob:!!document.querySelector('meta[name=robots]'),side:document.documentElement.scrollWidth-innerWidth,vis:[...document.querySelectorAll('a[href]')].filter(a=>a.offsetParent).map(a=>a.href)}));
let held=[];for(const h of new Set(r.vis)){if(h.includes('view.html'))continue;const q=await p.request.get(h);if(!q.ok()||/name="robots" content="noindex/.test(await q.text()))held.push(h)}
const ok=!r.rob&&r.side<=0&&!held.length&&!er.length;if(!ok)bad++;console.log(n,w,ok?'ok':'BAD',held,r.vis.filter(h=>/from=sheet/.test(h)).length,er);
if(n[0]=='s')await p.screenshot({path:`/root/w/op-${n}-${w}.png`,fullPage:true})}
await p.goto(B+'/printables.html');const s=await p.evaluate(()=>{const v=[...document.querySelectorAll('a.sh')].filter(a=>a.offsetParent);return {n:v.length,names:v.map(a=>a.querySelector('b').textContent),nav:[...document.querySelectorAll('.jump a')].filter(a=>a.offsetParent).map(a=>a.textContent),side:document.documentElement.scrollWidth-innerWidth}});console.log(w,JSON.stringify(s));if(s.n!=13||s.side>0)bad++;
await p.locator('#g-reading').screenshot({path:`/root/w/op-shelf-${w}.png`})}
console.log(bad?'BAD':'ALL OK');await b.close()})()
