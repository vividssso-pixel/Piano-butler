// node t-page.js <base url of a copy of the site> <shots dir>
const {chromium}=require('playwright');const [B,O]=process.argv.slice(2);let bad=0;const ok=(c,m)=>{console.log(c?'ok  ':'BAD ',m);if(!c)bad++};
(async()=>{const b=await chromium.launch();for(const w of [390,1280])for(const [n,u] of [['page','printables/weekly-practice-sheet.html'],['shelf','printables.html']]){
 const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:n=='page'?2:1});const er=[];p.on('pageerror',e=>er.push(e.message));
 await p.route(/^https?:\/\/(?!localhost)/,r=>r.abort());await p.goto(B+'/'+u);await p.waitForTimeout(600);
 await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await p.waitForTimeout(800);const r=await p.evaluate(()=>({o:document.documentElement.scrollWidth-innerWidth,t:document.body.innerText,im:[...document.images].filter(i=>/weekly-practice/.test(i.src)).map(i=>[i.naturalWidth,i.naturalHeight,+i.getAttribute('width'),+i.getAttribute('height')]),title:document.title,rb:document.querySelector('meta[name=robots]')?.content||''}));
 ok(r.o<=0,`${n} ${w}: no sideways scroll`);ok(!er.length,`${n} ${w}: no page errors ${er}`);ok(r.im.length&&r.im.every(i=>i[0]==i[2]&&i[1]==i[3]),`${n} ${w}: sheet picture ${JSON.stringify(r.im)}`);
 ok(!/tricky spot|grown-up|question for next|No sign-up|From my teacher/i.test(r.t),`${n} ${w}: no old words`);
 if(n=='page'){ok(r.title=='Weekly Piano Practice Sheet: Free Printable PDF | Piano Butler'&&r.rb=='index, follow','title and robots as before');await p.screenshot({path:`${O}/page-${w}.png`,fullPage:true});
  if(await p.$('a.btn')){await p.click('a.btn');await p.waitForTimeout(2500);const v=await p.evaluate(()=>[location.pathname,document.querySelectorAll('canvas').length,document.body.innerText.slice(0,120)]);ok(/view\.html/.test(v[0])&&v[1]>0&&!er.length,`viewer ${w}: ${JSON.stringify(v)} ${er}`);await p.screenshot({path:`${O}/viewer-${w}.png`})}}
 else{const e=await p.$('a[href*="weekly-practice-sheet"]');await e.scrollIntoViewIfNeeded();await p.waitForTimeout(800);await e.screenshot({path:`${O}/card-${w}.png`})}
 await p.close()}await b.close();console.log(bad?'FAILED '+bad:'ALL OK')})()
