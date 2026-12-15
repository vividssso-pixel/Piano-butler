const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const ROOT=process.argv[2]||'/home/claude/w', OUT=process.argv[3]||'/home/claude/t/shots';fs.mkdirSync(OUT,{recursive:true});
const types={'.html':'text/html','.css':'text/css','.js':'application/javascript','.jpg':'image/jpeg','.png':'image/png','.svg':'image/svg+xml','.woff2':'font/woff2','.pdf':'application/pdf'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);let f=path.join(ROOT,p);if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');
 if(!fs.existsSync(f)){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r);}).listen(8765);
const FONTCSS=[['Playfair Display',700,'/home/claude/fonts/node_modules/@fontsource/playfair-display/files/playfair-display-latin-700-normal.woff2'],['Playfair Display',800,'/home/claude/fonts/node_modules/@fontsource/playfair-display/files/playfair-display-latin-800-normal.woff2'],['Playfair Display',900,'/home/claude/fonts/node_modules/@fontsource/playfair-display/files/playfair-display-latin-900-normal.woff2'],
 ...[400,500,600,700,800].map(w=>['Inter',w,'/home/claude/fonts/node_modules/@fontsource/inter/files/inter-latin-'+w+'-normal.woff2'])].map(([f,w,p])=>"@font-face{font-family:'"+f+"';font-weight:"+w+";font-style:normal;font-display:swap;src:url(/__font?p="+encodeURIComponent(p)+") format('woff2')}").join('\n');
(async()=>{const b=await chromium.launch();let fails=0;const res=[];
for(const page of ['printables/key-signatures-chart.html','printables/practice-diary.html']) for(const W of [320,390,768,1280]){
 const ctx=await b.newContext({viewport:{width:W,height:900},deviceScaleFactor:W<800?2:1});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('**/*',rt=>{const u=rt.request().url();if(u.includes('/__font?p=')){return rt.fulfill({contentType:'font/woff2',body:fs.readFileSync(decodeURIComponent(u.split('p=')[1]))});}
   if(u.includes('fonts.googleapis.com'))return rt.fulfill({contentType:'text/css',body:FONTCSS});
   if(u.startsWith('http://127.0.0.1:8765')||u.startsWith('data:'))return rt.continue();return rt.abort();});
 await p.goto('http://127.0.0.1:8765/'+page);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 const m=await p.evaluate(()=>{const w=document.querySelector('.wrap'),cs=getComputedStyle(w),r=w.getBoundingClientRect();
  const col=[r.left+parseFloat(cs.paddingLeft),r.right-parseFloat(cs.paddingRight)];const e={};
  for(const s of ['.pbf-head','.pbf-run','.pbf-rules','.pbf-title','.pbf-foot','.top','.note']){const x=document.querySelector(s).getBoundingClientRect();e[s]=[+x.left.toFixed(2),+x.right.toFixed(2)];}
  const t=document.querySelector('.pbf-title'),h=t.querySelector('h1');const hr=h.getBoundingClientRect(),fr=t.querySelector('.pbf-fill').getBoundingClientRect(),sr=t.querySelector('.pbf-stub').getBoundingClientRect();
  return {col:col.map(v=>+v.toFixed(2)),e,s:getComputedStyle(t).getPropertyValue('--s'),fs:getComputedStyle(h).fontSize,multi:t.classList.contains('pbf-multi'),
   h1:[hr.left,hr.right].map(v=>+v.toFixed(1)),stub:+sr.width.toFixed(1),fill:+fr.width.toFixed(1),clip:h.scrollWidth>h.clientWidth+0.5,
   sw:document.documentElement.scrollWidth,vw:innerWidth,font:document.fonts.check('900 40px "Playfair Display"'),
   titleTop:t.getBoundingClientRect().top+scrollY, footTop:document.querySelector('.pbf-foot').getBoundingClientRect().top+scrollY, H:document.documentElement.scrollHeight};});
 const ok=Object.entries(m.e).filter(([k])=>k.startsWith('.pbf')&&k!=='.pbf-run'||k==='.pbf-run').every(([k,v])=>Math.abs(v[0]-m.col[0])<0.5&&Math.abs(v[1]-m.col[1])<0.5)&&!m.clip&&m.sw<=m.vw&&!errs.length&&m.font;
 if(!ok)fails++;res.push({page,W,ok,errs,...m});
 const n=path.basename(page,'.html');
 await p.screenshot({path:OUT+'/'+n+'-'+W+'-top.png',clip:{x:0,y:0,width:W,height:Math.min(m.titleTop+(W<800?260:200),m.H)}});
 await p.screenshot({path:OUT+'/'+n+'-'+W+'-bottom.png',fullPage:true,clip:{x:0,y:Math.max(0,m.footTop-220),width:W,height:Math.min(280,m.H-Math.max(0,m.footTop-220))}});
 await ctx.close();}
for(const r of res)console.log(r.page.split('/')[1],r.W,r.ok?'ok':'FAIL',JSON.stringify({col:r.col,e:r.e,s:r.s,fs:r.fs,multi:r.multi,h1:r.h1,stub:r.stub,fill:r.fill,clip:r.clip,sw:r.sw,font:r.font,errs:r.errs}));console.log(fails?'FAILS '+fails:'ALL OK');await b.close();srv.close();})();
