// Pictures for her (14 Dec): D minor and F# major at 412 and 1280 (full page), and each page's fingering at 412 for a contact sheet.
const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const out=process.argv[2];require('fs').mkdirSync(out+'/c',{recursive:true});
 for(const [s,w] of [['d-minor',412],['d-minor',1280],['f-sharp-major',412],['f-sharp-major',1280],['d-sharp-minor',412],['d-minor',320]]){
  const c=await b.newContext({viewport:{width:w,height:900},deviceScaleFactor:2});const p=await c.newPage();await p.route(/googletagmanager/,x=>x.abort());
  await p.goto(`http://localhost:8824/printables/scale-${s}.html`,{waitUntil:'networkidle'});await p.waitForTimeout(500);
  await p.screenshot({path:`${out}/${s}-${w}.png`,fullPage:true});await c.close();}
 const slugs=process.argv.slice(3);
 for(const s of slugs){const c=await b.newContext({viewport:{width:412,height:900},deviceScaleFactor:1});const p=await c.newPage();await p.route(/googletagmanager/,x=>x.abort());
  await p.goto(`http://localhost:8824/printables/scale-${s}.html`,{waitUntil:'networkidle'});await p.waitForTimeout(300);
  const el=p.locator('.form:visible figure.one');await el.screenshot({path:`${out}/c/${s}.png`});await c.close();}
 await b.close();})();
