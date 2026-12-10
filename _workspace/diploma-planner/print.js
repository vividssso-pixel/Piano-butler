// node print.js <out dir> <pdf dir>: one A4 page per planner; fails if the page content overflows.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [DIR,OUT]=process.argv.slice(2);fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});let bad=0;
for(const m of JSON.parse(fs.readFileSync(path.join(DIR,'made.json')))){
  await p.goto('file://'+path.resolve(DIR,m.name+'.html'));await p.evaluate(()=>document.fonts.ready);
  const r=await p.evaluate(()=>{const pg=document.querySelector('.pg');const kids=[...pg.children];const last=kids[kids.length-1].getBoundingClientRect();
    const src=document.querySelector('.src').getBoundingClientRect(),chk=document.querySelector('.chk').getBoundingClientRect();
    return {pgH:pg.scrollHeight,boxH:pg.clientHeight,footBottom:Math.round(last.bottom),gapAboveSource:Math.round(src.top-chk.bottom)};});
  if(r.pgH>r.boxH||r.gapAboveSource<4)bad++;
  await p.pdf({path:path.join(OUT,m.name+'.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});
  console.log(m.name,JSON.stringify(r));}
await b.close();console.log(bad?'OVERFLOW '+bad:'ALL FIT');})();
