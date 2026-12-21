// node print.js <dir with technical-work-*.html and made.json> <pdf out dir>
// Fits each checklist to one A4 page: row padding and type size step down until the table fits the body box (and up to a cap when there is room).
// The blank sheet (made.json blank:true) has fixed slots that fill its block: printed as it is.
// 21 Dec 2026: also writes each page's content block (.content, in pt) into made.json as "content", for compose.py.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [DIR,OUT]=process.argv.slice(2);fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
const M=JSON.parse(fs.readFileSync(path.join(DIR,'made.json')));
for(const m of M){
  await p.goto('file://'+path.resolve(DIR,m.name+'.html'));await p.evaluate(()=>document.fonts.ready);
  const fit=m.blank?{blank:true}:await p.evaluate(()=>{const pg=document.querySelector('.pg'),bd=document.querySelector('.body'),t=bd.querySelector('.in');
    for(let i=0;i<60;i++){const r=3.2-i*0.06,f=11.5-i*0.06;pg.style.setProperty('--r',r+'mm');pg.style.setProperty('--f',f+'pt');
      if(t.offsetHeight<=bd.clientHeight-2)return {r:+r.toFixed(2),f:+f.toFixed(2),table:t.offsetHeight,box:bd.clientHeight};}
    return {r:'FAIL',table:t.offsetHeight,box:bd.clientHeight};});
  if(fit.r==='FAIL')throw new Error('does not fit: '+m.name);
  m.content=await p.evaluate(()=>{const r=document.querySelector('.content').getBoundingClientRect();return [r.left*.75,r.top*.75,r.right*.75,r.bottom*.75]});
  const html=await p.content();fs.writeFileSync(path.join(DIR,m.name+'.fitted.html'),html);
  await p.pdf({path:path.join(OUT,m.name+'.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});
  console.log(m.name,JSON.stringify(fit),m.content.map(x=>x.toFixed(1)).join(' '));}
fs.writeFileSync(path.join(DIR,'made.json'),JSON.stringify(M,null,1));
await b.close();})();
