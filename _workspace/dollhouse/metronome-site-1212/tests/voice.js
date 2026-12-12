const {chromium}=require('playwright');const L=require('./lib.js');
const INIT=`(()=>{window.__st=[];for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const o=P.start;P.start=function(w,...a){try{window.__st.push({w:w||0,buf:!!(this.buffer),dur:this.buffer?+this.buffer.duration.toFixed(3):0,type:this.constructor.name})}catch(e){};return o.call(this,w,...a)}}})()`;
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']});
 const ctx=await b.newContext({viewport:{width:390,height:900},permissions:['microphone']});const net=[];await L.route(ctx,net);await ctx.addInitScript(INIT);
 const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));const reqs=[];p.on('request',r=>reqs.push(r.method()+' '+r.url()));
 await p.goto('http://localhost:8765/drills.html?tool=metronome&site=1');await p.waitForTimeout(2500);
 const panel=p.locator('[data-testid=metro-count]');
 async function play(label){await p.evaluate(()=>{window.__st=[]});await p.getByRole('button',{name:/Start/}).click();await p.waitForTimeout(2600);await p.getByRole('button',{name:/Stop/}).click();await p.waitForTimeout(300);
  const s=await p.evaluate(()=>window.__st);const types=[...new Set(s.map(x=>x.type+(x.buf?'('+x.dur+'s)':'')))];console.log(label,'starts',s.length,types.slice(0,6).join(' '));}
 for(const c of ['Woodblock','Tick','Beep']){await panel.getByRole('button',{name:c,exact:true}).click();await p.waitForTimeout(1200);await play('click '+c);}
 await panel.getByRole('button',{name:/Voice 1 2 3 4/}).click();await p.waitForTimeout(1500);
 for(const v of ['Female (US)','Female (UK)','Male']){const n0=reqs.length;await panel.getByRole('button',{name:v,exact:true}).click();await p.waitForTimeout(2500);await play('voice '+v);console.log('  fetched',reqs.slice(n0).filter(u=>u.includes('audio/count')).map(u=>u.split('8765/')[1]).slice(0,3).join(', '));}
 await panel.getByRole('button',{name:'My voice',exact:true}).click();await p.waitForTimeout(800);
 const priv=await p.locator('[data-testid=metro-private]').innerText();console.log('private line:',priv);
 await p.screenshot({path:'v-myvoice-390.png',fullPage:true});
 const nBefore=reqs.length;
 for(const w of ['1','2','3','4']){const box=panel.locator('div',{has:p.locator(`div:text-is("${w}")`)}).filter({has:p.locator('button[title=Record], button[title="Re-record"]')}).last();
  await box.locator('button[title=Record], button[title="Re-record"]').click();await p.waitForTimeout(1200);await box.locator('button[title=Record], button[title="Re-record"]').click();await p.waitForTimeout(800);
  await p.evaluate(()=>{window.__st=[]});await box.locator('button[title=Listen]').click();await p.waitForTimeout(500);const pb=await p.evaluate(()=>window.__st.length);
  await box.locator('button[title="Keep this take"]').click();await p.waitForTimeout(300);console.log('recorded',w,'playback starts',pb);}
 const recReqs=reqs.slice(nBefore);console.log('requests while recording:',recReqs.length,recReqs.slice(0,5));
 await p.screenshot({path:'v-myvoice-recorded-390.png',fullPage:true});
 const store=await p.evaluate(()=>Object.keys(localStorage).filter(k=>/voice|sound/i.test(k)).map(k=>k+':'+localStorage.getItem(k).length));console.log('stores',store);
 await play('my voice metronome');
 // the app view sees the same voice
 const p2=await ctx.newPage();await p2.goto('http://localhost:8765/drills.html?tool=metronome');await p2.waitForTimeout(2500);
 const appTxt=await p2.evaluate(()=>document.body.innerText.includes('Sound:'));console.log('app view has Sound line',appTxt);
 await p2.getByText(/change/).first().click().catch(()=>{});await p2.waitForTimeout(500);const appVoices=await p2.evaluate(()=>[...document.querySelectorAll('button.chip')].map(b=>b.innerText).filter(t=>/·\s*\d\/9/.test(t)));console.log('app view voice profiles',appVoices);
 await p2.screenshot({path:'v-appview-390.png',fullPage:true});
 const ext=net.filter(u=>!u.startsWith('http://localhost')&&!u.includes('cdnjs'));console.log('non-local requests (blocked):',[...new Set(ext.map(u=>u.split('/')[2]))]);
 console.log('errors',errs);await b.close()})()
