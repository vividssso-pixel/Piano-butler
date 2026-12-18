// the 20 older template sheets in the site's viewer, no solid pink band: node t-band.js in this folder, the repo served on :8765 (piece-analysis-1215/serve.js)
const {chromium}=require('playwright');const fs=require('fs');const B='http://localhost:8765';
(async()=>{const br=await chromium.launch();let bad=0;fs.mkdirSync('band',{recursive:true});
for(const f of fs.readFileSync('sheets-20.txt','utf8').trim().split('\n')){
 const p=await br.newPage({viewport:{width:900,height:1250}}),er=[];p.on('pageerror',e=>er.push(''+e));p.on('console',m=>{if(/error|warn/.test(m.type())&&!/ERR_|Failed to load/.test(m.text()))er.push(m.text())});
 await p.goto(B+'/printables/view.html?f=sheets/'+f);const n=await p.evaluate(()=>document.querySelectorAll('.slide').length);
 for(let i=0;i<n;i++){if(i)await p.click('#next');await p.waitForFunction(i=>document.querySelectorAll('.slide')[i].querySelector('canvas'),i,{timeout:20000});await p.waitForTimeout(500);
  // longest vertical run of pinkish pixels: the solid band is ~30pt tall
  const run=await p.evaluate(i=>{const c=document.querySelectorAll('.slide')[i].querySelector('canvas'),x=c.getContext('2d').getImageData(0,0,c.width,c.height),d=x.data;let best=0,u=c.height/842;for(const q of [.08,.1,.12,.5,.88,.9]){let r=0,X=Math.round(c.width*q);for(let y=0;y<c.height*.25;y++){const k=(y*c.width+X)*4,R=d[k],G=d[k+1],B=d[k+2];if(R>200&&G<215&&B<225&&R-G>25){r++;best=Math.max(best,r)}else r=0}}return best/u},i);
  const s=await p.$$('.pg');await s[i].screenshot({path:'band/'+f.replace('.pdf','')+'-'+(i+1)+'.png'});
  if(run>8||er.length){bad++;console.log('BAD',f,i+1,run,er.slice(0,2))}}
 console.log(f,n,'ok');await p.close()}
console.log('bad',bad);await br.close()})()
