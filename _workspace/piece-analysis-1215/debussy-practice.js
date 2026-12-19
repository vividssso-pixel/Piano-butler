(function(){
/* PRACTICE MODE for Clair de lune (16 Dec 2026), adapted from practice.js (Mozart; not changed): 9/8 bars of three big
   beats, note names as printed (from our engraving), the sustain pedal (pedal.json), a STEADY count at 60 / 80 / 100 %
   of the base speed (no rubato here: practice keeps the count even). One piece or one join at a time; its bars lit on the score, the notes with their names,
   the keys on a keyboard; one hand or both; 60 / 80 / 100 %; loop; three right in a row, then a step faster;
   not yet / got it / comfortable kept on this device, shown on the route. The sound engine is model.js's (inlined). */
var D=JSON.parse(document.getElementById('data').textContent),PIECE=document.body.getAttribute('data-piece');
var HELD=/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||'');
function ev(n,p){p=p||{};p.piece=PIECE;if(HELD)p.held=true;if(window.pbEv)pbEv(n,p)}
function $(i){return document.getElementById(i)}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function barOf(b){return Math.floor(b/3+1e-9)+1}
var au=null;
var NM=['C','C♯','D','D♯','E','F','F♯','G','G♯','A','A♯','B'];
var NAMES={};D.names.forEach(function(x){NAMES[x[0].toFixed(3)+'_'+x[1]]=x[2]});
function nameOf(n){return NAMES[n[0].toFixed(3)+'_'+n[2]]||NAMES[(n[0]).toFixed(3)+'_'+n[2]]||NM[n[2]%12]}
/*ENGINE*/
/* ---------- state ---------- */
var ITEMS={};D.items.forEach(function(x){ITEMS[x.id]=x});
var st={id:null,hands:'both',rate:1,loop:false,names:true,run:null,count:0};
var PK='pb_practice_prefs_'+PIECE;try{var pf=JSON.parse(localStorage.getItem(PK)||'{}')||{};['hands','loop','names'].forEach(function(k){if(pf[k]!==undefined)st[k]=pf[k]})}catch(e){}
function savePrefs(){try{localStorage.setItem(PK,JSON.stringify({hands:st.hands,loop:st.loop,names:st.names}))}catch(e){}}
var KEY='pb_practice_'+PIECE,LOG={};try{LOG=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){LOG={}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(LOG))}catch(e){}}
function today(){var d=new Date();return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function lastOf(id){var a=LOG[id];return a&&a.length?a[a.length-1]:null}
var LV=['','not yet','got it','comfortable'];
/* ---------- drawing ---------- */
var item=null,notes=[],tiles=[],roll=null,kb=null;
function hand(n){return st.hands==='both'||String(n[4])===st.hands}
function drawTiles(){var h='';item.rows.forEach(function(r,i){if(i&&r.sys!==item.rows[i-1].sys)h+='<span class="sb" aria-hidden="true"></span>';
  h+='<div class="ex" style="--w:'+r.w+'"><img src="'+r.src+'" width="'+r.w+'" height="'+r.h+'" alt="The score, bar '+r.bar+'"><div class="lt"></div><div class="ph"></div></div>'});
 var ex=$('exs');ex.innerHTML=h;var sw=0,L={};item.rows.forEach(function(r){L[r.sys]=(L[r.sys]||0)+r.w});for(var k in L)sw=Math.max(sw,L[k]);ex.style.setProperty('--sw',Math.min(D.sw,680/sw).toFixed(3));var mw=0;item.rows.forEach(function(r){mw=Math.max(mw,r.w)});ex.style.setProperty('--sp',Math.min(.45,330/mw).toFixed(3));tiles=$$('.ex',ex)}
function drawRoll(){var svg=$('roll'),span=item.e-item.s,PB=72,Wv=span*PB+20,H=180,lo=127,hi=0;
 notes.forEach(function(n){lo=Math.min(lo,n[2]);hi=Math.max(hi,n[2])});lo-=2;hi+=2;
 svg.setAttribute('viewBox','0 0 '+Wv+' '+H);svg.style.width=Wv+'px';svg.style.maxWidth='none';svg.style.minWidth='100%';
 var h='';for(var b=Math.ceil(item.s);b<item.e;b++){var x=(b-item.s)/span*(Wv-20)+10,bar=(b%3===0);
  h+='<line x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="6" y2="'+(H-6)+'" stroke="'+(bar?'#c9c8dc':'#eeedf4')+'" stroke-width="'+(bar?1.2:1)+'"/>';
  if(bar)h+='<text x="'+(x+3).toFixed(1)+'" y="15" fill="#9a9bbd" style="font-weight:600">'+barOf(b)+'</text>'}
 notes.forEach(function(n,i){var x=(ON(n)-item.s)/span*(Wv-20)+10,w=Math.max(16,Math.min(n[1],item.e-n[0])/span*(Wv-20)-1.5),y=H-12-(n[2]-lo)/(hi-lo)*(H-34);
  h+='<g class="nt" data-i="'+i+'"><rect x="'+x.toFixed(1)+'" y="'+(y-7).toFixed(1)+'" width="'+w.toFixed(1)+'" height="14" rx="3" fill="'+(n[4]?'#26296b':'#e4572e')+'"/>'+
   '<text class="nn" x="'+(x+w/2).toFixed(1)+'" y="'+(y+3.6).toFixed(1)+'" text-anchor="middle" fill="#fff">'+nameOf(n)+'</text></g>'});
 h+='<line id="rph" x1="10" x2="10" y1="2" y2="'+(H-2)+'" stroke="#e4572e" stroke-width="2.5" opacity="0"/>';svg.innerHTML=h;
 roll={W:Wv,span:span,g:$$('.nt',svg),ph:$('rph'),svg:svg};shade(item.s-1)}
function drawKb(){var lo=127,hi=0;notes.forEach(function(n){lo=Math.min(lo,n[2]);hi=Math.max(hi,n[2])});for(var need=$('kb').parentNode.clientWidth*.72,g=0;(hi-lo+1)*14<need&&g<60;g++){if(g%2&&lo>24)lo--;else if(hi<105)hi++}while(lo%12!==0&&lo%12!==5)lo--;while(hi%12!==4&&hi%12!==11)hi++;
 var WH=[0,2,4,5,7,9,11],wk=[],bk=[],x=0;for(var m=lo;m<=hi;m++){var pc=m%12;if(WH.indexOf(pc)>=0){wk.push({m:m,x:x});x+=24}else bk.push({m:m,x:x-7})}
 var Wv=x,h='';wk.forEach(function(k){h+='<rect data-m="'+k.m+'" x="'+k.x+'" y="0" width="24" height="92" rx="3" fill="#fff" stroke="#26296b" stroke-width="1"/>';
});wk.forEach(function(k){if(k.m%12===0)h+='<text x="'+(k.x+12)+'" y="86" text-anchor="middle" font-size="'+(k.m===60?10:9)+'" font-weight="'+(k.m===60?700:400)+'" fill="'+(k.m===60?'#26296b':'#6d6e99')+'" stroke="#fff" stroke-width="4" paint-order="stroke" font-family="Inter,system-ui,sans-serif">'+(k.m===60?'middle C':'C'+(Math.floor(k.m/12)-1))+'</text>'});
 bk.forEach(function(k){h+='<rect data-m="'+k.m+'" x="'+k.x+'" y="0" width="14" height="56" rx="2" fill="#26296b"/>'});
 h+='<g id="kbn"></g>';var svg=$('kb');svg.setAttribute('viewBox','-1 -1 '+(Wv+2)+' 94');svg.style.width=Math.round((Wv+2)*0.9)+'px';svg.style.minWidth='100%';svg.innerHTML=h;
 var K={};$$('rect',svg).forEach(function(r){K[r.getAttribute('data-m')]=r});kb={K:K,WH:WH,svg:svg,wk:wk,bk:bk}}
function lightKeys(on,nm){var K=kb.K,lab='';Object.keys(K).forEach(function(m){var r=K[m],pc=m%12,white=kb.WH.indexOf(pc)>=0,c=on[m];
  r.setAttribute('fill',c===undefined?(white?'#fff':'#26296b'):(c?'#5b5fb0':'#e4572e'));if(!white)r.setAttribute('stroke',c!==undefined?'#fff':'none')});
 if(st.names)Object.keys(on).forEach(function(m){var r=K[m],x=+r.getAttribute('x')+(+r.getAttribute('width'))/2,white=kb.WH.indexOf(m%12)>=0;
  lab+='<text x="'+x+'" y="'+(white?70:44)+'" text-anchor="middle" font-size="'+(white?14:10)+'" font-weight="700" fill="#fff" font-family="Inter,system-ui,sans-serif">'+nm[m]+'</text>'});
 $('kbn').innerHTML=lab}
function shade(b){roll.g.forEach(function(g){var n=notes[+g.getAttribute('data-i')],r=g.firstChild,mine=hand(n);
  r.setAttribute('opacity',!mine?'.15':(b>=ON(n)&&b<n[0]+n[1]?'1':(b>=n[0]+n[1]?'.35':'.6')))});
 $$('.nn',roll.svg).forEach(function(t){t.style.display=st.names?'':'none'})}
function light(b){lightRows(item.rows,tiles,b);$('panel').setAttribute('data-beat',b.toFixed(3));
 var x=(b-item.s)/roll.span*(roll.W-20)+10;roll.ph.setAttribute('x1',x.toFixed(1));roll.ph.setAttribute('x2',x.toFixed(1));roll.ph.setAttribute('opacity','1');
 var rw=roll.svg.parentNode;if(rw.scrollWidth>rw.clientWidth+1){var sx=x/roll.W*rw.scrollWidth-rw.clientWidth*.35;if(Math.abs(rw.scrollLeft-sx)>rw.clientWidth*.3)rw.scrollLeft=Math.max(0,sx)}
 shade(b);var on={},nm={};notes.forEach(function(n){if(hand(n)&&b>=ON(n)&&b<n[0]+n[1]){on[n[2]]=n[4];nm[n[2]]=nameOf(n)}});lightKeys(on,nm);keepKeys(on)}
function keepKeys(on){var kw=kb.svg.parentNode;if(kw.scrollWidth<=kw.clientWidth+1)return;var ms=Object.keys(on);if(!ms.length)return;var sc=kw.scrollWidth/(+kb.svg.getAttribute('viewBox').split(' ')[2]),xs=ms.map(function(m){var r=kb.K[m];return (+r.getAttribute('x'))*sc});
 var a=Math.min.apply(null,xs),z=Math.max.apply(null,xs)+24*sc;if(a<kw.scrollLeft||z>kw.scrollLeft+kw.clientWidth)kw.scrollLeft=Math.max(0,(a+z)/2-kw.clientWidth/2)}
function clear(){PBBoxOff();clearRows(tiles);if(roll){roll.ph.setAttribute('opacity','0');shade(item.s-1)}
 if(kb)lightKeys({},{})}
/* ---------- the switches: Beat, Click, Count, Count-in (onepage/whole.js) ---------- */
var FP=document.querySelector('.pmap .fw'),TG=PBSwitches([$('exs'),FP.querySelector('.exs')],function(k,on){ev('practice_switch',{name:k,on:on});if(st.run&&k==='click')start()});
/* the strips that carry the box: the score, and, while the score is below the screen, the small window under the numbers */
function strips(){var m=PBStrip($('exs')),low=$('exs').getBoundingClientRect().top>innerHeight-150;m.rows=item.rows;if(!low){FP.hidden=true;FP.classList.remove('atop');return[m]}
 var w=PBFill(FP,item.id,item.rows,$('exs').getAttribute('style'));FP.querySelector('.fwT').textContent=item.t+' · '+item.bars;return[m,w]}
FP.querySelector('.fwX').addEventListener('click',function(){if(st.run)stop();else start()});
window.PB_RUN=function(){return st.run};
/* ---------- sound ---------- */
function stop(){if(st.run){var r=st.run;st.run=null;r.nodes.forEach(function(n){try{n.stop()}catch(e){}});cancelAnimationFrame(r.raf);clearTimeout(r.t);}if(cur)stopAll();
 $('play').setAttribute('aria-pressed','false');$('play').textContent='▶ Play';FP.querySelector('.fwX').textContent='▶ Play';clear()}
function start(from,on){var go=on===true;if(typeof from!=='number'||from<item.s||from>=item.e)from=item.s;stop();st.rate=TP.get()/D.base;ensure();var ns=[],me={nodes:[],raf:0,t:0};D.notes.forEach(function(n,i){if(n[0]>=item.s-1e-6&&n[0]<item.e-1e-6&&hand(n))ns.push(i)});st.run=me;$('play').setAttribute('aria-pressed','true');$('play').textContent='■ Stop';
 ev('practice_play',{item:item.id,hands:st.hands,bpm:TP.get(),loop:st.loop,from_bar:barOf(from)});
 load(ns.map(function(i){return D.notes[i][2]})).then(function(){if(st.run!==me)return;var clk=CLK.steady;
  (function once(){if(st.run!==me)return;var r=st.rate,q=60/D.base/r,ph=Math.floor(from+1e-6)%3,ci=TG.count&&!go?3+ph:0,t0=ctx.currentTime+.12+ci*q,s0=clk.sec(from),b,sm=r<.8?3:1;me.t0=t0;function T(b){return t0+(clk.sec(b)-s0)/r}
   /* one bar of count-in, then (a phrase that starts inside a bar) the beats up to it; a click on every big beat, the first stronger; slowly also a small click on every small beat */
   for(b=0;b<ci*sm;b++)PBClick(ctx,t0-(ci-b/sm)*q,b%sm?2:(b/sm)%3?1:0,me.nodes);
   if(TG.click)for(b=Math.ceil(from*sm-1e-6);b<item.e*sm-1e-6;b++)PBClick(ctx,T(b/sm),b%sm?2:(b/sm)%3?1:0,me.nodes);
   var pe=pedalEnd(item.e-1e-4),cap=pe!==null?Math.max(item.e,pe):item.e;
   ns.forEach(function(i){var n=D.notes[i];if(n[0]<from-1e-6)return;var en=Math.min(soundEnd(i),cap);voice(n[2],T(ON(n)),Math.max(.06,(T(en)-T(ON(n)))*.98),n[4]===1?n[3]*.78:n[3],me.nodes)});
   var total=(clk.sec(item.e)-s0)/r;
   (function tick(){if(st.run!==me)return;var el=(ctx.currentTime-lat()-t0);
    if(el>=total+.15){clear();if(st.loop){go=false;from=item.s;me.t=setTimeout(once,TG.count?150:700)}else stop();return}
    if(el<0&&ci){var y=el/q+ci,k=Math.floor(y*3+1e-9);if(y>=0)showBeat(strips(),{n:Math.floor(k/9),k:k%9},t0+(k/3-ci)*q,t0+el,'in',r,from)}
    if(el>=0&&el<total){var sb=clk.beat(s0+el*r),c=cellAt(sb);me.b=sb;showBeat(strips(),c,T(Math.max(c.b,from)),t0+el,'b',r)}
    if(el>=0)light(Math.min(item.e-1e-6,clk.beat(s0+el*r)));me.raf=requestAnimationFrame(tick)})()})()})}
/* ---------- the panel ---------- */
function setSeg(id,v){$$('#'+id+' button').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-v')===String(v)?'true':'false')})}
function dots(){$$('#dots i').forEach(function(d,i){d.classList.toggle('on',i<st.count)})}
function route(){$$('#route button').forEach(function(b){var id=b.getAttribute('data-go'),l=lastOf(id);b.classList.remove('l1','l2','l3');if(l)b.classList.add('l'+l[1]);b.classList.toggle('sel',id===st.id);
  b.setAttribute('aria-current',id===st.id?'true':'false')})}
function since(){var l=lastOf(st.id),el=$('since');$$('#log button').forEach(function(b){b.setAttribute('aria-pressed',l&&l[0]===today()&&String(l[1])===b.getAttribute('data-v')?'true':'false')});
 if(!l){el.textContent='Not marked yet.';return}var d=Math.round((new Date(today())-new Date(l[0]))/864e5);el.textContent='Last time: '+LV[l[1]]+', '+(d===0?'today':d===1?'yesterday':d+' days ago')+'.'}
function open(id,quiet){if(!ITEMS[id])id=D.order[0];stop();st.id=id;item=ITEMS[id];st.count=0;dots();$('msg').textContent='';
 notes=D.notes.filter(function(n){return n[0]>=item.s&&n[0]<item.e});
 $('kno').textContent=item.kind==='piece'?'Phrase '+item.n+' · piece '+item.piece.slice(1)+(item.sec==='Coda'?', the coda (the ending)':', in part '+item.sec):'The join';
 $('ktitle').textContent=item.t;$('kbars').textContent=item.bars.charAt(0).toUpperCase()+item.bars.slice(1);
 drawTiles();drawRoll();drawKb();clear();route();since();var sb=document.querySelector('#route .sel');if(sb){var rt=$('route');rt.scrollLeft=Math.max(0,sb.offsetLeft-rt.clientWidth/2)}
 var kw=kb.svg.parentNode;kw.scrollLeft=(kw.scrollWidth-kw.clientWidth)/2;
 var i=D.order.indexOf(id);$('prev').disabled=i<=0;$('next').disabled=i>=D.order.length-1;
 $('toA').href=PIECE+'.html#'+item.piece;
 try{history.replaceState(null,'','#'+id)}catch(e){}if(!quiet)ev('practice_open',{item:id})}
$('play').addEventListener('click',function(){if(st.run)stop();else start()});
/* tap a bar on the score: playback jumps there at once, also while playing  */
$('exs').addEventListener('click',function(e){var x=e.target.closest&&e.target.closest('.ex');if(!x)return;var i=tiles.indexOf(x);if(i<0)return;
 var row=item.rows[i],b=row.bars[0][0];start(b);ev('practice_jump',{item:item.id,bar:barOf(b)})});
$('loop').addEventListener('click',function(){st.loop=!st.loop;this.setAttribute('aria-pressed',st.loop?'true':'false');savePrefs()});
$('names').addEventListener('click',function(){st.names=!st.names;this.setAttribute('aria-pressed',st.names?'true':'false');shade(item.s-1);savePrefs()});
$$('#hands button').forEach(function(b){b.addEventListener('click',function(){var was=!!st.run;st.hands=b.getAttribute('data-v');setSeg('hands',st.hands);savePrefs();if(was)start();else shade(item.s-1)})});
/* the reader's own tempo: while it plays, the music goes on from the same beat at the new speed */
var TP=PBTempo({key:PIECE,full:D.base,slow:Math.round(D.base*.6),min:D.tmin,max:D.tmax,change:function(v){st.count=0;dots();if(st.run){if(st.run.b!=null)start(st.run.b,true);else start()}ev('tempo_set',{bpm:v})}});
$('right').addEventListener('click',function(){st.count++;dots();ev('practice_right',{item:item.id,bpm:TP.get()});
 if(st.count>=3){var nx=TP.get()<D.base?Math.min(D.base,TP.get()+Math.max(2,Math.round(D.base*.1))):null;st.count=0;setTimeout(dots,900);
  if(nx){TP.set(nx);$('msg').textContent='Three in a row! Now try it at '+nx+'.'}
  else $('msg').textContent='Three in a row at full speed. Mark it below, then try the next one.'}
 else $('msg').textContent=st.count===1?'One.':'Two. One more.'});
$('slip').addEventListener('click',function(){st.count=0;dots();$('msg').textContent='Back to zero. Slowly and correctly wins.'});
$$('#log button').forEach(function(b){b.addEventListener('click',function(){var v=+b.getAttribute('data-v'),a=LOG[st.id]=LOG[st.id]||[],t=today();
  if(a.length&&a[a.length-1][0]===t)a[a.length-1][1]=v;else a.push([t,v]);save();route();since();ev('practice_mark',{item:st.id,level:v})})});
$$('#route button').forEach(function(b){b.addEventListener('click',function(){var g=b.getAttribute('data-go');if(st.run&&g===st.id){stop();return}open(g);PBPlace(FP,b);start()})});
$('prev').addEventListener('click',function(){open(D.order[D.order.indexOf(st.id)-1])});
$('next').addEventListener('click',function(){open(D.order[D.order.indexOf(st.id)+1])});
setSeg('hands',st.hands);$('loop').setAttribute('aria-pressed',st.loop?'true':'false');$('names').setAttribute('aria-pressed',st.names?'true':'false');
open((location.hash||'').slice(1)||D.order[0],true);
})();
