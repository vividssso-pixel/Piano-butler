// One phrase, one screen (sample, 23 Dec 2026): the Rondo's first two phrases and their join, in steps.
// Each size: the screen holds everything (no page scroll, nothing past the edge); Listen and Know sound with both hands at speed without
// click or count-in and end by themselves; Play keeps the reader's hand and speed (a first visit: right hand, slow); More holds the
// switches; Check records (a fake microphone), plays it back, ticks; the mark is kept; the join has three steps; the end; no microphone.
//   node serve.js <site> 8765 &  node t-steps.js [shots dir]
const {chromium}=require('playwright');let bad=0;function ok(c,m){console.log((c?'ok  ':'FAIL')+' '+m);if(!c)bad++}
const U='http://localhost:8765/analysis/mozart-rondo-sonata-c-major-k545-steps.html',SH=process.argv[2];
const st=p=>p.evaluate(()=>({hands:PBP.st.hands,bpm:PBP.TP.get(),click:PBP.TG.click,loop:PBP.st.loop,on:document.getElementById('play').getAttribute('aria-pressed')==='true',id:PBP.st.id}));
const fit=p=>p.evaluate(()=>{const a=document.getElementById('stp').getBoundingClientRect(),out=[];
 document.querySelectorAll('#stp button,#stp a,#stp p,#stp output').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||e.closest('[hidden]')||e.closest('.s-sc'))return;if(r.right>innerWidth+.5||r.left<-.5||r.bottom>innerHeight+.5)out.push((e.id||e.className||e.tagName)+' '+Math.round(r.right)+','+Math.round(r.bottom))});
 document.querySelectorAll('#stp .s-ft button,#stp .s-tabs button,#stp #hands button,#stp .tps button,#stp .s-rc button').forEach(e=>{if(e.offsetWidth&&e.scrollWidth>e.clientWidth+1)out.push('cut: '+e.textContent)});
 return{sx:document.documentElement.scrollWidth-innerWidth,sy:document.documentElement.scrollHeight-innerHeight,h:Math.round(a.height),ih:innerHeight,out,sc:Math.round(document.getElementById('sSc').getBoundingClientRect().height)}});
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']});
for(const [w,h,touch] of [[320,500,true],[375,553,true],[390,664,true],[1280,800,false]]){const W=`[${w}x${h}]`;const cx=await b.newContext({viewport:{width:w,height:h},isMobile:touch,hasTouch:touch,deviceScaleFactor:touch?2:1});
 const p=await cx.newPage();const errs=[];let snd=0;
 await p.addInitScript(()=>{window.__mics=[];const g=navigator.mediaDevices&&navigator.mediaDevices.getUserMedia&&navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);if(g)navigator.mediaDevices.getUserMedia=c=>new Promise(r=>setTimeout(r,350)).then(()=>g(c)).then(s=>{window.__mics.push(s);return s})});p.on('pageerror',e=>errs.push(e.message));await p.route(/googletagmanager/,r=>r.abort());p.on('response',r=>{if(/audio\/piano/.test(r.url())&&r.ok())snd++});
 const shot=async n=>{if(SH)await p.screenshot({path:`${SH}/${w}-${n}.png`})};
 await p.goto(U,{waitUntil:'load'});await p.waitForTimeout(600);
 ok(await p.$eval('meta[name=robots]',m=>m.content)==='noindex, nofollow',W+' noindex, nofollow');
 ok(await p.evaluate(()=>getComputedStyle(document.querySelector('main')).display==='none'&&!document.querySelector('body>header')),W+' the practice page itself is not shown');
 let f=await fit(p);ok(f.sx<=0&&f.sy<=0&&f.h===f.ih&&!f.out.length&&f.sc>=90,W+` Listen: one screen (score ${f.sc}px high)`+(f.out.length?' '+f.out.join(' | '):''));
 ok(await p.$$eval('#sTabs button',B=>B.map(x=>x.textContent).join())==='Listen,Know,Play,Check'&&await p.textContent('#sT')==='Phrase 1',W+' phrase 1: four steps');
 // Listen
 await p.click('#exs .ex:nth-of-type(2)');await p.waitForTimeout(300);ok(!(await st(p)).on,W+' Listen: a tap on the score plays nothing');
 let s=await st(p);ok(s.hands==='both'&&s.bpm===104&&s.click===0&&!s.loop,W+' Listen is set to both hands, 104, no click, no loop');
 await p.click('#sGo');await p.waitForTimeout(1500);s=await st(p);const box=await p.evaluate(()=>!!document.querySelector('#exs .bbx')||[...document.querySelectorAll('#exs .lt')].some(x=>x.style.display==='block'));
 ok(s.on&&box&&await p.textContent('#sGo')==='■ Stop',W+' Listen plays: the score is lit, the button says Stop');await shot('1-listen');
 await p.waitForTimeout(4600);s=await st(p);ok(!s.on&&await p.textContent('#sGo')==='▶ Listen',W+' Listen ends by itself');ok(snd>0,W+` the piano samples came (${snd})`);
 // Know
 await p.click('#sNx');await p.waitForTimeout(150);const kn=await p.evaluate(()=>[...document.querySelectorAll('#exs .kn')].map(d=>d.parentNode.querySelector('img').alt));
 ok(kn.join()==='The score, bar 3,The score, bar 4'&&/imperfect cadence/.test(await p.textContent('#sTx')),W+' Know: bars 3 and 4 are marked, the name is given');
 f=await fit(p);ok(f.sx<=0&&f.sy<=0&&!f.out.length,W+' Know: one screen'+(f.out.length?' '+f.out.join(' | '):''));await shot('2-know');
 await p.click('#sGo');await p.waitForTimeout(700);const from=await p.evaluate(()=>PBBeat.log.length?PBBeat.log[0]:null);s=await st(p);ok(s.on,W+' Hear the ending plays');
 await p.waitForTimeout(2300);ok(!(await st(p)).on,W+' the ending is short (from bar 3) and ends by itself');
 // Play
 await p.click('#sNx');await p.waitForTimeout(150);s=await st(p);
 ok(s.hands==='0'&&s.bpm===62&&await p.$eval('#hands [data-v="0"]',e=>e.getAttribute('aria-pressed'))==='true'&&await p.$eval('.tps [data-tp="62"]',e=>e.getAttribute('aria-pressed'))==='true',W+' Play, first visit: right hand, slow (62)');
 ok(await p.$$eval('#hands button',B=>B.map(x=>x.textContent).join())==='Right,Left,Both',W+' Right, Left, Both');
 f=await fit(p);ok(f.sx<=0&&f.sy<=0&&!f.out.length,W+' Play: one screen'+(f.out.length?' '+f.out.join(' | '):''));await shot('3-play');
 await p.click('#sGo');await p.waitForTimeout(900);ok((await st(p)).on,W+' Play along plays');await p.click('#hands [data-v="1"]');await p.waitForTimeout(300);s=await st(p);ok(s.on&&s.hands==='1',W+' Left while it plays: it goes on with the left hand');
 await p.click('#sGo');ok(!(await st(p)).on,W+' Stop stops');
 await p.click('.s-mo');await p.waitForTimeout(150);ok(await p.isVisible('#sSheet')&&await p.textContent('#sBpm')==='62',W+' More opens with the speed');f=await fit(p);ok(!f.out.length,W+' More: nothing past the edge'+(f.out.length?' '+f.out.join(' | '):''));await shot('3b-more');
 await p.click('#sFast');await p.click('#sFast');ok(await p.textContent('#sBpm')==='64'&&(await st(p)).bpm===64,W+' + + : 64');
 await p.click('#sKeys');await p.waitForTimeout(200);ok(await p.evaluate(()=>document.querySelector('#stp .kbw').offsetHeight>40&&document.querySelectorAll('#kb rect').length>=12),W+' Keys shows the keyboard');
 await p.click('#loop');ok((await st(p)).loop,W+' Loop on');await p.click('#loop');await p.click('#sDone');ok(!(await p.isVisible('#sSheet')),W+' Done closes More');
 await p.click('#sTabs [data-k="know"]');ok(await p.evaluate(()=>document.querySelector('#stp .kbw').offsetHeight===0),W+' Keys on, then Know: no keyboard over the marked bars');
 await p.click('#sTabs [data-k="play"]');ok(await p.evaluate(()=>document.querySelector('#stp .kbw').offsetHeight>40),W+' back in Play: the keyboard is there again');await p.click('.s-mo');await p.click('#sKeys');await p.click('#sDone');
 await p.click('#exs .ex:nth-of-type(3)');await p.waitForTimeout(400);ok((await st(p)).on,W+' Play: a tap on a bar plays from there');await p.click('#sGo');await p.waitForTimeout(450);
 await p.click('#sTabs [data-k="listen"]');s=await st(p);ok(s.hands==='both'&&s.bpm===104&&s.click===0,W+' back in Listen: both hands, 104 again');
 await p.click('#sTabs [data-k="play"]');s=await st(p);ok(s.hands==='1'&&s.bpm===64&&s.click===1,W+' back in Play: left hand, 64, click kept');
 // Check
 await p.click('#sNx');await p.waitForTimeout(150);f=await fit(p);ok(f.sx<=0&&f.sy<=0&&!f.out.length&&f.sc>=90,W+` Check: one screen (score ${f.sc}px high)`+(f.out.length?' '+f.out.join(' | '):''));
 const vis=await p.evaluate(()=>{const b=document.getElementById('sSc').getBoundingClientRect(),T=[...document.querySelectorAll('#exs .ex')];return{n:T.length,inn:T.filter(t=>{const r=t.getBoundingClientRect();return r.top>=b.top-1&&r.bottom<=b.bottom+1}).length,s:document.getElementById('exs').style.getPropertyValue('--s'),tx:(()=>{const t=document.getElementById('sTx');return t.scrollHeight-t.clientHeight})()}});
 ok(vis.tx<=1,W+' Check: all the words are in view');ok(h<600||vis.inn===vis.n,W+` Check: the whole phrase is in view (${vis.inn} of ${vis.n} bars`+(vis.s?', drawn at '+vis.s:'')+')');
 ok(await p.$$eval('.s-ck',B=>B.length)===3&&await p.isHidden('#sMine'),W+' Check: three things, no recording yet');await shot('4-check');
 ok(/stays on this phone/.test(await p.textContent('#sRm')),W+' Check: says where the sound stays');
 await p.click('#sRec');await p.waitForTimeout(120);await p.click('#sRec');await p.waitForTimeout(1900);ok(await p.textContent('#sRec')==='■ Stop'&&/Recording/.test(await p.textContent('#sRm'))&&await p.evaluate(()=>__mics.length)===1,W+' Record, tapped twice: one microphone, recording');
 await p.click('#sRec');await p.waitForTimeout(500);ok(await p.textContent('#sRec')==='● Record again'&&await p.isVisible('#sMine')&&await p.evaluate(()=>__mics.every(s=>s.getTracks().every(t=>t.readyState==='ended'))),W+' Stop: "Hear mine" is there, the microphone is off');
 await p.click('#sMine');await p.waitForTimeout(300);ok(await p.textContent('#sMine')==='■ Stop',W+' Mine plays');await p.waitForTimeout(1900);ok(await p.textContent('#sMine')==='▶ Hear mine',W+' Mine ends by itself');
 for(const i of [0,1,2])await p.click(`.s-ck[data-i="${i}"]`);await shot('4b-ticked');
 ok(await p.textContent('#sNx')==='Next: the join ›',W+' the button says where it goes');await p.click('#sNx');await p.waitForTimeout(200);
 const lg=await p.evaluate(()=>JSON.parse(localStorage.getItem('pb_practice_'+document.body.dataset.piece)||'{}'));ok(lg.p1&&lg.p1[0][1]===2,W+' three ticks: phrase 1 is marked "got it"');
 // the join
 ok(await p.textContent('#sT')==='The join'&&await p.$$eval('#sTabs button',B=>B.map(x=>x.textContent).join())==='Listen,Play,Check'&&(await st(p)).id==='j1',W+' the join: three steps');await shot('5-join');
 await p.click('#sNx');await p.click('#sNx');ok(await p.$$eval('.s-ck',B=>B.length)===1&&/one thing/.test(await p.textContent('.s-ckh')),W+' the join: one thing to listen for');
 ok(await p.isHidden('#sMine')&&await p.textContent('#sRec')==='● Record',W+' the join has no recording of its own yet');
 await p.click('#sNx');await p.waitForTimeout(200);ok(await p.textContent('#sT')==='Phrase 2'&&(await st(p)).id==='p2',W+' then phrase 2');
 await p.click('#sNx');await p.waitForTimeout(150);const k2=await p.evaluate(()=>[...document.querySelectorAll('#exs .kn')].map(d=>d.parentNode.querySelector('img').alt));
 ok(k2.join()==='The score, bar 7,The score, bar 8'&&/perfect cadence/.test(await p.textContent('#sTx')),W+' phrase 2, Know: bars 7 and 8, perfect cadence');await shot('6-know2');
 await p.click('#sNx');await p.click('#sNx');ok(await p.textContent('#sNx')==='Finish ›',W+' the last one says Finish');await p.click('#sNx');await p.waitForTimeout(150);
 ok(/That is the sample/.test(await p.textContent('#sTx'))&&await p.isHidden('#sSc'),W+' the end of the sample');f=await fit(p);ok(f.sx<=0&&f.sy<=0&&!f.out.length,W+' the end: one screen');await shot('7-end');
 ok(await p.$eval('#sAll',a=>a.getAttribute('href'))==='mozart-rondo-sonata-c-major-k545-practice.html',W+' the end links the practice page');
 await p.click('#sAgain');await p.waitForTimeout(200);ok(await p.textContent('#sT')==='Phrase 1'&&await p.isVisible('#sSc'),W+' Start again: back at phrase 1');
 await p.click('#sTabs [data-k="check"]');ok(await p.$$eval('.s-ck[aria-pressed="true"]',B=>B.length)===0&&await p.isHidden('#sMine'),W+' Start again: no old ticks, no old recording');
 await p.reload();await p.waitForTimeout(500);await p.click('#sTabs [data-k="play"]');s=await st(p);ok(s.hands==='1'&&s.bpm===64,W+' after a reload: the hand and the speed are kept');
 ok(!errs.length,W+' no page errors'+(errs.length?': '+errs.join(' | '):''));await cx.close()}
await b.close();
// no microphone: the page says so and the ticks still work
const b2=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const c2=await b2.newContext({viewport:{width:390,height:664}});const p=await c2.newPage();await p.route(/googletagmanager/,r=>r.abort());
await p.goto(U+'#p1',{waitUntil:'load'});await p.waitForTimeout(400);await p.click('#sTabs [data-k="check"]');await p.click('#sRec');await p.waitForTimeout(800);
ok(/microphone|cannot record/i.test(await p.textContent('#sRm'))&&await p.textContent('#sRec')==='● Record',' no microphone: "'+await p.textContent('#sRm')+'"');
await p.click('.s-ck[data-i="0"]');ok(await p.$eval('.s-ck[data-i="0"]',e=>e.getAttribute('aria-pressed'))==='true',' no microphone: the ticks still work');await b2.close();
console.log(bad?`\n${bad} FAILED`:'\nALL OK');process.exit(bad?1:0)})();
