(function(){
var N=D.notes,BPM=D.bpm;                       // note: [bar,pos,len,midi,hand,vel,sound length,tie(1 starts,2 held),id,name]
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
/* ---- the clock: our small slowing in bars 18-19, the pause on the last chord */
function stretch(bar,beat,o){if(o.strict)return 1;return(D.stretch[bar]||[1,1])[beat]}
function lay(bars,o){var t=0,seq=[],q=60/BPM/(o.rate||1);bars.forEach(function(b,i){var a=q*stretch(b,0,o),c=q*stretch(b,1,o);seq.push({b:b,i:i,t:t,a:a,c:c});t+=a+c});
 var T=function(i,p){var s=seq[i];if(!s)return t;return p<=1?s.t+p*s.a:p<=2?s.t+s.a+(p-1)*s.c:T(i+1,p-2)};
 var ev=[];seq.forEach(function(s,i){(byBar[s.b]||[]).forEach(function(n){if(o.hand!=null&&n[4]!==o.hand)return;var held=n[7]===2&&i>0&&seq[i-1].b===s.b-1;
  ev.push({n:n,t0:T(i,n[1]),t1:T(i,n[1]+n[2]),s1:T(i,n[1]+(n[7]===1&&!(seq[i+1]&&seq[i+1].b===s.b+1)?n[2]:n[6])),strike:!held})})});
 return{seq:seq,ev:ev,end:t,T:T}}
window.pbLay=lay;
function cls(sel,c,on){$$(sel).forEach(function(e){e.classList.toggle(c,on)})}
function clear(){$$('.lit').forEach(function(e){e.classList.remove('lit')});$$('.wkey,.bkey').forEach(function(e){e.classList.remove('R','L')});$$('.ph').forEach(function(e){e.style.opacity=0})}
function stopAll(keep){if(!cur)return;var c=cur;cur=null;c.nodes.forEach(function(n){try{n.stop()}catch(e){}});cancelAnimationFrame(c.raf);if(c.btn&&keep!==c.btn){c.btn.classList.remove('on');c.btn.textContent=c.btn.dataset.label}clear();$('#home').textContent=''}
window.pbStop=function(){stopAll()};window.pbCur=function(){return cur};
/* o: {btn,rate,hand,clicks,countin,loop,strict,scope,whole,onbar} */
function play(bars,o){o=o||{};stopAll(o.btn);ensure();var me=cur={nodes:[],raf:0,btn:o.btn,bars:bars,o:o,log:[]};
 if(o.btn){if(!o.btn.dataset.label)o.btn.dataset.label=o.btn.textContent;o.btn.classList.add('on');o.btn.textContent='■ Stop'}
 var L=lay(bars,o);me.L=L;load(L.ev.map(function(e){return e.n[3]})).then(function(){if(cur!==me)return;
  var q=60/BPM/(o.rate||1),t0=ctx.currentTime+.12+(o.countin?2*q:0);me.t0=t0;
  if(o.countin){click(t0-2*q,1,me.nodes);click(t0-q,0,me.nodes)}
  if(o.clicks)L.seq.forEach(function(s){click(t0+s.t,1,me.nodes);click(t0+s.t+s.a,0,me.nodes)});
  if(!o.mute)L.ev.forEach(function(e){if(e.strike){me.log.push([e.n[0],e.n[8]]);voice(e.n[3],t0+e.t0,Math.max(.05,e.s1-e.t0-.01),e.n[5],me.nodes)}});
  var last=-1,lit={};
  (function tick(){if(cur!==me)return;var x=ctx.currentTime-lat()-t0,k=-1;L.seq.forEach(function(s,i){if(x>=s.t)k=i});
   if(x>=L.end){if(o.loop){play(o.full||bars,Object.assign({},o,{countin:false}));return}stopAll();if(o.done)o.done();return}
   if(k!==last&&k>=0){last=k;me.k=k;var s=L.seq[k],P=D.pieceOf[s.b],sc=o.scope||document;cls('.bar.lit','lit',false);$$('.bar[data-b="'+s.b+'"]',sc).forEach(function(e){e.classList.add('lit')});
    cls('.pb','lit',false);cls('.pb[data-p="'+P+'"]','lit',true);if(o.whole){cls('.wp','lit',false);var h=(o.from||0)+k;$$('.wp').forEach(function(e){if(h>=+e.dataset.s&&h<+e.dataset.e){e.classList.add('lit');var wb=$('.whole');if(wb.scrollWidth>wb.clientWidth)wb.scrollLeft=e.offsetLeft+e.offsetWidth/2-wb.clientWidth/2}});$('#home').textContent=(s.b===3&&h>2)?'The runs again!':s.b===20?'Home! The runs come back.':s.b===12?'The hands swap.':s.b===28?'The ending begins.':s.b===32?'Both hands together!':$('#home').textContent;follow(P)}}
   L.ev.forEach(function(e,i){var on=x>=e.t0&&x<e.t1-.02;if(!!lit[i]===on)return;lit[i]=on;$$('[data-h="'+e.n[8]+'"]',o.scope||document).forEach(function(el){el.classList.toggle('lit',on)});
    var key=$('#kb [data-m="'+e.n[3]+'"]');if(key)key.classList.toggle(e.n[4]?'L':'R',on)});
   if(k>=0&&o.scope){var ph=$('.ph',o.scope),r=$('.roll',o.scope);if(ph){var s2=L.seq[k],pos=x<s2.t+s2.a?(x-s2.t)/s2.a:1+(x-s2.t-s2.a)/s2.c,first=ph.dataset.bars.split(',').indexOf(''+s2.b),px=(first*2+pos)*+ph.dataset.u;ph.setAttribute('x1',px);ph.setAttribute('x2',px);ph.style.opacity=1;if(r&&r.scrollWidth>r.clientWidth){var sc2=r.scrollWidth/+ph.dataset.w;r.scrollLeft=px*sc2-r.clientWidth*.4}}}
   me.raf=requestAnimationFrame(tick)})()})}
function rng(a,b){var r=[];for(var i=a;i<=b;i++)r.push(i);return r}
function toggle(b,f){if(cur&&cur.btn===b){stopAll();return}f()}
/* ---- build: scores, bar buttons, rolls */
function build(el,pid,onbar){(typeof pid==='string'?['both']:['wide','narrow']).forEach(function(w){var box=document.createElement('div');box.className=w;(w==='both'?D.joins[pid]:D.lines[pid][w]).forEach(function(ln){var d=document.createElement('div');d.className='sl';d.style.width=ln.w+'%';d.innerHTML=ln.svg;
  ln.bars.forEach(function(b){var x=document.createElement('button');x.className='bar';x.dataset.b=b[0];x.style.left=b[1]+'%';x.style.width=b[2]+'%';x.setAttribute('aria-label','Play from bar '+b[0]);x.innerHTML='<i>'+b[0]+'</i>';x.addEventListener('click',function(){onbar(b[0])});d.appendChild(x)});box.appendChild(d)});el.appendChild(box)})}
function roll(el,bars){var a=0,b=bars.length-1,U=b<=1?60:b>=4?56:54,w=(b+1)*2*U,lo=43,hi=95,H=130,h=H/(hi-lo),nums='',mn=(b-a+1)*60,s='<svg viewBox="0 0 '+w+' '+H+'" preserveAspectRatio="none" style="width:100%" role="img" aria-label="The notes as a picture: high is high, long is long">';
 for(var i=a;i<=b;i++)s+='<line x1="'+(i-a)*2*U+'" x2="'+(i-a)*2*U+'" y1="0" y2="'+H+'" stroke="#e2e1ec"/>',nums+='<i style="left:'+100*(i-a)/(b-a+1)+'%">'+bars[i]+'</i>';
 N.forEach(function(n){var ix=bars.indexOf(n[0]);if(ix<0||(n[7]===2&&ix>0))return;var tie=n[7]===1&&bars[ix+1]===n[0]+1,L=tie?n[2]+.5:n[2],x=(ix*2+n[1])*U;s+='<rect class="n'+(n[4]?' L':'')+'" data-h="'+n[8]+'" '+(tie?'data-tie="1" ':'')+'x="'+(x+1)+'" y="'+(H-(n[3]-lo+1)*h)+'" width="'+(L*U*(n[6]<n[2]?.72:1)-2)+'" height="'+(h*1.5)+'" rx="2"/>'});
 el.innerHTML='<div class="in" style="min-width:'+mn+'px">'+s+'<line class="ph" data-bars="'+bars.join()+'" data-u="'+U+'" data-w="'+w+'" x1="0" x2="0" y1="0" y2="'+H+'"/></svg>'+nums+'</div>'}
$$('.piece').forEach(function(sec){var p=D.pieces[+sec.dataset.p],a=p[0],b=p[1],L=$('.listen',sec),S=$('.slow',sec);
 var go=function(from,btn,rate){play(rng(from,b),{btn:btn,rate:rate,scope:sec});pbEv('arab_listen',{piece_no:+sec.dataset.p+1,slow:rate<1})};
 build($('.score',sec),+sec.dataset.p,function(x){var slow=cur&&cur.btn===S;go(x,slow?S:L,slow?D.slow:1)});roll($('.roll',sec),rng(a,b));
 L.addEventListener('click',function(){toggle(L,function(){go(a,L,1)})});S.addEventListener('click',function(){toggle(S,function(){go(a,S,D.slow)})})});
/* ---- listen first and the whole */
var fol=$('#follow'),shown=-1;function follow(P){if(P===shown)return;shown=P;fol.innerHTML='';build(fol,P,function(b){var i=D.heard.indexOf(b);playWhole(cur&&cur.btn?cur.btn:$('#playWhole'),i)});$('#followT').textContent=(P+1)+' · '+D.titles[P];var k=cur&&cur.L?cur.L.seq[cur.k]:null;if(k)$$('.bar[data-b="'+k.b+'"]',fol).forEach(function(e){e.classList.add('lit')})}
function playWhole(btn,i){play(D.heard.slice(i||0),{btn:btn,whole:true,from:i||0});pbEv('arab_whole',{from:i||0})}
['#listenFirst','#playWhole'].forEach(function(s){var b=$(s);b.addEventListener('click',function(){toggle(b,function(){playWhole(b,0)})})});
follow(0);$$('.wp').forEach(function(w){w.addEventListener('click',function(){playWhole(cur&&cur.o.whole&&cur.btn?cur.btn:$('#playWhole'),+w.dataset.s)})});
$$('.pb').forEach(function(p){p.addEventListener('click',function(){$('#piece'+(+p.dataset.p+1)).scrollIntoView({behavior:'smooth'})})});
/* ---- rhythm grids: eight cells a bar (1 e + a 2 e + a) */
var gt=null;function gstop(){if(gt){gt.nodes.forEach(function(n){try{n.stop()}catch(e){}});cancelAnimationFrame(gt.raf);gt.btn.classList.remove('on');gt.btn.textContent=gt.btn.dataset.label;cls('.gc','lit',false);gt=null}}
$$('.grid').forEach(function(g){var bar=+g.dataset.bar;$$('.gplay',g).forEach(function(b){b.dataset.label=b.textContent;b.addEventListener('click',function(){if(gt&&gt.btn===b){gstop();return}gstop();stopAll();ensure();var me=gt={btn:b,nodes:[],raf:0},rate=+b.dataset.r,q=60/BPM/rate;b.classList.add('on');b.textContent='■ Stop';
 var ns=byBar[bar];load(ns.map(function(n){return n[3]})).then(function(){if(gt!==me)return;var t0=ctx.currentTime+.12+2*q,R=rate<.6?2:4;click(t0-2*q,1,me.nodes);click(t0-q,0,me.nodes);
  for(var r=0;r<R;r++){click(t0+r*2*q,1,me.nodes);click(t0+(r*2+1)*q,0,me.nodes);ns.forEach(function(n){voice(n[3],t0+(r*2+n[1])*q,n[6]*q*.96,n[5],me.nodes)})}
  (function tick(){if(gt!==me)return;var x=(ctx.currentTime-lat()-t0)/q;if(x>=R*2){gstop();return}var c=x<0?-1:Math.floor((x%2)*4);$$('.gc',g).forEach(function(e){e.classList.toggle('lit',+e.dataset.c===c)});me.raf=requestAnimationFrame(tick)})()});pbEv('arab_rhythm',{bar:bar})})})});
var _play=play;play=function(a,b){gstop();_play(a,b)};
/* ---- practice */
var PR=$('#practise'),ph=0,hand=null,rate=.5,loop=false,clicks=true,row=0,STAR={};try{STAR=JSON.parse(localStorage.getItem('pb_arab_stars')||'{}')||{}}catch(e){}
var KB=$('#kb');(function(){var wm=[],i,blk=[1,3,6,8,10];for(i=45;i<=93;i++)if(blk.indexOf(i%12)<0)wm.push(i);var w=100/wm.length,h='';wm.forEach(function(m,j){h+='<div class="wkey" data-m="'+m+'" style="left:'+j*w+'%;width:'+w+'%"><span>'+(m%12===0?'C':'')+'</span></div>'});wm.forEach(function(m,j){if(blk.indexOf((m+1)%12)>=0&&m<93)h+='<div class="bkey" data-m="'+(m+1)+'" style="left:'+((j+.68)*w)+'%;width:'+w*.64+'%"></div>'});KB.innerHTML=h})();
function prange(){return D.phrases[ph]}
function pplay(from){var r=prange(),b=$('#pPlay');play(from?r[0].slice(r[0].indexOf(from)):r[0],{btn:b,rate:rate,hand:hand,loop:loop,full:r[0],clicks:clicks,countin:clicks,strict:true,scope:PR});pbEv('arab_practise',{phrase:r[1],rate:rate,hand:hand==null?'both':hand?'left':'right'})}
function pick(i){stopAll();ph=i;row=0;var r=prange();$$('.ptab').forEach(function(t,j){t.classList.toggle('sel',j===i);var s=STAR[D.phrases[j][1]];t.textContent=D.phrases[j][1]+(s?' ★':'')});$('#pTitle').textContent=r[2];var S=$('#pScore');S.innerHTML='';build(S,r[3],function(b){pplay(b)});roll($('#pRoll'),r[0]);dots()}
function dots(){$$('.dot').forEach(function(d,i){d.classList.toggle('done',i<row);d.textContent=i<row?'✓':''});$('#starmsg').textContent=STAR[prange()[1]]?'★ You have a star for this one.':''}
$$('.ptab').forEach(function(t,i){t.addEventListener('click',function(){pick(i)})});$('#pPlay').addEventListener('click',function(){toggle(this,function(){pplay()})});
function opt(name,f){$$('[data-'+name+']').forEach(function(b){b.addEventListener('click',function(){var was=cur&&cur.btn&&cur.btn.id==='pPlay';$$('[data-'+name+']').forEach(function(x){x.classList.toggle('sel',x===b);x.setAttribute('aria-pressed',x===b)});f(b.dataset[name]);if(was)pplay()})})}
opt('hand',function(v){hand=v==='b'?null:+v});opt('rate',function(v){rate=+v});
function tog(id,f){var b=$(id);b.addEventListener('click',function(){var on=!b.classList.contains('sel');b.classList.toggle('sel',on);b.setAttribute('aria-pressed',on);f(on);if(cur&&cur.btn&&cur.btn.id==='pPlay')pplay()})}
tog('#pLoop',function(v){loop=v});tog('#pClick',function(v){clicks=v});
$$('.dot').forEach(function(d,i){d.addEventListener('click',function(){if(row>=3)return;row++;if(row===3){STAR[prange()[1]]=1;try{localStorage.setItem('pb_arab_stars',JSON.stringify(STAR))}catch(e){}pick(ph);row=3;pbEv('arab_star',{phrase:prange()[1]})}dots()})});
$('#pReset').addEventListener('click',function(){row=0;dots()});pick(0);
$$('.toprac').forEach(function(a){a.addEventListener('click',function(){pick(+a.dataset.p)})});
/* ---- cards */
function card(k){var c=$('#t-'+k);if(!c)return;c.scrollIntoView({behavior:'smooth',block:'center'});c.classList.add('flash');setTimeout(function(){c.classList.remove('flash')},1800);pbEv('arab_term',{term:k})}
$$('[data-t]').forEach(function(e){e.addEventListener('click',function(){card(e.dataset.t)})});
$$('.hear').forEach(function(b){b.addEventListener('click',function(){toggle(b,function(){play(rng(+b.dataset.a,+b.dataset.z),{btn:b})})})});
})();
