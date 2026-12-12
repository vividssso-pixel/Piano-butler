const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const dir=process.argv[2];
for(const f of fs.readdirSync(dir).filter(x=>x.endsWith('.html'))){await p.goto('file://'+path.join(dir,f));await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:path.join(dir,f.replace('.html','.pdf')),width:'210mm',height:'297mm',printBackground:true,preferCSSPageSize:true});}
await b.close();})();
