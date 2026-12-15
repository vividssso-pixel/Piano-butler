// Frames on the shared sheet template (the app's print of the reference sheets, src/keys.html, as 8a81dd5 and later):
// running head, double rule with dotted band, the title inside staff lines, the chequered foot with the page plaque.
// node frame.js <keys.html> <specs.json> <fonts.css> <out dir>  -> <out>/<slug>.pdf and <out>/frames.json (the body box in pt)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [SRC,SPECS,FONTS,OUT]=process.argv.slice(2);fs.mkdirSync(OUT,{recursive:true});
const specs=JSON.parse(fs.readFileSync(SPECS));const res={};
(async()=>{const b=await chromium.launch();
for(const [slug,s] of Object.entries(specs)){
  const p=await b.newPage({viewport:{width:1200,height:1200}});const err=[];p.on('pageerror',e=>err.push(e.message));
  await p.goto('file://'+path.resolve(SRC));
  await p.addStyleTag({content:fs.readFileSync(FONTS,'utf8').replace(/url\(\//g,'url(http://localhost:8766/')+
    `.ft-m{display:block}.ft-c{display:block;font-weight:500;opacity:.75;letter-spacing:.02em;margin-top:1px}
     [data-sheet-foot]>span{max-width:150mm}`+(s.land?`@page{size:297mm 210mm !important;margin:0}.bk-page{width:297mm!important;height:210mm!important}`:'')});
  const r=await p.evaluate(s=>{
    const pgs=[...document.querySelectorAll('[data-ref-page]')];const pg=pgs[0];
    document.querySelectorAll('body > *').forEach(e=>{if(!e.contains(pg))e.remove()});
    document.querySelectorAll('[data-ref-page]').forEach(e=>{if(e!==pg)e.remove()});document.querySelectorAll('button').forEach(e=>e.remove());
    pg.querySelector('.lb-head span:last-child').textContent=s.label;
    const body=pg.querySelector('.bk-body');const t=body.querySelector('[data-ref-sec]');
    body.prepend(t);[...body.children].forEach(e=>{if(e!==t)e.remove()});
    t.removeAttribute('id');t.dataset.refSec='sheet';t.querySelector('.stf-title').textContent=s.title;
    const a=pg.querySelector('[data-sheet-foot]');a.href=s.href;
    a.innerHTML='<span style="font-size: 9px; font-weight: 700; letter-spacing: 0.04em; line-height: 1.2;">'+s.foot+'</span>'+s.qr;
    pg.querySelector('.lb-no span').textContent='1';
    return true},s);
  await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.emulateMedia({media:'print'});
  const m=await p.evaluate(()=>{const pg=document.querySelector('[data-ref-page]'),pr=pg.getBoundingClientRect();
    const t=pg.querySelector('.bk-body [data-ref-sec]').getBoundingClientRect(),f=pg.querySelector('[data-sheet-foot]').getBoundingClientRect(),
      bd=pg.querySelector('.bk-body').getBoundingClientRect(),st=pg.querySelector('.stf-title').getBoundingClientRect();
    return {left:bd.left-pr.left,right:bd.right-pr.left,top:t.bottom-pr.top+8,bottom:f.top-pr.top-12,W:pr.width,H:pr.height,
            titleW:st.width,titleRight:st.right-pr.left,footTop:f.top-pr.top}});
  await p.pdf(s.land?{path:path.join(OUT,slug+'.pdf'),preferCSSPageSize:true,printBackground:true}:{path:path.join(OUT,slug+'.pdf'),preferCSSPageSize:true,printBackground:true});
  const k=0.75;res[slug]={x0:m.left*k,x1:m.right*k,y0:m.top*k,y1:m.bottom*k,W:m.W*k,H:m.H*k,titleRight:m.titleRight*k,footTop:m.footTop*k,errors:err};
  console.log(slug,JSON.stringify(res[slug]));await p.close();}
fs.writeFileSync(path.join(OUT,'frames.json'),JSON.stringify(res,null,1));await b.close()})();
