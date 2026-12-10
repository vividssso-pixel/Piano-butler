// node print.js <dir with technical-work-*.html and made.json> <pdf out dir>
// Fits each checklist to one A4 page: row padding and type size step down until the table fits the body box (and up to a cap when there is room).
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [DIR,OUT]=process.argv.slice(2);fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
for(const m of JSON.parse(fs.readFileSync(path.join(DIR,'made.json')))){
  await p.goto('file://'+path.resolve(DIR,m.name+'.html'));await p.evaluate(()=>document.fonts.ready);
  const fit=await p.evaluate(()=>{const pg=document.querySelector('.pg'),bd=document.querySelector('.body'),t=bd.querySelector('.in');
    for(let i=0;i<60;i++){const r=3.2-i*0.06,f=11.5-i*0.06;pg.style.setProperty('--r',r+'mm');pg.style.setProperty('--f',f+'pt');
      if(t.offsetHeight<=bd.clientHeight-2)return {r:+r.toFixed(2),f:+f.toFixed(2),table:t.offsetHeight,box:bd.clientHeight};}
    return {r:'FAIL',table:t.offsetHeight,box:bd.clientHeight};});
  const html=await p.content();fs.writeFileSync(path.join(DIR,m.name+'.fitted.html'),html);
  await p.pdf({path:path.join(OUT,m.name+'.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});
  console.log(m.name,JSON.stringify(fit));}
await b.close();})();
