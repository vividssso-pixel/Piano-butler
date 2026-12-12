const {chromium}=require('playwright');const L=require('./lib.js');
const INIT=`(()=>{window.__st=[];const o=AudioScheduledSourceNode.prototype.start;AudioScheduledSourceNode.prototype.start=function(w,...a){try{window.__st.push([w||0,this.context.currentTime,performance.now()])}catch(e){};return o.call(this,w,...a)}})()`;
async function run(b,bpm,mode){const ctx=await b.newContext({viewport:{width:390,height:900}});await L.route(ctx);await ctx.addInitScript(INIT);
 if(mode)await ctx.addInitScript(`localStorage.setItem('pb_sound_v1',JSON.stringify(${JSON.stringify(mode)}))`);
 const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/drills.html?tool=metronome&site=1');await p.waitForTimeout(2500);
 await p.evaluate((v)=>{const r=document.querySelector('input[type=range]');const s=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;s.call(r,String(v));r.dispatchEvent(new Event('input',{bubbles:true}));r.dispatchEvent(new Event('change',{bubbles:true}));},bpm);
 await p.waitForTimeout(300);const shown=await p.evaluate(()=>document.body.innerText.match(/(\d+)\s*(crotchets|4분)/));
 await p.evaluate(()=>{window.__st=[]});await p.getByRole('button',{name:/Start/}).click();const T=62000;await p.waitForTimeout(T);
 const st=await p.evaluate(()=>window.__st);await p.getByRole('button',{name:/Stop/}).click().catch(()=>{});await p.waitForTimeout(500);const after=await p.evaluate(()=>window.__st.length);
 await ctx.close();return {bpm,shown:shown&&shown[1],st,after,errs};}
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const rs=await Promise.all([run(b,60),run(b,160)]);
 for(const r of rs){const ws=[...new Set(r.st.map(x=>Math.round(x[0]*1000)/1000))].sort((a,b)=>a-b);const per=60/r.bpm;
  const dev=ws.map((w,k)=>w-ws[0]-k*per);const late=r.st.filter(x=>x[0]&&x[0]<x[1]).length;
  console.log('bpm',r.bpm,'shown',r.shown,'beats scheduled',ws.length,'span s',(ws[ws.length-1]-ws[0]).toFixed(3),'expected beats in ~62s',Math.round(62/per),'max |dev| ms',(Math.max(...dev.map(Math.abs))*1000).toFixed(3),'scheduled-in-past',late,'new starts after stop',r.after,'errors',r.errs.length);}
 await b.close()})()
