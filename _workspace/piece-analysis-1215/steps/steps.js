(function(){
/* ONE PHRASE, ONE SCREEN (sample, 23 Dec 2026; three steps and no join screen since her 21:01). The practice page's engine (window.PBP) does
   the playing, the score, the beat box and the switches; this shell shows one phrase at a time in steps: Listen, Play, Check.
   Listen holds the one thing to know, with "Hear it" for the ending. It always sounds with both hands, at speed, no click, no count-in.
   Play keeps the reader's own hand, speed and switches; from the second phrase on it can start one phrase earlier (the pair).
   A phrase that was heard before opens in Play. Check records with the microphone: the sound stays in this page's memory, is never
   stored and never sent. */
var P=window.PBP;if(!P)return;
var PIECE=document.body.getAttribute('data-piece'),S=JSON.parse(document.getElementById('steps').textContent),ORDER=S.order,STEPS=['listen','play','check'];
function $(i){return document.getElementById(i)}
function $$(s,r){return [].slice.call((r||document).querySelectorAll(s))}
function el(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function ev(n,p){p=p||{};p.piece=PIECE;p.held=true;if(window.pbEv)pbEv(n,p)}
function itemOf(id){return P.D.items.filter(function(x){return x.id===id})[0]}
var NAME={listen:'Listen',play:'Play',check:'Check'},GO={listen:'▶ Listen',play:'▶ Play along'};
var cur=0,step='listen',seen={},ticks={},recs={},my={},pairOn=false,what='';
/* the phrases that were heard before, kept on this device: they open in Play */
var HK='pb_steps_'+PIECE,heard={};try{heard=JSON.parse(localStorage.getItem(HK)||'{}')||{}}catch(e){heard={}}
function hear(id){if(heard[id])return;heard[id]=1;try{localStorage.setItem(HK,JSON.stringify(heard))}catch(e){}}
/* ---------- the shell ---------- */
var app=el('div','',
 '<div class="s-h"><a class="s-bk" href="'+PIECE+'.html">‹ Rondo</a><div class="s-tt"><b id="sT"></b><span id="sB"></span></div><div class="s-pd" id="sD" aria-hidden="true"></div></div>'+
 '<div class="s-tabs" id="sTabs" role="tablist" aria-label="Steps"></div>'+
 '<div class="s-sc" id="sSc"></div>'+
 '<div class="s-tx" id="sTx"></div>'+
 '<div class="s-ft" id="sFt"></div>'+
 '<div class="s-shade" id="sShade" hidden></div>'+
 '<div class="s-sheet" id="sSheet" role="dialog" aria-label="More ways to practise" hidden><div class="s-shh"><h2>More</h2><button type="button" id="sDone">Done</button></div>'+
 '<div class="s-sp"><span>Speed</span><button type="button" id="sSlow" aria-label="One beat a minute slower">−</button><output id="sBpm"></output><button type="button" id="sFast" aria-label="One beat a minute faster">+</button><span>beats a minute</span></div>'+
 '<p class="s-shn" id="sShn">Beat: the orange box on the score. Count: the words 1 + 2 + in the box. Keys: the piano keys, with the note names.</p></div>');
app.id='stp';document.body.appendChild(app);
$('sSc').appendChild(document.querySelector('.pblk'));
/* the practice page's own controls, moved: the hands and the two speeds stand in Play, the switches in More */
var hands=$('hands'),tempo=document.querySelector('.tempo'),tgs=document.querySelector('.tgs');
try{if(!localStorage.getItem('pb_practice_prefs_'+PIECE))hands.querySelector('[data-v="0"]').click()}catch(e){}   /* a first visit starts with the right hand alone, slowly */
hands.appendChild(hands.querySelector('[data-v="both"]'));                       /* Right, Left, Both: the order you learn them in */
var playBox=el('div'),r1=el('div','s-r'),r2=el('div','s-r'),more=el('button','s-mo','⋯');more.type='button';more.setAttribute('aria-label','More: speed, click, count, loop, keys');
r1.appendChild(hands);r2.appendChild(tempo);r2.appendChild(more);playBox.appendChild(r1);playBox.appendChild(r2);
var keysB=el('button','','Keys');keysB.type='button';keysB.id='sKeys';keysB.setAttribute('aria-pressed','false');tgs.appendChild(keysB);
$('sSheet').insertBefore(tgs,$('sShn'));
function keep(){my={hands:P.st.hands,bpm:P.TP.get(),click:P.TG.click,loop:P.st.loop}}
function mode(pl){if(pl){P.st.hands=my.hands;P.TP.set(my.bpm,true);P.TG.click=my.click;P.st.loop=my.loop}else{P.st.hands='both';P.TP.set(P.D.tempo,true);P.TG.click=0;P.st.loop=false}}
keep();
/* the engine draws a phrase, or the pair that ends with it; the address keeps the phrase */
function draw(quietly){var id=ORDER[cur];P.open(pairOn?S.items[id].pair:id,quietly);try{history.replaceState(null,'','#'+id)}catch(e){}}
/* ---------- drawing a step ---------- */
function log(){try{return JSON.parse(localStorage.getItem('pb_practice_'+PIECE)||'{}')||{}}catch(e){return{}}}
function dots(){var L=log(),h='';ORDER.forEach(function(id,i){var a=L[id],l=a&&a.length?a[a.length-1][1]:0;h+='<i class="p'+(l?' l'+l:'')+(i===cur?' s-now':'')+'">'+itemOf(id).n+'</i>'});$('sD').innerHTML=h}
function ring(from){var it=P.item(),T=$$('#exs .ex'),hit=[];it.rows.forEach(function(r,i){var a=null,z=null;r.bars.forEach(function(b){if(b[1]>from+1e-6){a=a==null?b[2]:Math.min(a,b[2]);z=z==null?b[3]:Math.max(z,b[3])}});
  if(a!=null){var d=el('div','kn');d.style.left=(a/r.w*100)+'%';d.style.width=(Math.min(r.w,z)-a)/r.w*100+'%';T[i].appendChild(d);hit.push(d)}});
 if(hit.length>1)hit.forEach(function(d,i){d.classList.add(i===0?'a':i===hit.length-1?'z':'m')});
 /* bring the marked bars into view: the last one as far as the first one stays in */
 if(hit[0]){var sc=$('sSc'),b=sc.getBoundingClientRect(),a=hit[0].parentNode.getBoundingClientRect(),z=hit[hit.length-1].parentNode.getBoundingClientRect();
  if(a.top<b.top)sc.scrollTop+=a.top-b.top-6;else if(z.bottom>b.bottom)sc.scrollTop+=Math.min(z.bottom-b.bottom+6,a.top-b.top-6)}}
/* in Check the whole phrase is drawn smaller until it fits its box */
function fit(){var x=$('exs'),sc=$('sSc');x.style.removeProperty('--s');if(step!=='check')return;var s=parseFloat(getComputedStyle(x).getPropertyValue('--s'))||.76;
 while(s>.5&&sc.scrollHeight>sc.clientHeight+1){s=Math.max(.5,s-.04);x.style.setProperty('--s',s.toFixed(2))}}
addEventListener('resize',function(){if(!app.classList.contains('end'))fit()});
function unring(){$$('#exs .kn').forEach(function(d){d.parentNode.removeChild(d)})}
function show(tile){var sc=$('sSc'),a=tile.getBoundingClientRect(),b=sc.getBoundingClientRect();if(a.top<b.top+2||a.bottom>b.bottom-2)sc.scrollTop+=a.top-b.top-6}
function nextWord(){var n=ORDER[cur+1];return n?'Next: phrase '+itemOf(n).n+' ›':'Finish ›'}
function render(){var id=ORDER[cur],it=itemOf(id),c=S.items[id],tx=$('sTx'),ft=$('sFt'),h='';
 app.classList.remove('end');app.setAttribute('data-step',step);$('sT').textContent=pairOn?P.item().t:'Phrase '+it.n;$('sB').textContent=pairOn?'':it.t;dots();
 $('sTabs').innerHTML=STEPS.map(function(k){return'<button type="button" role="tab" data-k="'+k+'" aria-selected="'+(k===step)+'" class="'+(seen[id+k]&&k!==step?'done':'')+'">'+NAME[k]+'</button>'}).join('');
 $$('#sTabs button').forEach(function(b){b.addEventListener('click',function(){go(b.getAttribute('data-k'))})});
 unring();if(playBox.parentNode)playBox.parentNode.removeChild(playBox);tx.innerHTML='';tx.scrollTop=0;
 if(step==='listen'){h='<p class="s-big">'+esc(c.listen)+'</p>';
  if(c.know)h+='<div class="s-kn"><div><p class="s-kt">'+esc(c.know)+'</p><p class="s-nm">This ending is '+esc(c.name[0])+' <b>'+esc(c.name[1])+'</b>: '+esc(c.name[2])+'.</p></div><button type="button" id="sEnd" aria-label="Hear the ending">▶ Hear it</button></div>';
  tx.innerHTML=h;if($('sEnd'))$('sEnd').addEventListener('click',function(){press('end')})}
 if(step==='play'){if(c.pair){var pr=el('div','s-r s-pr','<button type="button" data-p="0" aria-pressed="'+!pairOn+'">This phrase</button><button type="button" data-p="1" aria-pressed="'+pairOn+'">'+esc(c.pairWord)+'</button>');
   $$('button',pr).forEach(function(b){b.addEventListener('click',function(){pair(b.getAttribute('data-p')==='1')})});tx.appendChild(pr)}
  tx.appendChild(playBox)}
 if(step==='check'){var n=c.check.length,t=ticks[id]=ticks[id]||[];
  h='<p class="s-ckh">Record it. Listen for '+(n===1?'one thing':['','','two','three'][n]+' things')+'.</p><div class="s-rc"><button type="button" class="rec" id="sRec">● Record</button><button type="button" class="mine" id="sMine" hidden>▶ Hear mine</button><span class="s-rm" id="sRm"></span></div>';
  c.check.forEach(function(q,i){h+='<button type="button" class="s-ck" data-i="'+i+'" aria-pressed="'+(!!t[i])+'"><i>'+(t[i]?'✓':'')+'</i>'+esc(q)+'</button>'});tx.innerHTML=h;
  $$('.s-ck',tx).forEach(function(b){b.addEventListener('click',function(){var i=+b.getAttribute('data-i');t[i]=!t[i];b.setAttribute('aria-pressed',!!t[i]);b.firstChild.textContent=t[i]?'✓':''})});
  $('sRec').addEventListener('click',function(){if(R.mr)recStop();else recStart()});$('sMine').addEventListener('click',mine);recPaint()}
 fit();$('sSc').scrollTop=0;
 ft.innerHTML=step==='check'?'<button type="button" class="nx wide" id="sNx">'+nextWord()+'</button>':'<button type="button" class="go" id="sGo">'+GO[step]+'</button><button type="button" class="nx" id="sNx">Next ›</button>';
 if($('sGo'))$('sGo').addEventListener('click',function(){press('all')});$('sNx').addEventListener('click',next);lab()}
function lab(){var on=$('play').getAttribute('aria-pressed')==='true',b=$('sGo'),e=$('sEnd'),o;
 if(b){o=on&&what!=='end';b.textContent=o?'■ Stop':GO[step];b.classList.toggle('on',o)}
 if(e){o=on&&what==='end';e.textContent=o?'■ Stop':'▶ Hear it';e.classList.toggle('on',o)}}
new MutationObserver(lab).observe($('play'),{attributes:true,attributeFilter:['aria-pressed']});
/* ---------- moving ---------- */
function quiet(){P.stop();recStop();if(R.au){R.au.pause();R.au=null}}
function go(k){quiet();var id=ORDER[cur];if(step==='play')keep();if(step==='listen'&&k!=='listen')hear(id);seen[id+step]=1;step=k;
 if(k!=='play'&&pairOn){pairOn=false;draw(true)}mode(k==='play');render();ev('steps_step',{item:id,step:k})}
function openItem(i,k){quiet();if(step==='play')keep();cur=i;pairOn=false;step=k||(heard[ORDER[cur]]?'play':'listen');mode(step==='play');draw();$('sSc').scrollTop=0;render()}
function pair(on){if(on===pairOn)return;P.stop();pairOn=on;draw(true);render();ev('steps_pair',{item:ORDER[cur],on:on})}
function mark(){var id=ORDER[cur],t=(ticks[id]||[]).filter(Boolean).length,n=S.items[id].check.length;if(!t)return;var b=document.querySelector('#log button[data-v="'+(t>=n?2:1)+'"]');if(b)b.click()}
function next(){var i=STEPS.indexOf(step);if(i<STEPS.length-1){go(STEPS[i+1]);return}
 mark();seen[ORDER[cur]+step]=1;if(cur<ORDER.length-1){openItem(cur+1);return}
 quiet();app.classList.add('end');dots();$('sT').textContent='';$('sB').textContent='';
 $('sTx').innerHTML='<p class="s-endt">That is the sample.</p><p class="s-big">Two phrases, out of eighteen.</p>';
 $('sFt').innerHTML='<button type="button" class="nx" id="sAgain">↺ Start again</button><a class="go" id="sAll" href="'+PIECE+'-practice.html" style="display:flex;align-items:center;justify-content:center;text-decoration:none;border-radius:14px;font-weight:700;font-size:17.5px;min-height:54px;border:1.5px solid var(--navy);background:var(--navy);color:#fff;flex:1">All 18 phrases ›</a>';
 $('sAgain').addEventListener('click',function(){ticks={};seen={};for(var k in recs)URL.revokeObjectURL(recs[k]);recs={};openItem(0)});ev('steps_end',{})}
/* a second press within a moment is the same press. 'all': the phrase (in Play: as set there); 'end': from the marked bars */
var pressT=0;
function press(k){var n=Date.now();if(n-pressT<400)return;pressT=n;var on=$('play').getAttribute('aria-pressed')==='true';if(on&&what===k){P.stop();return}
 var c=S.items[ORDER[cur]];what=k;unring();if(k==='end'){ring(c.end);P.start(c.end,true)}else if(step==='play')P.start();else P.start(P.item().s,true);lab()}
/* a tap on the score plays from that bar in Play only */
$('sSc').addEventListener('click',function(e){if(step!=='play'){e.stopPropagation();e.preventDefault()}else what='all'},true);
/* while it plays, the line of the score that sounds stays in view */
setInterval(function(){if($('play').getAttribute('aria-pressed')!=='true')return;var b=document.querySelector('#exs .bbx'),t=b?b.parentNode:null;
 if(!t)$$('#exs .ex').some(function(x){var l=x.querySelector('.lt');if(l&&l.style.display==='block'){t=x;return true}});if(t&&t.classList.contains('ex'))show(t)},180);
/* ---------- More ---------- */
function sheet(on){$('sSheet').hidden=!on;$('sShade').hidden=!on;if(on)$('sBpm').textContent=P.TP.get()}
more.addEventListener('click',function(){sheet(true)});$('sDone').addEventListener('click',function(){sheet(false)});$('sShade').addEventListener('click',function(){sheet(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')sheet(false)});
function bpm(d){P.TP.set(P.TP.get()+d);$('sBpm').textContent=P.TP.get()}
$('sSlow').addEventListener('click',function(){bpm(-1)});$('sFast').addEventListener('click',function(){bpm(1)});
keysB.addEventListener('click',function(){var on=!document.body.classList.contains('keys');document.body.classList.toggle('keys',on);keysB.setAttribute('aria-pressed',on);draw(true)});
/* ---------- Check: record yourself ---------- */
var R={mr:null,stream:null,chunks:[],au:null,t0:0,iv:0,wait:false},KEEP='The sound stays on this phone. It is not sent.';
function recMsg(s){var m=$('sRm');if(m)m.textContent=s}
function recBad(m){R.bad=true;recMsg(m)}
function recPaint(){var b=$('sRec'),m=$('sMine');if(!b)return;var has=!!recs[ORDER[cur]];b.textContent=R.mr?'■ Stop':(has?'● Record again':'● Record');b.classList.toggle('on',!!R.mr);m.hidden=!has||!!R.mr;m.textContent=R.au?'■ Stop':'▶ Hear mine';m.classList.toggle('on',!!R.au);
 if(!R.mr&&!R.wait&&!R.bad)recMsg(has?'':KEEP)}
function recStart(){if(R.wait||R.mr)return;P.stop();if(R.au){R.au.pause();R.au=null}
 if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia||!window.MediaRecorder){recBad('No microphone here. Play it, and listen as you play.');return}
 R.wait=true;var at=ORDER[cur];
 navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}}).then(function(s){R.wait=false;R.bad=false;
  if(step!=='check'||ORDER[cur]!==at||R.mr){s.getTracks().forEach(function(t){t.stop()});return}
  var id=ORDER[cur],mr;try{mr=new MediaRecorder(s)}catch(e){s.getTracks().forEach(function(t){t.stop()});recBad('This browser cannot record. Play it, and listen as you play.');return}
  R.mr=mr;R.stream=s;R.chunks=[];R.t0=Date.now();
  mr.ondataavailable=function(e){if(e.data&&e.data.size)R.chunks.push(e.data)};
  mr.onstop=function(){s.getTracks().forEach(function(t){t.stop()});clearInterval(R.iv);var ch=R.chunks;R.mr=null;R.stream=null;R.chunks=[];
   if(ch.length){if(recs[id])URL.revokeObjectURL(recs[id]);recs[id]=URL.createObjectURL(new Blob(ch,{type:mr.mimeType||ch[0].type||'audio/mp4'}))}recPaint()};
  mr.start();recPaint();
  R.iv=setInterval(function(){var t=Math.floor((Date.now()-R.t0)/1000);recMsg('Recording… 0:'+('0'+t).slice(-2));if(t>=45)recStop()},250)
 }).catch(function(){R.wait=false;recBad('The microphone is off for this page. Play it, and listen as you play.')})}
function recStop(){if(R.mr&&R.mr.state!=='inactive'){try{R.mr.stop()}catch(e){}}}
function mine(){if(R.au){R.au.pause();R.au=null;recPaint();return}var u=recs[ORDER[cur]];if(!u)return;P.stop();var a=new Audio(u);R.au=a;a.onended=a.onerror=function(){if(R.au===a){R.au=null;recPaint()}};a.play().catch(function(){R.au=null;recPaint()});recPaint()}
document.addEventListener('visibilitychange',function(){if(document.hidden){recStop();P.stop()}});
/* ---------- start ---------- */
var h0=(location.hash||'').slice(1);openItem(Math.max(0,ORDER.indexOf(h0)));
})();
