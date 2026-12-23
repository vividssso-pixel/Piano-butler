// One phrase, one screen (sample, 23 Dec 2026; three steps and no join screen since her 21:01): the Rondo's first two phrases.
// Each size: the screen holds everything (no page scroll, nothing past the edge); Listen sounds with both hands at speed without click or
// count-in and ends by itself; "Hear it" marks the ending's bars and plays from them; Play keeps the reader's hand and speed (a first
// visit: right hand, slow); More holds the switches; phrase 2's Play can start at phrase 1 ("1 + 2 together"); Check records (a fake
// microphone, tapped twice), plays it back, ticks; the mark is kept; a phrase heard before opens in Play; the end; no microphone.
//   node serve.js <site> 8765 &  node t-steps.js [shots dir]
const {chromium}=require('playwright');let bad=0;function ok(c,m){console.log((c?'ok  ':'FAIL')+' '+m);if(!c)bad++}
const U='http://localhost:8765/analysis/mozart-rondo-sonata-c-major-k545-steps.html',SH=process.argv[2];
const st=p=>p.evaluate(()=>({hands:PBP.st.hands,bpm:PBP.TP.get(),click:PBP.TG.click,loop:PBP.st.loop,on:document.getElementById('play').getAttribute('aria-pressed')==='true',id:PBP.st.id}));
const fit=p=>p.evaluate(()=>{const a=document.getElementById('stp').getBoundingClientRect(),out=[];
 document.querySelectorAll('#stp button,#stp a,#stp p,#stp output').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||e.closest('[hidden]')||e.closest('.s-sc'))return;if(r.right>innerWidth+.5||r.left<-.5||r.bottom>innerHeight+.5)out.push((e.id||e.className||e.tagName)+' '+Math.round(r.right)+','+Math.round(r.bottom))});
 document.querySelectorAll('#stp .s-ft button,#stp .s-tabs button,#stp #hands button,#stp .tps button,#stp .s-rc button,#stp .s-pr button,#stp .s-kn button').forEach(e=>{if(e.offsetWidth&&e.scrollWidth>e.clientWidth+1)out.push('cut: '+e.textContent)});
 const t=document.getElementById('sTx');
 return{sx:document.documentElement.scrollWidth-innerWidth,sy:document.documentElement.scrollHeight-innerHeight,h:Math.round(a.height),ih:innerHeight,out,sc:Math.round(document.getElementById('sSc').getBoundingClientRect().height),tx:t.scrollHeight-t.clientHeight}});
