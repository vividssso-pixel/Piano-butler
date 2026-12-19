/* One engine for the short pages (Burgmüller, Für Elise, Mozart K. 2), analysis and practice. The sound, the lights, the map and
   the beat box all read the same clock (lay). Built by onepage/lib.py, which puts beat.js before it. */
(function(){
var N=D.notes,BPM=D.bpm;                       // note: [bar,pos,len,midi,hand,vel,sound length,flag(1 tie starts, 2 held, 3 grace),id,name], in the piece's beats
var byBar={};N.forEach(function(n){(byBar[n[0]]=byBar[n[0]]||[]).push(n)});
var $=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
/* ---- sound: the site's piano samples */
var HAVE='C2 C3 C4 C5 C6 C7 Ds2 Ds3 Ds4 Ds5 Ds6 Fs2 Fs3 Fs4 Fs5 Fs6 A1 A2 A3 A4 A5 A6'.split(' ').map(function(n){var b={C:0,Ds:3,Fs:6,A:9},l=n.slice(0,-1);return{n:n,m:12*(+n.slice(-1)+1)+b[l]}});
var ctx=null,out=null,bufs={},cur=null;
function near(m){return HAVE.reduce(function(a,f){return Math.abs(f.m-m)<Math.abs(a.m-m)?f:a})}
function onset(b){var d=b.getChannelData(0),sr=b.sampleRate,w=Math.round(sr*.02),h=Math.round(sr*.002),lim=Math.min(d.length,Math.round(sr*1.2)),env=[],i,j,e,mx=0;
 for(i=0;i+w<=lim;i+=h){e=0;for(j=i;j<i+w;j+=2)e+=d[j]*d[j];e=Math.sqrt(e/(w/2));env.push(e);if(e>mx)mx=e}
 if(!mx)return 0;for(i=0;i<env.length;i++)if(env[i]>=mx*.05)break;return i<=0?0:(i*h+w/2)/sr}
function ensure(){if(!ctx){ctx=new(window.AudioContext||window.webkitAudioContext)();out=ctx.createDynamicsCompressor();out.threshold.value=-8;var g=ctx.createGain();g.gain.value=.8;out.connect(g);g.connect(ctx.destination)}if(ctx.state==='suspended')ctx.resume();return ctx}
function load(ms){var need={};ms.forEach(function(m){var f=near(m);need[f.n]=f});return Promise.all(Object.keys(need).map(function(k){if(bufs[k])return bufs[k];
 return bufs[k]=fetch('../audio/piano/'+k+'.mp3').then(function(r){return r.ok?r.arrayBuffer():Promise.reject()}).then(function(ab){return new Promise(function(a,b){ctx.decodeAudioData(ab,a,b)})}).then(function(b){return{b:b,on:onset(b),m:need[k].m}}).catch(function(){bufs[k]=null;return null})}))}
function voice(m,t,len,vel,nodes){Promise.resolve(bufs[near(m).n]).then(function(x){if(!x)return;var g=ctx.createGain(),v=.08+.6*vel*vel+.12*vel;g.connect(out);var t1=Math.max(t,ctx.currentTime);g.gain.setValueAtTime(v,t1);g.gain.setValueAtTime(v,t1+len);g.gain.exponentialRampToValueAtTime(.0008,t1+len+.16);
 var s=ctx.createBufferSource();s.buffer=x.b;s.playbackRate.value=Math.pow(2,(m-x.m)/12);s.connect(g);s.start(t1,x.on);s.stop(t1+len+.2);nodes.push(s)})}
function click(t,acc,nodes){if(t<ctx.currentTime)return;var o=ctx.createOscillator(),g=ctx.createGain();o.frequency.value=acc?1500:1100;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(acc?.2:.11,t+.004);g.gain.exponentialRampToValueAtTime(.0001,t+.05);o.connect(g);g.connect(ctx.destination);o.start(t);o.stop(t+.06);nodes.push(o)}
function lat(){try{return ctx.outputLatency||ctx.baseLatency||0}catch(e){return 0}}
/* where a count begins in a bar, then its end. A bar may start inside a count (the end part of a bar that is cut for an upbeat, D.cstart 1.5) */
function segs(b){var c=D.cstart[b]||0,p=[0];for(var k=Math.floor(c)+1;k<c+D.len[b];k++)p.push(k-c);p.push(D.len[b]);return p}
/* the place in bar s of a layout at time x, in beats */
function posIn(s,x){var k=0;while(k<s.at.length-2&&x>=s.at[k+1])k++;return s.p[k]+(x-s.at[k])/(s.at[k+1]-s.at[k])*(s.p[k+1]-s.p[k])}
/* ---- the clock: bars of any length; slowings and pauses (D.stretch) count in every Listen and in practice */
function lay(bars,o){var t=0,seq=[],q=60/BPM/(o.rate||1);bars.forEach(function(b,i){var st=D.stretch[b],at=[t],p=segs(b);for(var k=0;k+1<p.length;k++){t+=q*(p[k+1]-p[k])*(st?st[k]:1);at.push(t)}seq.push({b:b,i:i,t:at[0],at:at,p:p,n:D.len[b]})});
 var T=function(i,p){var s=seq[i];if(!s)return t;if(p<0)return s.t+p*q;if(p>=s.n)return p===s.n?s.at[s.at.length-1]:T(i+1,p-s.n);var k=0;while(p>=s.p[k+1])k++;return s.at[k]+(p-s.p[k])/(s.p[k+1]-s.p[k])*(s.at[k+1]-s.at[k])};
 var ev=[];seq.forEach(function(s,i){(byBar[s.b]||[]).forEach(function(n){if(o.hand!=null&&n[4]!==o.hand)return;var held=n[7]===2&&i>0&&D.next[seq[i-1].b]===s.b,on=n[7]===1&&seq[i+1]&&D.next[s.b]===seq[i+1].b;ev.push({n:n,t0:T(i,n[1]),t1:T(i,n[1]+n[2]),s1:T(i,n[1]+(n[7]===1&&!on?n[2]:n[6])),strike:!held})})});
 return{seq:seq,ev:ev,end:t,T:T}}
window.pbLay=lay;
/* ---- the beat you can see: the box on the score, over the beat that sounds (beat.js); the count word "1 + 2 +" in its label */
var BB=D.bar,TP=null;function myRate(){return TP?TP.get()/BPM:D.slow}
function cells(b){var c=[],s=D.cstart[b]||0;for(var h=0;h<D.len[b]*2;h++){var a=s+h/2,k=Math.floor(a);c.push({w:a===k?String(k+1):'+',s:k===0,k:k-Math.floor(s),a:a})}return c}
function shown(h){return $$('.sl',h).filter(function(e){return e.offsetParent})}
function boxOn(h,bar,beat,word,first,i,late,tag,at,wait){var b=null;shown(h).some(function(l){return b=$('.bar[data-b="'+bar+'"]',l)});if(!b)return;var e=b.pbE;PBBox(h).at(b.parentNode,e[beat],e[beat+1]-e[beat],word,first,i,late,tag,at,wait)}
function beatAt(L,x,q,ci,hosts,t0){var k=-1,i,late,w;
 if(x<0){if(!ci)return;var y=x/q+ci;if(y<0)return;i=Math.floor(y%BB*2);late=x-(Math.floor(y*2)/2-ci)*q;w=i%2?'+':String(i/2+1);var f=L.seq[0].b;   /* the count-in: the box waits on the first beat, the words count */
  hosts.forEach(function(h){boxOn(h,f,0,w,i<2,i,late,'in'+Math.floor(y/BB),t0+x-late,true)});return}
 L.seq.forEach(function(s,n){if(x>=s.t)k=n});var s=L.seq[k];if(!s)return;i=0;w=cells(s.b);while(i<w.length-1&&x>=L.T(k,(i+1)/2))i++;if(i&&w[i].w==='+'&&(D.stretch[s.b]||[])[w[i].k]>=1.8)i--;   /* a pause: the box stands still until the next beat */
 late=x-L.T(k,i/2);hosts.forEach(function(h){boxOn(h,s.b,w[i].k,w[i].w,w[i].s,i,late,'b'+k,t0+x-late)})}
function cls(sel,c,on){$$(sel).forEach(function(e){e.classList.toggle(c,on)})}
function clear(){$$('.lit').forEach(function(e){e.classList.remove('lit')});$$('.wkey,.bkey').forEach(function(e){e.classList.remove('R','L')});$$('.ph').forEach(function(e){e.style.opacity=0})}
var lastW=null;function stopAll(keep){if(!cur)return;var c=cur;cur=null;if(c.o.whole)lastW={part:c.o.part,at:c.ended?0:(c.o.from||0)+Math.max(0,c.k||0)};c.nodes.forEach(function(n){try{n.stop()}catch(e){}});cancelAnimationFrame(c.raf);if(c.btn&&keep!==c.btn){c.btn.classList.remove('on');c.btn.textContent=c.btn.dataset.label}clear();PBBoxOff();$$('.time').forEach(function(e){e.textContent=''});if($('#nowbar'))$('#nowbar').hidden=true;$$('.fwX').forEach(function(b){b.textContent='▶ Play'})}
window.pbStop=function(){stopAll()};window.pbCur=function(){return cur};
/* o: {btn,rate,hand,clicks,countin,loop,scope,whole,part,full,my: follows the reader's own tempo, at: [bar of the list, beat] to go on from there} */
function play(bars,o){o=o||{};stopAll(o.btn);ensure();var me=cur={nodes:[],raf:0,btn:o.btn,bars:bars,o:o,log:[]};
 if(o.btn){if(!o.btn.dataset.label)o.btn.dataset.label=o.btn.textContent;o.btn.classList.add('on');o.btn.textContent='■ Stop'}
 var L=lay(bars,o);me.L=L;load(L.ev.map(function(e){return e.n[3]})).then(function(){if(cur!==me)return;
  var q=60/BPM/(o.rate||1),ci=o.countin&&!o.at?BB+(D.cstart[bars[0]]||0):0,x0=o.at?L.T(o.at[0],o.at[1]):0,t0=ctx.currentTime+(o.at?.06:.2)+ci*q-x0;me.t0=t0;me.x0=x0;
  for(var c0=0;c0<ci;c0++)click(t0-(ci-c0)*q,c0%BB===0,me.nodes);
  if(o.clicks)L.seq.forEach(function(s){var c=D.cstart[s.b]||0;s.p.forEach(function(p,k){if(p<s.n&&(p+c)%1===0)click(t0+s.at[k],p+c===0,me.nodes)})});
  if(!o.mute)L.ev.forEach(function(e){if(e.strike&&e.t0>=x0-1e-4){me.log.push([e.n[0],e.n[8]]);voice(e.n[3],t0+e.t0,Math.max(.05,e.s1-e.t0-.01),e.n[5],me.nodes)}});
  var last=-1,lit={},W=o.whole?fwOf(o.btn):null,root=W||o.scope||document.createElement('i'),hosts=$$('.score',root),turn=-1;L.seq.forEach(function(s,i){if(i&&turn<0&&ordOf(s.b)<=ordOf(L.seq[i-1].b))turn=i});
  if(o.follow)o.follow(bars[0]);
  (function tick(){if(cur!==me)return;var x=ctx.currentTime-lat()-t0,k=-1;L.seq.forEach(function(s,i){if(x>=s.t)k=i});if(o.at&&x<x0){me.raf=requestAnimationFrame(tick);return}me.x=x;
   if(x>=L.end){me.ended=true;if(o.loop){play(o.full||bars,Object.assign({},o,{at:null}));return}stopAll();if(o.done)o.done();return}
   if(k!==last&&k>=0){last=k;me.k=k;var s=L.seq[k],P=D.pieceOf[s.b],sc=root;cls('.bar.lit','lit',false);$$('.bar[data-b="'+s.b+'"]',sc).forEach(function(e){e.classList.add('lit')});
    cls('.pb','lit',false);cls('.pb[data-p="'+P+'"]','lit',true);if(turn>0&&!o.whole&&o.scope)$$('.time',o.scope).forEach(function(e){e.textContent=k<turn?'First time':'Second time'});
    if(o.follow)o.follow(s.b);if(o.whole){var h=(o.from||0)+k,m=o.part?'':D.home[h]||'';$$('.wp,.wk,.ws').forEach(function(e){e.classList.toggle('lit',h>=+e.dataset.s&&h<+e.dataset.e)});$$('#nowbar .mini i').forEach(function(e){e.classList.toggle('lit',h>=+e.dataset.s&&h<+e.dataset.e)});
     var sc2=$('.ws.lit'),tx=(sc2?sc2.dataset.n+' · ':'')+(P+1)+'. '+D.titles[P]+' · '+(say(s.b)?'bar '+say(s.b):'the first notes');if(m)me.msg=[m,k+3];tx=(me.msg&&k<me.msg[1]?me.msg[0]+' ':'')+tx;$('#nowT').textContent=tx;$('.fwT',W).textContent=tx;follow(W,P,s.b)}}
   beatAt(L,x,q,ci,hosts,t0);
   if(o.whole){var mb=$('#map').getBoundingClientRect();if(mb.bottom<150)W.classList.remove('atop');$('#nowbar').hidden=mb.bottom>90&&mb.top<innerHeight-120}

   L.ev.forEach(function(e,i){var on=x>=e.t0&&x<e.t1-.02;if(!!lit[i]===on)return;lit[i]=on;$$('[data-h="'+e.n[8]+'"]',root).forEach(function(el){el.classList.toggle('lit',on)});
    var key=$('#kb [data-m="'+e.n[3]+'"]');if(key)key.classList.toggle(e.n[4]?'L':'R',on)});
   if(k>=0&&o.scope){var ph=$('.ph',o.scope),r=$('.roll',o.scope);if(ph){var s2=L.seq[k],pos=posIn(s2,x),off=(ph.dataset.off.match(new RegExp('(?:^|,)'+s2.b+':(\\d+)'))||[0,0])[1],px=(+off+pos)*+ph.dataset.u;ph.setAttribute('x1',px);ph.setAttribute('x2',px);ph.style.opacity=1;if(r&&r.scrollWidth>r.clientWidth){var sc2=r.scrollWidth/+ph.dataset.w;r.scrollLeft=px*sc2-r.clientWidth*.4}}}
   me.raf=requestAnimationFrame(tick)})()})}
function say(b){return D.label[b]||D.say[b]}
function ordOf(b){return D.order.indexOf(b)}
/* a new tempo while something plays at the reader's speed: go on from the same place, at the new speed */
function retime(){var c=cur;if(!c||!c.o.my)return;var o=Object.assign({},c.o,{rate:myRate()});if(!c.L||c.x==null||c.x<0){play(c.bars,o);return}
 var k=0;c.L.seq.forEach(function(s,i){if(c.x>=s.t)k=i});var s=c.L.seq[k];o.at=[k,Math.min(s.n-.001,posIn(s,c.x))];play(c.bars,o)}
function toggle(b,f){if(cur&&cur.btn===b){stopAll();return}f()}
/* ---- build: scores, bar buttons, rolls */
function build(el,pid,onbar){(typeof pid==='string'?['both']:['wide','narrow']).forEach(function(w){var box=document.createElement('div');box.className=w;(w==='both'?D.joins[pid]:D.lines[pid][w]).forEach(function(ln){var d=document.createElement('div');d.className='sl';d.style.width=ln.w+'%';d.innerHTML=ln.svg;
  ln.bars.forEach(function(b){var x=document.createElement('button');x.className='bar';x.dataset.b=b[0];x.pbE=b[3];x.style.left=b[1]+'%';x.style.width=b[2]+'%';x.setAttribute('aria-label','Play from '+(D.say[b[0]]?'the upbeat in bar '+D.say[b[0]]:D.label[b[0]]?'bar '+D.label[b[0]]:'the start'));x.innerHTML='<i>'+D.label[b[0]]+'</i>';x.addEventListener('click',function(){onbar(b[0])});d.appendChild(x)});box.appendChild(d)});el.appendChild(box)})}
function roll(el,bars){bars=bars.filter(function(b,i){return bars.indexOf(b)===i});var off={},tot=0,nums='',dense=0,lo=200,hi=0,H=130;bars.forEach(function(b){off[b]=tot;tot+=D.len[b];(byBar[b]||[]).forEach(function(n){lo=Math.min(lo,n[3]);hi=Math.max(hi,n[3]);if(n[2]<.4&&n[7]!==3)dense++})});hi+=3;lo-=Math.ceil((hi-lo)*.2)+1;if(hi-lo<30)hi=lo+30;
 var U=40,w=tot*U,h=H/(hi-lo),mn=tot*(dense>20?44:22),s='<svg viewBox="0 0 '+w+' '+H+'" preserveAspectRatio="none" style="width:100%" role="img" aria-label="The notes as a picture: high is high, long is long">';
 bars.forEach(function(b,i){if(!i||!D.say[b]||D.next[bars[i-1]]!==b)s+='<line x1="'+off[b]*U+'" x2="'+off[b]*U+'" y1="0" y2="'+H+'" stroke="#e2e1ec"/>';nums+='<i style="left:'+100*off[b]/tot+'%">'+D.label[b]+'</i>'});
 bars.forEach(function(b){(byBar[b]||[]).forEach(function(n){var x=Math.max(0,(off[b]+n[1])*U);s+='<rect class="n'+(n[4]?' L':'')+'" data-h="'+n[8]+'" x="'+(x+.6)+'" y="'+(H-(n[3]-lo+1)*h)+'" width="'+(n[2]*U-1.2)+'" height="'+Math.max(4,h*1.4)+'" rx="1.5"/>'})});
 el.innerHTML='<div class="in" style="min-width:'+mn+'px">'+s+'<line class="ph" data-off="'+bars.map(function(b){return b+':'+off[b]}).join()+'" data-u="'+U+'" data-w="'+w+'" x1="0" x2="0" y1="0" y2="'+H+'"/></svg>'+nums+'</div>'}
$$('.piece').forEach(function(sec){var pl=D.play[+sec.dataset.p],L=$('.listen',sec),S=$('.slow',sec);
 var go=function(from,btn,rate){play(pl.indexOf(from)<0?[from]:pl.slice(pl.indexOf(from)),{btn:btn,rate:rate,scope:sec,my:btn===S});pbEv(D.ev+'_listen',{piece_no:+sec.dataset.p+1,slow:rate<1})};
 build($('.score',sec),+sec.dataset.p,function(x){var slow=cur&&cur.btn===S;go(x,slow?S:L,slow?myRate():1)});roll($('.roll',sec),D.show[+sec.dataset.p]);
 L.addEventListener('click',function(){toggle(L,function(){go(pl[0],L,1)})});S.addEventListener('click',function(){toggle(S,function(){go(pl[0],S,myRate())})})});
/* ---- the map plays in place (her 19 Dec 14:55): a tap on a part or a piece plays it here, the page does not move; the small window under
   the map shows the score line that sounds, with the beat box. The same Play at the end of the page has its own window. */
function fwOf(btn){var h=btn&&btn.id==='playWhole'?$('#whole').parentNode:$('#map'),w=$$('.fw',h);return w[btn&&btn.id==='playWhole'?w.length-1:0]}
/* the strip of piece P in a window: drawn once, the next piece a moment before it is needed, so the box never waits for a drawing */
function strip(W,P){var F=$('.score',W),d=$('.pw[data-p="'+P+'"]',F);if(d)return d;d=document.createElement('div');d.className='pw';d.dataset.p=P;F.appendChild(d);build(d,P,function(b){var i=-1,s=cur&&cur.o.whole?cur.o.from+Math.max(0,cur.k||0):0;D.heard.forEach(function(x,n){if(x===b&&(i<0||Math.abs(n-s)<Math.abs(i-s)))i=n});playWhole(W===fwOf($('#playWhole'))?$('#playWhole'):$('#listenFirst'),i)});return d}
strip.has=function(W,P){return!!$('.pw[data-p="'+P+'"]',W)};
function follow(W,P,b){var F=$('.score',W),a=$('.fwl',W);W.hidden=false;$('.fwX',W).textContent='■ Stop';if(W.pbP!==P){W.pbP=P;PBBox(F).off();$$('.pw',F).forEach(function(e){e.hidden=true});strip(W,P).hidden=false;if(P+1<D.titles.length)setTimeout(function(){if(cur&&cur.o.whole&&!strip.has(W,P+1))strip(W,P+1).hidden=true},300);if(a){a.href='#piece'+(P+1);a.textContent='Read about piece '+(P+1)+' ↓'}}
 var v=$$('.pw:not([hidden])>div',W).filter(function(e){return getComputedStyle(e).display!=='none'})[0],x=v&&$('.bar[data-b="'+b+'"]',v);if(x){PBLine(v,x.parentNode);x.classList.add('lit')}PBSettle(W)}
function playWhole(btn,i){play(D.heard.slice(i||0),{btn:btn,whole:true,from:i||0});pbEv(D.ev+'_whole',{from:i||0})}
function playPart(s,e){play(D.heard.slice(s,e),{whole:true,from:s,part:s+'-'+e});pbEv(D.ev+'_part',{from:s,to:e})}
if($('#map')){['#listenFirst','#playWhole'].forEach(function(s){var b=$(s);b.addEventListener('click',function(){toggle(b,function(){PBPlace($('#map .fw'));playWhole(b,0)})})});$('#nowX').addEventListener('click',function(){stopAll()});
 $$('.fwX').forEach(function(x,n){x.addEventListener('click',function(){if(cur&&cur.o.whole){stopAll();return}var o=lastW||{at:0};if(o.part){var p=o.part.split('-');playPart(+p[0],+p[1])}else playWhole(n?$('#playWhole'):$('#listenFirst'),o.at)})});
 $$('#map .wp,#map .ws').forEach(function(w){w.addEventListener('click',function(){var s=+w.dataset.s,e=+w.dataset.e,k=s+'-'+e;if(cur&&cur.o.whole&&!cur.o.part){playWhole(cur.btn,s);return}if(cur&&cur.o.part===k){stopAll();return}PBPlace($('#map .fw'),w);playPart(s,e)})})}
/* ---- rhythm grids: n cells a bar */
var gt=null;function gstop(){if(gt){gt.nodes.forEach(function(n){try{n.stop()}catch(e){}});cancelAnimationFrame(gt.raf);gt.btn.classList.remove('on');gt.btn.textContent=gt.btn.dataset.label;cls('.gc','lit',false);gt=null}}
$$('.grid').forEach(function(g){var bar=+g.dataset.bar,nc=+g.dataset.n;$$('.gplay',g).forEach(function(b){b.dataset.label=b.textContent;b.addEventListener('click',function(){if(gt&&gt.btn===b){gstop();return}gstop();stopAll();ensure();var me=gt={btn:b,nodes:[],raf:0},rate=b.dataset.r==='my'?myRate():+b.dataset.r,q=60/BPM/rate;b.classList.add('on');b.textContent='■ Stop';
 var ns=byBar[bar];load(ns.map(function(n){return n[3]})).then(function(){if(gt!==me)return;var t0=ctx.currentTime+.12+BB*q,R=rate<.6?2:4,i,r;for(i=0;i<BB;i++)click(t0-(BB-i)*q,i===0,me.nodes);
  for(r=0;r<R;r++){for(i=0;i<BB;i++)click(t0+(r*BB+i)*q,i===0,me.nodes);ns.forEach(function(n){voice(n[3],t0+(r*BB+n[1])*q,Math.min(n[2],n[6])*q*.96,n[5]+.1,me.nodes)})}
  (function tick(){if(gt!==me)return;var x=(ctx.currentTime-lat()-t0)/q;if(x>=R*BB){gstop();return}var c=x<0?-1:Math.floor((x%BB)*nc/BB+1e-6);$$('.gc',g).forEach(function(e){e.classList.toggle('lit',+e.dataset.c===c)});me.raf=requestAnimationFrame(tick)})()});pbEv(D.ev+'_rhythm',{bar:bar})})})});function regrid(){if(gt&&gt.btn.dataset.r==='my'){var b=gt.btn;gstop();b.click()}}
var _play=play;play=function(a,b){gstop();_play(a,b)};
if($('.tempo'))TP=PBTempo({key:D.page,full:BPM,slow:Math.round(BPM*D.slow),min:D.tmin,max:D.tmax,change:function(v){retime();regrid();pbEv(D.ev+'_tempo',{bpm:v})}});
/* ---- practice page */
if($('#practise')){var PR=$('#practise'),ph=0,hand=null,loop=false,TG={beat:1,click:1,words:0,count:1},got=0,STAR={};try{STAR=JSON.parse(localStorage.getItem('pb_'+D.ev+'_stars')||'{}')||{}}catch(e){}
var KB=$('#kb');function keys(bars){var lo=200,hi=0;bars.forEach(function(b){(byBar[b]||[]).forEach(function(n){lo=Math.min(lo,n[3]);hi=Math.max(hi,n[3])})});lo=lo-lo%12;hi=hi+12-hi%12;while(hi-lo<24)lo-=12;
 var wm=[],i,blk=[1,3,6,8,10];for(i=lo;i<=hi;i++)if(blk.indexOf(i%12)<0)wm.push(i);var w=100/wm.length,h='';wm.forEach(function(m,j){h+='<div class="wkey" data-m="'+m+'" style="left:'+j*w+'%;width:'+w+'%"><span>'+(m===60?'<b class="mc">C</b>':m%12===0?'C':'')+'</span></div>'});wm.forEach(function(m,j){if(blk.indexOf((m+1)%12)>=0&&m<hi)h+='<div class="bkey" data-m="'+(m+1)+'" style="left:'+((j+.68)*w)+'%;width:'+w*.64+'%"></div>'});var mi=wm.indexOf(60);if(mi>=0){var end=mi>wm.length*.75;h+='<span class="mct" style="'+(end?'right:calc('+(wm.length-mi)*w+'% + 2px)':'left:calc('+(mi+1)*w+'% + 1px)')+'">middle C</span>'}KB.innerHTML=h}
function prange(){return D.phrases[ph]}
function hint(){var r=prange()[0],has=hand==null||r.some(function(b){return(byBar[b]||[]).some(function(n){return n[4]===hand})});$('#pHint').textContent=has?'':'The '+(hand?'left':'right')+' hand rests here. You hear only the clicks.'}
/* a long row of numbers on a phone: while the score itself is below the screen, the line that sounds stands in a small window at the foot */
var PW=$('.pmap .fw');function pfollow(b){var S=$('#pScore'),low=S.getBoundingClientRect().top>innerHeight-170;PW.hidden=!low;if(!low){PW.classList.remove('atop');return}var F=$('.score',PW);if(PW.pbP!==ph){PW.pbP=ph;PBBox(F).off();F.innerHTML='';build(F,prange()[3],function(b){pplay(b)})}$('.fwT',PW).textContent=prange()[2];$('.fwX',PW).textContent='■ Stop';
 var v=$$('.score>div',PW).filter(function(e){return getComputedStyle(e).display!=='none'})[0],x=v&&$('.bar[data-b="'+b+'"]',v);if(x){PBLine(v,x.parentNode);x.classList.add('lit')}PBSettle(PW)}
$('.fwX',PW).addEventListener('click',function(){toggle($('#pPlay'),function(){pplay()})});
function pplay(from){var r=prange(),b=$('#pPlay');play(from?r[0].slice(r[0].indexOf(from)):r[0],{btn:b,rate:myRate(),my:true,follow:pfollow,hand:hand,loop:loop,full:r[0],clicks:!!TG.click,countin:!!TG.count,scope:PR});pbEv(D.ev+'_practise',{phrase:r[1],bpm:TP.get(),hand:hand==null?'both':hand?'left':'right'})}
var pick=function(i){stopAll();ph=i;got=0;var r=prange();keys(r[0]);$$('.ptab').forEach(function(t,j){t.classList.toggle('sel',j===i);var s=STAR[D.phrases[j][1]];t.innerHTML=D.phrases[j][1]+(s?'<i class="st" aria-label="star">★</i>':'')});$('#pTitle').textContent=r[2];var S=$('#pScore');S.innerHTML='';build(S,r[3],function(b){pplay(b)});roll($('#pRoll'),r[0]);dots();hint();$('#toA').href=D.page+'.html#piece'+(parseInt(r[1])); try{history.replaceState(null,'','#'+r[1])}catch(e){}};
function dots(){$$('.dot').forEach(function(d,i){d.classList.toggle('done',i<got);d.textContent=i<got?'✓':''});$('#starmsg').textContent=STAR[prange()[1]]?'★ You have a star for this one.':''}
$$('.ptab').forEach(function(t,i){t.addEventListener('click',function(){if(i===ph&&cur&&cur.btn&&cur.btn.id==='pPlay'){stopAll();return}pick(i);PBPlace(PW,t);pplay()})});$('#pPlay').addEventListener('click',function(){toggle(this,function(){pplay()})});
function opt(name,f){$$('[data-'+name+']').forEach(function(b){b.addEventListener('click',function(){var was=cur&&cur.btn&&cur.btn.id==='pPlay';$$('[data-'+name+']').forEach(function(x){x.classList.toggle('sel',x===b);x.setAttribute('aria-pressed',x===b)});f(b.dataset[name]);if(was)pplay()})})}
opt('hand',function(v){hand=v==='b'?null:+v;hint()});
function tog(id,f){var b=$(id);b.addEventListener('click',function(){var on=!b.classList.contains('sel');b.classList.toggle('sel',on);b.setAttribute('aria-pressed',on);f(on);if(cur&&cur.btn&&cur.btn.id==='pPlay')pplay()})}
tog('#pLoop',function(v){loop=v});
/* the row of small switches: Beat (the box), Click, Count words, Count-in; kept on this device */
try{var sv=JSON.parse(localStorage.getItem('pb_practice_switches')||'null');if(sv)TG=Object.assign(TG,sv)}catch(e){}
function paint(){PR.classList.toggle('words-on',!!TG.words);PR.classList.toggle('nobeat',!TG.beat);$$('[data-tg]').forEach(function(b){var on=!!TG[b.dataset.tg];b.classList.toggle('sel',on);b.setAttribute('aria-pressed',on)})}
$$('[data-tg]').forEach(function(b){b.addEventListener('click',function(){var k=b.dataset.tg;TG[k]=TG[k]?0:1;paint();try{localStorage.setItem('pb_practice_switches',JSON.stringify(TG))}catch(e){}pbEv(D.ev+'_switch',{name:k,on:!!TG[k]});if((k==='click')&&cur&&cur.btn&&cur.btn.id==='pPlay')pplay()})});paint();
$$('.dot').forEach(function(d,i){d.addEventListener('click',function(){if(got>=3)return;got++;if(got===3){STAR[prange()[1]]=1;try{localStorage.setItem('pb_'+D.ev+'_stars',JSON.stringify(STAR))}catch(e){}pick(ph);got=3;pbEv(D.ev+'_star',{phrase:prange()[1]})}dots()})});
$('#pReset').addEventListener('click',function(){got=0;dots()});(function(){var h=(location.hash||'').slice(1),i=0;D.phrases.forEach(function(x,j){if(x[1]===h)i=j});pick(i)})()}

/* ---- cards: a word opens where it is read */
if($('#sheet')){var SH=$('#sheet');function shut(){if(cur&&cur.o.scope===SH)stopAll();SH.hidden=true}
function card(k){var c=$('#t-'+k);if(!c)return;var C=$('#sheetC');C.innerHTML=c.innerHTML;SH.hidden=false;if(D.joins['c-'+k]){var m=document.createElement('div');m.className='score mini';C.insertBefore(m,$('.where',C));build(m,'c-'+k,function(b){play([b],{scope:SH})})}var h=$('.hear',C),o=$('.hear',c);if(h)hear(h,o);pbEv(D.ev+'_term',{term:k})}
$('#sheetX').addEventListener('click',shut);document.addEventListener('keydown',function(e){if(e.key==='Escape')shut()});document.addEventListener('click',function(e){if(!SH.hidden&&!SH.contains(e.target)&&!(e.target.closest&&e.target.closest('[data-t]')))shut()});
function hear(b){delete b.dataset.label;b.addEventListener('click',function(){toggle(b,function(){play(b.dataset.b.split(',').map(Number),{btn:b,scope:b.closest('#sheet,.card')})})})}
$$('[data-t]').forEach(function(e){e.addEventListener('click',function(){card(e.dataset.t)})});
$$('.card .hear').forEach(function(b){hear(b)});
}
})();
