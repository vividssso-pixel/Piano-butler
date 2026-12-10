// The scale fingering chart from its own source page: node print-chart.js <src.html> <out.pdf> [fonts css]
const {chromium}=require('playwright');const fs=require('fs');const [SRC,OUT,FONTS]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage();
if(FONTS)await p.route(/fonts\.googleapis/,r=>r.fulfill({body:fs.readFileSync(FONTS),contentType:'text/css'}));
await p.goto('file://'+SRC);await p.waitForTimeout(1500);await p.pdf({path:OUT,format:'A4',printBackground:true,preferCSSPageSize:true});await b.close();})();