const one=f=>f.sx<=0&&f.sy<=0&&f.h===f.ih&&!f.out.length&&f.sc>=90&&f.tx<=1, why=f=>` (score ${f.sc}px)`+(f.out.length?' '+f.out.join(' | '):'')+(f.tx>1?` words cut by ${f.tx}px`:'');
const tab=p=>p.$eval('#sTabs [aria-selected="true"]',e=>e.textContent);
const rings=p=>p.evaluate(()=>[...document.querySelectorAll('#exs .kn')].map(d=>d.parentNode.querySelector('img').alt.replace('The score, ','')).join());
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']});
for(const [w,h,touch] of [[320,500,true],[375,553,true],[390,664,true],[1280,800,false]]){const W=`[${w}x${h}]`;const cx=await b.newContext({viewport:{width:w,height:h},isMobile:touch,hasTouch:touch,deviceScaleFactor:touch?2:1});
 const p=await cx.newPage();const errs=[];let snd=0,img=0;p.on('pageerror',e=>errs.push(e.message));await p.route(/googletagmanager/,r=>r.abort());p.on('response',r=>{if(/audio\/piano/.test(r.url())&&r.ok())snd++;if(/ph-p1p2-\d\.webp/.test(r.url())&&r.ok())img++});
 await p.addInitScript(()=>{window.__mics=[];const g=navigator.mediaDevices&&navigator.mediaDevices.getUserMedia&&navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);if(g)navigator.mediaDevices.getUserMedia=c=>new Promise(r=>setTimeout(r,350)).then(()=>g(c)).then(s=>{window.__mics.push(s);return s})});
 const shot=async n=>{if(SH)await p.screenshot({path:`${SH}/${w}-${n}.png`})};
 await p.goto(U,{waitUntil:'load'});await p.waitForTimeout(600);
 ok(await p.$eval('meta[name=robots]',m=>m.content)==='noindex, nofollow',W+' noindex, nofollow');
 ok(await p.evaluate(()=>getComputedStyle(document.querySelector('main')).display==='none'&&!document.querySelector('body>header')),W+' the practice page itself is not shown');
 ok(await p.$$eval('#sTabs button',B=>B.map(x=>x.textContent).join())==='Listen,Play,Check'&&await p.textContent('#sT')==='Phrase 1'&&await tab(p)==='Listen'&&await p.$$eval('#sD i',D=>D.map(x=>x.textContent).join())==='1,2',W+' phrase 1 opens in Listen: three steps, two phrases, no join');
 let f=await fit(p);ok(one(f),W+' Listen: one screen'+why(f));
 // Listen
 await p.click('#exs .ex:nth-of-type(2)');await p.waitForTimeout(300);ok(!(await st(p)).on,W+' Listen: a tap on the score plays nothing');
 let s=await st(p);ok(s.hands==='both'&&s.bpm===104&&s.click===0&&!s.loop,W+' Listen is set to both hands, 104, no click, no loop');
 ok(/imperfect cadence/.test(await p.textContent('.s-kn'))&&await rings(p)==='',W+' Listen holds the one thing to know; nothing is marked yet');
 await p.click('#sGo');await p.waitForTimeout(1500);s=await st(p);const box=await p.evaluate(()=>!!document.querySelector('#exs .bbx')||[...document.querySelectorAll('#exs .lt')].some(x=>x.style.display==='block'));
 ok(s.on&&box&&await p.textContent('#sGo')==='■ Stop'&&await p.textContent('#sEnd')==='▶ Hear it',W+' Listen plays: the score is lit, its own button says Stop');await shot('1-listen');
 await p.waitForTimeout(4600);s=await st(p);ok(!s.on&&await p.textContent('#sGo')==='▶ Listen',W+' Listen ends by itself');ok(snd>0,W+` the piano samples came (${snd})`);
 await p.click('#sEnd');await p.waitForTimeout(700);s=await st(p);ok(s.on&&await rings(p)==='bar 3,bar 4'&&await p.textContent('#sEnd')==='■ Stop'&&await p.textContent('#sGo')==='▶ Listen',W+' Hear it: bars 3 and 4 are marked, it plays, its own button says Stop');await shot('1b-ending');
 const inview=await p.evaluate(()=>{const b=document.getElementById('sSc').getBoundingClientRect();return[...document.querySelectorAll('#exs .kn')].every(d=>{const r=d.getBoundingClientRect();return r.top>=b.top-2&&r.bottom<=b.bottom+2})});ok(h<560||inview,W+' the marked bars are in view');
 await p.waitForTimeout(2300);ok(!(await st(p)).on&&await p.textContent('#sEnd')==='▶ Hear it',W+' the ending is short (from bar 3) and ends by itself');
 await p.click('#sGo');await p.waitForTimeout(500);ok(await rings(p)===''&&(await st(p)).on,W+' Listen again: the mark is gone');await p.click('#sGo');await p.waitForTimeout(450);
 // Play
 await p.click('#sNx');await p.waitForTimeout(150);s=await st(p);
 ok(await tab(p)==='Play'&&s.hands==='0'&&s.bpm===62&&await p.$eval('#hands [data-v="0"]',e=>e.getAttribute('aria-pressed'))==='true'&&await p.$eval('.tps [data-tp="62"]',e=>e.getAttribute('aria-pressed'))==='true',W+' Play, first visit: right hand, slow (62)');
 ok(await p.$$eval('#hands button',B=>B.map(x=>x.textContent).join())==='Right,Left,Both'&&!(await p.$('.s-pr')),W+' Right, Left, Both; phrase 1 has no "together" row');
 f=await fit(p);ok(one(f),W+' Play: one screen'+why(f));await shot('2-play');
 await p.click('#sGo');await p.waitForTimeout(900);ok((await st(p)).on,W+' Play along plays');await p.click('#hands [data-v="1"]');await p.waitForTimeout(300);s=await st(p);ok(s.on&&s.hands==='1',W+' Left while it plays: it goes on with the left hand');
 await p.click('#sGo');ok(!(await st(p)).on,W+' Stop stops');
 await p.click('.s-mo');await p.waitForTimeout(150);ok(await p.isVisible('#sSheet')&&await p.textContent('#sBpm')==='62',W+' More opens with the speed');f=await fit(p);ok(!f.out.length,W+' More: nothing past the edge'+(f.out.length?' '+f.out.join(' | '):''));await shot('2b-more');
 await p.click('#sFast');await p.click('#sFast');ok(await p.textContent('#sBpm')==='64'&&(await st(p)).bpm===64,W+' + + : 64');
 await p.click('#sKeys');await p.waitForTimeout(200);ok(await p.evaluate(()=>document.querySelector('#stp .kbw').offsetHeight>40&&document.querySelectorAll('#kb rect').length>=12),W+' Keys shows the keyboard');
 await p.click('#loop');ok((await st(p)).loop,W+' Loop on');await p.click('#loop');await p.click('#sDone');ok(!(await p.isVisible('#sSheet')),W+' Done closes More');
 await p.click('#sTabs [data-k="listen"]');s=await st(p);ok(s.hands==='both'&&s.bpm===104&&s.click===0&&await p.evaluate(()=>document.querySelector('#stp .kbw').offsetHeight===0),W+' back in Listen: both hands, 104, no keyboard over the score');
 await p.click('#sTabs [data-k="play"]');s=await st(p);ok(s.hands==='1'&&s.bpm===64&&s.click===1&&await p.evaluate(()=>document.querySelector('#stp .kbw').offsetHeight>40),W+' back in Play: left hand, 64, click and keyboard kept');
 await p.click('.s-mo');await p.click('#sKeys');await p.click('#sDone');
 await p.click('#exs .ex:nth-of-type(3)');await p.waitForTimeout(400);ok((await st(p)).on&&await p.textContent('#sGo')==='■ Stop',W+' Play: a tap on a bar plays from there');await p.click('#sGo');await p.waitForTimeout(450);
 // Check
 await p.click('#sNx');await p.waitForTimeout(150);f=await fit(p);ok(one(f),W+' Check: one screen'+why(f));
 const vis=await p.evaluate(()=>{const b=document.getElementById('sSc').getBoundingClientRect(),T=[...document.querySelectorAll('#exs .ex')];return{n:T.length,inn:T.filter(t=>{const r=t.getBoundingClientRect();return r.top>=b.top-1&&r.bottom<=b.bottom+1}).length,s:document.getElementById('exs').style.getPropertyValue('--s')}});
 ok(h<600||vis.inn===vis.n,W+` Check: the whole phrase is in view (${vis.inn} of ${vis.n} bars`+(vis.s?', drawn at '+vis.s:'')+')');
 ok(await p.$$eval('.s-ck',B=>B.length)===3&&await p.isHidden('#sMine')&&/stays on this phone/.test(await p.textContent('#sRm')),W+' Check: three things, no recording yet, says where the sound stays');await shot('3-check');
 await p.click('#sRec');await p.waitForTimeout(120);await p.click('#sRec');await p.waitForTimeout(1900);ok(await p.textContent('#sRec')==='■ Stop'&&/Recording/.test(await p.textContent('#sRm'))&&await p.evaluate(()=>__mics.length)===1,W+' Record, tapped twice: one microphone, recording');
 await p.click('#sRec');await p.waitForTimeout(500);ok(await p.textContent('#sRec')==='● Record again'&&await p.isVisible('#sMine')&&await p.evaluate(()=>__mics.every(s=>s.getTracks().every(t=>t.readyState==='ended'))),W+' Stop: "Hear mine" is there, the microphone is off');
 await p.click('#sMine');await p.waitForTimeout(300);ok(await p.textContent('#sMine')==='■ Stop',W+' Hear mine plays');await p.waitForTimeout(1900);ok(await p.textContent('#sMine')==='▶ Hear mine',W+' Hear mine ends by itself');
 for(const i of [0,1,2])await p.click(`.s-ck[data-i="${i}"]`);f=await fit(p);ok(one(f),W+' Check, recorded and ticked: one screen'+why(f));await shot('3b-ticked');
 ok(await p.textContent('#sNx')==='Next: phrase 2 ›',W+' the button says where it goes');await p.click('#sNx');await p.waitForTimeout(200);
 const lg=await p.evaluate(()=>JSON.parse(localStorage.getItem('pb_practice_'+document.body.dataset.piece)||'{}'));ok(lg.p1&&lg.p1[0][1]===2,W+' three ticks: phrase 1 is marked "got it"');
 // phrase 2
 ok(await p.textContent('#sT')==='Phrase 2'&&(await st(p)).id==='p2'&&await tab(p)==='Listen'&&/perfect cadence/.test(await p.textContent('.s-kn')),W+' then phrase 2, in Listen (not heard yet)');f=await fit(p);ok(one(f),W+' phrase 2, Listen: one screen'+why(f));
 await p.click('#sEnd');await p.waitForTimeout(600);ok(await rings(p)==='bar 7,bar 8'&&(await st(p)).on,W+' phrase 2, Hear it: bars 7 and 8');await shot('4-listen2');await p.click('#sEnd');await p.waitForTimeout(450);
 await p.click('#sNx');await p.waitForTimeout(150);ok(await p.$$eval('.s-pr button',B=>B.map(x=>x.textContent+':'+x.getAttribute('aria-pressed')).join())==='This phrase:true,1 + 2 together:false',W+' phrase 2, Play: "This phrase" or "1 + 2 together"');
 f=await fit(p);ok(one(f),W+' phrase 2, Play: one screen'+why(f));
 await p.click('.s-pr [data-p="1"]');await p.waitForTimeout(400);s=await st(p);
 const pr=await p.evaluate(()=>({t:document.getElementById('sT').textContent,n:document.querySelectorAll('#exs .ex').length,bars:[...new Set([...document.querySelectorAll('#exs img')].map(i=>i.alt.replace('The score, ','')))].join(),hash:location.hash,e:PBP.item().e,s:PBP.item().s,ok:[...document.querySelectorAll('#exs img')].every(i=>i.complete&&i.naturalWidth>0)}));
 ok(s.id==='p1p2'&&pr.t==='Phrases 1 + 2'&&pr.s===0&&pr.e===16&&pr.bars==='the upbeat,bar 1,bar 2,bar 3,bar 4,bar 5,bar 6,bar 7,bar 8'&&pr.hash==='#p2'&&pr.ok&&img>=9,W+` 1 + 2 together: one score from the upbeat to bar 8 (${pr.n} tiles), the address stays on phrase 2`);
 ok(s.hands==='1'&&s.bpm===64,W+' 1 + 2 together keeps the hand and the speed');f=await fit(p);ok(one(f),W+' 1 + 2 together: one screen'+why(f));await shot('5-together');
 await p.click('#sGo');await p.waitForTimeout(1500);ok((await st(p)).on,W+' 1 + 2 together plays');
 if(w===390){await p.click('.tps [data-tp="104"]');await p.waitForTimeout(8000);const at=await p.evaluate(()=>{const b=document.querySelector('#exs .bbx'),s=document.getElementById('sSc').getBoundingClientRect();if(!b)return null;const r=b.parentNode.getBoundingClientRect();return{bar:b.parentNode.querySelector('img').alt,inn:r.top>=s.top-2&&r.bottom<=s.bottom+2}});
  ok(at&&/bar [5-8]/.test(at.bar)&&at.inn&&(await st(p)).on,W+` it runs on into phrase 2 without a stop, and the score follows (${at&&at.bar})`);await shot('5b-running');await p.waitForTimeout(3800);ok(!(await st(p)).on,W+' and ends by itself at the end of phrase 2');await p.click('.tps [data-tp="62"]');await p.click('.s-mo');await p.click('#sFast');await p.click('#sFast');await p.click('#sDone')}
 else{await p.click('#sGo');await p.waitForTimeout(450)}
 await p.click('.s-pr [data-p="0"]');await p.waitForTimeout(250);ok((await st(p)).id==='p2'&&await p.textContent('#sT')==='Phrase 2',W+' "This phrase": phrase 2 alone again');
 await p.click('.s-pr [data-p="1"]');await p.waitForTimeout(250);await p.click('#sNx');await p.waitForTimeout(200);ok((await st(p)).id==='p2'&&await p.textContent('#sT')==='Phrase 2'&&await tab(p)==='Check',W+' Check is about phrase 2 alone');
 ok(await p.$$eval('.s-ck',B=>B.length)===3&&await p.isHidden('#sMine')&&await p.textContent('#sNx')==='Finish ›',W+' phrase 2, Check: three things, no recording of its own yet, the last one says Finish');f=await fit(p);ok(one(f),W+' phrase 2, Check: one screen'+why(f));
 await p.click('#sNx');await p.waitForTimeout(150);ok(/That is the sample/.test(await p.textContent('#sTx'))&&/Two phrases, out of eighteen/.test(await p.textContent('#sTx'))&&await p.isHidden('#sSc'),W+' the end of the sample');f=await fit(p);ok(f.sx<=0&&f.sy<=0&&!f.out.length,W+' the end: one screen');await shot('6-end');
 ok(await p.$eval('#sAll',a=>a.getAttribute('href'))==='mozart-rondo-sonata-c-major-k545-practice.html',W+' the end links the practice page');
 await p.click('#sAgain');await p.waitForTimeout(200);ok(await p.textContent('#sT')==='Phrase 1'&&await p.isVisible('#sSc')&&await tab(p)==='Play',W+' Start again: phrase 1, heard before, opens in Play');
 await p.click('#sTabs [data-k="check"]');ok(await p.$$eval('.s-ck[aria-pressed="true"]',B=>B.length)===0&&await p.isHidden('#sMine'),W+' Start again: no old ticks, no old recording');
 await p.goto(U+'#p2');await p.reload({waitUntil:'load'});await p.waitForTimeout(500);s=await st(p);ok(await p.textContent('#sT')==='Phrase 2'&&await tab(p)==='Play'&&s.hands==='1'&&s.bpm===64&&s.id==='p2',W+' opened again on phrase 2: Play, the hand and the speed kept');
 ok(!errs.length,W+' no page errors'+(errs.length?': '+errs.join(' | '):''));await cx.close()}
await b.close();
// no microphone: the page says so and the ticks still work
const b2=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const c2=await b2.newContext({viewport:{width:390,height:664}});const p=await c2.newPage();await p.route(/googletagmanager/,r=>r.abort());
await p.goto(U+'#p1',{waitUntil:'load'});await p.waitForTimeout(400);await p.click('#sTabs [data-k="check"]');await p.click('#sRec');await p.waitForTimeout(800);
ok(/microphone|cannot record/i.test(await p.textContent('#sRm'))&&await p.textContent('#sRec')==='● Record',' no microphone: "'+await p.textContent('#sRm')+'"');
await p.click('.s-ck[data-i="0"]');ok(await p.$eval('.s-ck[data-i="0"]',e=>e.getAttribute('aria-pressed'))==='true',' no microphone: the ticks still work');await b2.close();
console.log(bad?`\n${bad} FAILED`:'\nALL OK');process.exit(bad?1:0)})();
