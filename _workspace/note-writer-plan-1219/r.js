const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});await p.goto('file:///home/claude/nw/sketch.html');await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.page')].map(s=>[s.scrollHeight,s.clientHeight])));
await p.pdf({path:'sketch.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})()
