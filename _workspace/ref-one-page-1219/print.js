// node print.js <html dir> <pdf dir> <fonts.css>   prints every sheet of sheets.py to one A4 page and checks it:
// one page, content inside the body, nothing wider than the body, no overlap of neighbouring cells. Exit 1 on a failure.
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const [DIR,OUT,FONTS]=process.argv.slice(2);const CAP=1.55;
(async()=>{const b=await chromium.launch();let bad=0;fs.mkdirSync(OUT,{recursive:true});
for(const f of fs.readdirSync(DIR).filter(x=>x.endsWith('.html'))){const slug=f.slice(0,-5);
  const p=await b.newPage({viewport:{width:900,height:1200}});const e=[];p.on('pageerror',x=>e.push(x.message));
  await p.goto('http://localhost:8766/_out/'+f);   // over http: from file:// the fonts are refused and titles fall back
  await p.addStyleTag({content:fs.readFileSync(FONTS,'utf8').replace(/url\(\//g,'url(http://localhost:8766/')});
  await p.evaluate(()=>Promise.all(['900 20px "Playfair Display"','800 20px "Playfair Display"','500 12px Inter','800 12px Inter','900 12px Inter'].map(x=>document.fonts.load(x))));
  await p.waitForTimeout(500);await p.emulateMedia({media:'print'});
  const fit=await p.evaluate(c=>window.rsFit(1,false,+document.querySelector('[data-ref-page]').dataset.cap||c),CAP);await p.waitForTimeout(150);
  // a sheet whose widths set its size (data-cap): share the height that is left among its table rows
  const pad=await p.evaluate(()=>{const pg=document.querySelector('[data-ref-page]');if(+pg.dataset.cap>=1.55||!pg.querySelector('.gt,.k2'))return null;
    const st=document.createElement('style');document.head.append(st);const b=pg.querySelector('.bk-body');
    const set=x=>st.textContent=`.gt>div:not(.op-h),.k2 .op-box>div:not(.op-h){padding-top:${x}px !important;padding-bottom:${x}px !important}`;
    const h=()=>[...b.children].reduce((s,k)=>s+k.getBoundingClientRect().height,0)+14*(b.children.length-1);
    let lo=2,hi=16;set(lo);if(h()>b.clientHeight){st.remove();return null}
    for(let i=0;i<16;i++){const m=(lo+hi)/2;set(m);h()<=b.clientHeight?lo=m:hi=m}set(lo);return lo.toFixed(1)});
  const r=await p.evaluate(()=>{const pg=document.querySelector('[data-ref-page]'),b=pg.querySelector('.bk-body'),br=b.getBoundingClientRect(),
    foot=pg.querySelector('[data-sheet-foot]').getBoundingClientRect();let low=0,cut=0,wide=[],n=0;
    b.querySelectorAll('*').forEach(el=>{const q=el.getBoundingClientRect();if(!q.height||el.closest('defs'))return;
      if(!el.children.length&&el.textContent.trim()||el.tagName=='svg'){n++;low=Math.max(low,q.bottom);if(q.bottom>br.bottom+.5)cut++;if(q.right>br.right+.5||q.left<br.left-.5)wide.push((el.textContent||el.tagName).slice(0,20))}});
    const over=[];b.querySelectorAll('.pic,.nr .c,.or>div,.rs-card,.rs-w,.gt>div,.bk i,.k2 .op-box>div,.cols3>div').forEach(el=>{if(el.scrollWidth>el.clientWidth+1)over.push(el.textContent.trim().slice(0,24)||el.querySelector('svg')?.dataset.ex||'svg')});
    const t=pg.querySelector('.stf-title').getBoundingClientRect();
    return {pages:document.querySelectorAll('[data-ref-page]').length,gap:Math.round(foot.top-low),cut,wide,over,title:Math.round(t.width)+'/'+Math.round(br.width),tf:document.fonts.check('900 20px "Playfair Display"')}});
  await p.pdf({path:OUT+'/'+slug+'.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
  if(r.pages!=1||r.cut||r.wide.length||r.over.length||r.gap<4||e.length)bad++;
  console.log(slug,'scale',fit.z.toFixed(3),'row padding',pad,JSON.stringify(r),e.join());await p.close();}
await b.close();process.exit(bad?1:0)})();
