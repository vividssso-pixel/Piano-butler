const { chromium } = require('playwright');
const M=[[0,5.6,'chord'],[0,18.8,'cake'],[0,28.8,'root-3rd-5th'],[0,38.0,'staff'],[1,15.4,'arpeggio'],[1,24.0,'all-triads'],[2,8.0,'pause-and-try'],[2,13.0,'same-shape-moved-up'],[3,15.0,'which-one'],[4,7.4,'any-white-key'],[4,20.5,'blue-danube'],[4,39.5,'every-white-key']];
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:412,height:900},deviceScaleFactor:2});
await pg.goto(process.argv[2]+'/learn/h1-moving-preview.html');await pg.waitForTimeout(600);
await pg.screenshot({path:process.argv[3]+'/00-page-412.png',fullPage:true});
const st=await pg.$('.stage');let i=1;for(const [c,t,n] of M){await pg.evaluate(([c,t])=>window.pbShow(c,t),[c,t]);await st.screenshot({path:`${process.argv[3]}/${String(i++).padStart(2,'0')}-part${c+1}-${t}s-${n}-412.png`})}
const p2=await br.newPage({viewport:{width:1280,height:900},deviceScaleFactor:1});await p2.goto(process.argv[2]+'/learn/h1-moving-preview.html');await p2.waitForTimeout(600);await p2.evaluate(()=>window.pbShow(0,28.8));await p2.screenshot({path:process.argv[3]+'/13-page-1280.png',fullPage:true});
await br.close()})();
