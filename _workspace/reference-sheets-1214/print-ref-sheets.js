// Prints the sheets made by make-ref-sheets.py to A4 PDFs and checks them:
//   node print-ref-sheets.js <html dir> <pdf dir> <fonts.css> [fill]
// fonts.css: @font-face rules for Inter, Playfair Display and Noto Music (e.g. from @fontsource, as the 10 Dec print).
// Checks per page: content inside the body (nothing under the foot, nothing cut off), no sideways overflow,
// the space left at the bottom, the scale used. Exit code 1 on any failure.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [DIR,OUT,FONTS,FILL]=process.argv.slice(2);const fill=+(FILL||0.94);
(async()=>{const b=await chromium.launch();let bad=0;fs.mkdirSync(OUT,{recursive:true});
for(const slug of ['keys','signs','how-to-play']){
  const p=await b.newPage({viewport:{width:900,height:1200}});const e=[];p.on('pageerror',x=>e.push(x.message));
  await p.goto('file://'+path.resolve(DIR,slug+'.html'));
  await p.addStyleTag({content:fs.readFileSync(FONTS,'utf8').replace(/url\(\//g,'url(http://localhost:8766/')});
  await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
  await p.emulateMedia({media:'print'});
  const fit=await p.evaluate(f=>window.rsFit(f[0],f[1]),[fill,slug=='signs']);await p.waitForTimeout(200);
  const rep=await p.evaluate(()=>[...document.querySelectorAll('[data-ref-page]')].map(pg=>{
    const b=pg.querySelector('.bk-body'),br=b.getBoundingClientRect();
    const foot=pg.querySelector('[data-sheet-foot]').getBoundingClientRect();
    let low=0,cut=0,wide=0;b.querySelectorAll('*').forEach(el=>{const r=el.getBoundingClientRect();if(!r.height)return;
      if(!el.children.length&&el.textContent.trim()||el.tagName=='svg'){low=Math.max(low,r.bottom);if(r.bottom>br.bottom+0.5)cut++;if(r.right>br.right+0.5||r.left<br.left-0.5)wide++}});
    return {page:pg.dataset.refPage,bodyBottom:Math.round(br.bottom),contentBottom:Math.round(low),footTop:Math.round(foot.top),gapToFoot:Math.round(foot.top-low),cut,wide}}));
  await p.pdf({path:OUT+'/'+slug+'.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
  rep.forEach(r=>{if(r.cut||r.wide||r.gapToFoot<4)bad++});
  console.log(slug,'scale',fit.z.toFixed(3),'(each page',fit.best.map(x=>x.toFixed(3)).join(', ')+')',JSON.stringify(rep),e.length?'ERRORS '+e:'no page errors');
  await p.close();}
await b.close();process.exit(bad?1:0)})();
