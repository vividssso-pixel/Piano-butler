// node print.js <html> <pdf> : A4 PDF + overflow check
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
await p.goto('file://'+require('path').resolve(process.argv[2]));await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>{const m=document.querySelector('.main').getBoundingClientRect(),l=document.querySelector('.main').lastElementChild.getBoundingClientRect(),f=document.querySelector('.foot').getBoundingClientRect();
const wide=[...document.querySelectorAll('.pg *')].filter(e=>e.getBoundingClientRect().right>737).map(e=>e.className||e.tagName);const s=[...document.querySelectorAll('.main>div')].map(e=>Math.round(e.getBoundingClientRect().height));
return JSON.stringify({mainBottom:m.bottom,lastBottom:l.bottom,foot:f.top,wide,sections:s});}));
await p.pdf({path:process.argv[3],preferCSSPageSize:true,printBackground:true});await b.close();})()
