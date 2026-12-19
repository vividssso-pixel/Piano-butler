(function(){
/* Clair de lune on THE MODEL (16 Dec 2026). One sound engine for every Listen on the page: the site's piano samples,
   the sustain pedal (notes ring on until the pedal lifts) and the rubato clock (score beat -> seconds, tempo map);
   what sounds lights: the bar on the score with a line that follows the engraving's note columns, the notes in the
   picture, the cells of a rhythm grid, the part on the map. Built from model.js (Mozart), which is not changed. */
var D=JSON.parse(document.getElementById('data').textContent),CARDS=JSON.parse(document.getElementById('cards').textContent),
    CLIPS=JSON.parse(document.getElementById('clips').textContent),PIECE=document.body.getAttribute('data-piece');
var HELD=/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||'');
function ev(n,p){p=p||{};p.piece=PIECE;if(HELD)p.held=true;if(window.pbEv)pbEv(n,p)}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var BPB=D.bpb||3;
function barOf(b){return Math.floor(b/BPB+1e-9)+1}
/* ---------- the clocks: score beat -> seconds ---------- */
function mkClock(pts){pts=pts.slice().sort(function(a,b){return a[0]-b[0]});var spb=60/D.base;
 function sec(b){if(b<=pts[0][0])return pts[0][1]+(b-pts[0][0])*spb;for(var i=1;i<pts.length;i++)if(b<=pts[i][0]){var a=pts[i-1],c=pts[i];return a[1]+(c[1]-a[1])*(b-a[0])/(c[0]-a[0])}var z=pts[pts.length-1];return z[1]+(b-z[0])*spb}
 function beat(t){if(t<=pts[0][1])return pts[0][0]+(t-pts[0][1])/spb;for(var i=1;i<pts.length;i++)if(t<=pts[i][1]){var a=pts[i-1],c=pts[i];return a[0]+(c[0]-a[0])*(t-a[1])/((c[1]-a[1])||1e-9)}var z=pts[pts.length-1];return z[0]+(t-z[1])/spb}
 return{sec:sec,beat:beat}}
var CLK={rubato:mkClock(D.rub),steady:mkClock(D.steady)};
window.PB_CLOCK=CLK;
/* ---------- the pedal: when does a note stop sounding? ---------- */
function pedalEnd(b){for(var i=0;i<D.pedal.length;i++){var p=D.pedal[i];if(b>=p[0]-1e-6&&b<p[1])return p[1]}return null}
var NEXT={};(function(){var by={};D.notes.forEach(function(n,i){(by[n[2]]=by[n[2]]||[]).push(i)});
 Object.keys(by).forEach(function(m){var l=by[m];l.sort(function(a,b){return D.notes[a][0]-D.notes[b][0]});for(var k=0;k<l.length;k++)NEXT[l[k]]=k+1<l.length?D.notes[l[k+1]][0]:1e9})})();
/* a rolled chord (a wavy line before it): its notes start one after another, bottom to top; n[5] = the delay in beats */
function ON(n){return n[0]+(n[5]||0)}
function soundEnd(i,usePedal){var n=D.notes[i],e=n[0]+n[1];if(usePedal!==false){var pe=pedalEnd(e-1e-4);if(pe!==null&&pe>e)e=pe}return Math.min(e,NEXT[i])}
/* ---------- sound ---------- */
var FILES=[];[2,3,4,5,6].forEach(function(o){[['C',0],['Ds',3],['Fs',6],['A',9]].forEach(function(x){FILES.push({n:x[0]+o,m:(o+1)*12+x[1]})})});FILES.push({n:'C7',m:96});
var ctx=null,out=null,bufs={},cur=null;
function near(m){var b=FILES[0];FILES.forEach(function(f){if(Math.abs(f.m-m)<Math.abs(b.m-m))b=f});return b}
function onset(b){var d=b.getChannelData(0),sr=b.sampleRate,w=Math.round(sr*.02),h=Math.round(sr*.002),lim=Math.min(d.length,Math.round(sr*1.2)),env=[],i,j,e,mx=0;
 for(i=0;i+w<=lim;i+=h){e=0;for(j=i;j<i+w;j+=2)e+=d[j]*d[j];e=Math.sqrt(e/(w/2));env.push(e);if(e>mx)mx=e}
 if(!mx)return 0;for(i=0;i<env.length;i++)if(env[i]>=mx*.05)break;return i<=0?0:(i*h+w/2)/sr}
/* the samples fade out after about 2.5 s; a pedalled note in this piece rings longer: continue the tail with
   crossfaded copies of its own 1.4-2.3 s stretch, decaying at the rate measured over that stretch */
function extend(b){var sr=b.sampleRate,a=Math.round(1.4*sr),z=Math.round(2.3*sr),L=Math.round(9*sr),ch=b.numberOfChannels;if(b.length<z+10)return b;
 var nb=ctx.createBuffer(ch,L,sr),seg=z-a,xf=Math.round(.25*sr);
 for(var c=0;c<ch;c++){var d=b.getChannelData(c),o=nb.getChannelData(c),i;for(i=0;i<a+seg;i++)o[i]=d[i];
  var r1=0,r2=0,q=Math.round(.2*sr);for(i=0;i<q;i++){r1+=d[a+i]*d[a+i];r2+=d[z-q+i]*d[z-q+i]}var k=Math.sqrt(r2/(r1||1e-9));if(!(k>0&&k<1))k=.6;
  var pos=z-xf,g=k;while(pos<L){for(i=0;i<seg&&pos+i<L;i++){var v=d[a+i]*g,w=i<xf?i/xf:1;o[pos+i]=o[pos+i]*(1-w)+v*w}pos+=seg-xf;g*=k}}
 return nb}
function ensure(){if(!ctx){var C=window.AudioContext||window.webkitAudioContext;ctx=new C();out=ctx.createGain();out.gain.value=.9;out.connect(ctx.destination)}if(ctx.state==='suspended')ctx.resume();return ctx}
function load(ms){var need={};ms.forEach(function(m){var f=near(m);need[f.n]=f});
 return Promise.all(Object.keys(need).map(function(n){if(bufs[n])return bufs[n];
  return bufs[n]=fetch('../audio/piano/'+n+'.mp3').then(function(r){return r.ok?r.arrayBuffer():Promise.reject()})
   .then(function(ab){return new Promise(function(res,rej){ctx.decodeAudioData(ab,res,rej)})})
   .then(function(b){return{b:extend(b),on:onset(b),m:need[n].m}}).catch(function(){return null})}))}
function voice(m,t,len,vel,nodes){var f=near(m),x=bufs[f.n];Promise.resolve(x).then(function(x){if(!x)return;
 var g=ctx.createGain(),v=.12+.5*vel,rel=.28;len=Math.min(len,x.b.duration-x.on-rel-.05);g.connect(out);g.gain.setValueAtTime(v,t);g.gain.setValueAtTime(v,t+len);g.gain.exponentialRampToValueAtTime(.0008,t+len+rel);
 var s=ctx.createBufferSource();s.buffer=x.b;s.playbackRate.value=Math.pow(2,(m-x.m)/12);s.connect(g);s.start(t,x.on);s.stop(t+len+rel+.02);nodes.push(s)})}
function click(t,strong,nodes){var o=ctx.createOscillator(),g=ctx.createGain();o.frequency.value=strong?1500:1100;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(strong?.09:.05,t+.003);g.gain.exponentialRampToValueAtTime(.0005,t+.05);
 o.connect(g);g.connect(out);o.start(t);o.stop(t+.07);nodes.push(o)}
function lat(){try{return ctx.outputLatency||ctx.baseLatency||0}catch(e){return 0}}
/* ---------- the beat you can see: the box on the score (19 Dec; onepage/beat.js). 9/8, three big beats of three. Slowly the box stands on every small
   beat and the words are 1 to 9; near full speed it stands on the big beats and the words are 1 + a 2 + a 3 + a. */
function SL(rate){return rate<.8}
function beatWords(rate){return(SL(rate)?'1 2 3 4 5 6 7 8 9':'1 + a 2 + a 3 + a').split(' ')}
function cellAt(b){var n=Math.floor(b/3+1e-9),k=Math.max(0,Math.min(8,Math.floor((b-3*n)*3+1e-7)));return{n:n,k:k,b:3*n+k/3}}
function showBeat(S,c,at,now,tag,rate,wait){PBPut(S,wait==null?c.b:wait,!SL(rate),beatWords(rate)[c.k],SL(rate)?!c.k:c.k<3,c.k,now-at,tag+c.n,at,wait!=null)}
/* play score beats [s,e) on a clock ('rubato' or 'steady') at rate r; onTick(beat) every frame with the beat that sounds now.
   opt: {clock, rate, ticks: true = a quiet tick on each big beat, hands: null|0|1} */
function play(s,e,opt,owner,onTick,onEnd){stopAll();ensure();opt=opt||{};var clk=CLK[opt.clock||'rubato'],rate=opt.rate||1,nodes=[],me={owner:owner,nodes:nodes,raf:0,stop:null};cur=me;
 var idx=[];D.notes.forEach(function(n,i){if(n[0]>=s-1e-6&&n[0]<e-1e-6&&(opt.hands==null||n[4]===opt.hands))idx.push(i)});
 if(owner){owner.setAttribute('aria-pressed','true');owner.textContent='■ Stop'}
 load(idx.map(function(i){return D.notes[i][2]})).then(function(){if(cur!==me)return;var t0=ctx.currentTime+.12,s0=clk.sec(s);me.t0=t0;
  function T(b){return t0+(clk.sec(b)-s0)/rate}
  var pe=pedalEnd(e-1e-4),cap=(pe!==null?Math.max(e,pe):e);
  idx.forEach(function(i){var n=D.notes[i],on=ON(n),en=Math.min(soundEnd(i),cap+.0);var len=Math.max(.06,(T(en)-T(on))*.98);
   voice(n[2],T(on),len,n[4]===1?n[3]*.78:n[3],nodes)});
  if(opt.ticks)for(var b=Math.ceil(s-1e-6);b<e-1e-6;b++)click(T(b),b%BPB===0,nodes);
  var total=(clk.sec(e)-s0)/rate;
  function tick(){if(cur!==me)return;var el=(ctx.currentTime-lat()-t0);if(el>=total+.15){var f=onEnd;finish(me);if(f)f();return}
   if(el>=0){var b=clk.beat(s0+el*rate);if(b>=e)b=e-1e-6;onTick(b);if(el<total){me.b=b;var c=cellAt(b);showBeat(opt.strips?opt.strips():[],c,T(Math.max(c.b,s)),t0+el,'b',rate)}}me.raf=requestAnimationFrame(tick)}
  me.raf=requestAnimationFrame(tick)});
 me.stop=function(hard){if(hard!==false)nodes.forEach(function(n){try{n.stop()}catch(e){}});cancelAnimationFrame(me.raf);PBBoxOff();if(owner){owner.setAttribute('aria-pressed','false');owner.textContent=owner.getAttribute('data-l')}};
 return me}
/* the end of a Listen: the light stops, but notes still under the pedal ring out (they were scheduled to stop) */
function finish(me){if(cur!==me)return;cur=null;me.stop(false);if(me.clear)me.clear()}
function stopAll(){if(cur){var c=cur;cur=null;c.stop();if(c.clear)c.clear()}if(au&&!au.paused){au.pause()}}
window.PB_PLAY=play;window.PB_STOP=stopAll;window.PB_NOW=function(){return ctx?(ctx.currentTime-lat())*1000:0};   /* the audio clock (ms), for the checks */
/* ---------- the score strips: light the sounding bar, the line follows the note columns ---------- */
function lightRows(rows,exs,b){var hit=false,lit=null;rows.forEach(function(row,i){var x=exs[i];if(!x)return;var lt=x.querySelector('.lt'),ph=x.querySelector('.ph'),on=null;
  row.bars.forEach(function(br){if(b>=br[0]-1e-6&&b<br[1])on=br});
  if(on&&!hit){hit=true;var w=row.w,an=on[5],px=an[0][1];lt.style.display='block';lt.style.left=(on[2]/w*100)+'%';lt.style.width=((on[3]-on[2])/w*100)+'%';
   for(var k=1;k<an.length;k++){if(b<=an[k][0]){var a=an[k-1],c=an[k];px=a[1]+(c[1]-a[1])*(b-a[0])/((c[0]-a[0])||1);break}px=an[k][1]}
   ph.style.display='block';ph.style.left=(px/w*100)+'%';if(row.ys){ph.style.top=row.ys[0]+'%';ph.style.bottom=row.ys[1]+'%'}x.setAttribute('data-lit','1');lit=x}
  else{lt.style.display='none';ph.style.display='none';x.removeAttribute('data-lit')}});return lit}
function clearRows(exs){exs.forEach(function(x){x.querySelector('.lt').style.display='none';x.querySelector('.ph').style.display='none';x.removeAttribute('data-lit')})}
function tapBeat(row){return row.bars[0][0]}   /* a tap plays from the start of that bar (as the Mozart model) */
/* ---------- the pieces ---------- */
var TP=PBTempo({key:PIECE,full:D.base,slow:Math.round(D.base*D.slow),min:D.tmin,max:D.tmax,change:function(v){if(cur&&cur.again)cur.again(cur.b==null?cur.from:cur.b);ev('tempo_set',{bpm:v})}});
function drawRoll(svg,p){var W=640,H=150,ns=D.notes.filter(function(n){return n[0]>=p.s&&n[0]<p.e}),lo=127,hi=0;ns.forEach(function(n){lo=Math.min(lo,n[2]);hi=Math.max(hi,n[2])});
 lo-=2;hi+=2;var span=p.e-p.s,h='';for(var b=Math.ceil(p.s);b<p.e;b++){var x=(b-p.s)/span*(W-20)+10;var bar=(b%BPB===0);h+='<line x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="6" y2="'+(H-6)+'" stroke="'+(bar?'#c9c8dc':'#eeedf4')+'" stroke-width="'+(bar?1.2:1)+'"/>'}
 ns.forEach(function(n){var x=(ON(n)-p.s)/span*(W-20)+10,w=Math.max(3,Math.min(n[1]-(n[5]||0),p.e-ON(n))/span*(W-20)-1.5),y=H-8-(n[2]-lo)/(hi-lo)*(H-16);
  h+='<rect class="nt" data-b="'+ON(n)+'" data-d="'+(n[1]-(n[5]||0))+'" x="'+x.toFixed(1)+'" y="'+(y-3.5).toFixed(1)+'" width="'+w.toFixed(1)+'" height="7" rx="2" fill="'+(n[4]?'#26296b':'#e4572e')+'" opacity=".55"/>'});
 h+='<line class="rph" x1="10" x2="10" y1="2" y2="'+(H-2)+'" stroke="#e4572e" stroke-width="2.5" opacity="0"/>';svg.innerHTML=h;
 return{rects:$$('.nt',svg),ph:svg.querySelector('.rph'),W:W,span:span}}
D.pieces.forEach(function(p){var el=document.getElementById(p.id);if(!el)return;var svg=el.querySelector('.roll'),r=drawRoll(svg,p),btn=el.querySelector('.play'),slow=el.querySelector('.slow');
 var exs=$$('.ex',el);
 function clear(){lastLit=null;clearRows(exs);r.ph.setAttribute('opacity','0');r.rects.forEach(function(x){x.setAttribute('opacity','.55')})}
 var lastLit=null;function light(b){var lx=lightRows(p.rows,exs,b);if(lx&&lx!==lastLit){lastLit=lx;var rr=lx.getBoundingClientRect();if(rr.top<70||rr.bottom>innerHeight-10)lx.scrollIntoView({behavior:RM?'auto':'smooth',block:rr.height>innerHeight*.6?'start':'center'})}
  var x=(b-p.s)/r.span*(r.W-20)+10;var rw=svg.parentNode;if(rw.scrollWidth>rw.clientWidth+1){var sx=x/r.W*rw.scrollWidth-rw.clientWidth*0.35;if(Math.abs(rw.scrollLeft-sx)>rw.clientWidth*0.3)rw.scrollLeft=Math.max(0,sx)}r.ph.setAttribute('x1',x.toFixed(1));r.ph.setAttribute('x2',x.toFixed(1));r.ph.setAttribute('opacity','1');
  r.rects.forEach(function(rc){var s=+rc.getAttribute('data-b'),d=+rc.getAttribute('data-d');rc.setAttribute('opacity',b>=s&&b<s+d?'1':(b>=s+d?'.3':'.55'))});el.setAttribute('data-beat',b.toFixed(3))}
 var strip=[PBStrip(el.querySelector('.exs'))];strip[0].rows=p.rows;
 function go(from){var my=slow.getAttribute('aria-pressed')==='true',rate=my?TP.get()/D.base:1;var c=play(from,p.e,{clock:'rubato',rate:rate,strips:function(){return strip}},btn,light,null);c.again=my?go:null;c.clear=clear;c.from=from;c.rate=rate;return rate}
 btn.addEventListener('click',function(){if(cur&&cur.owner===btn){stopAll();return}var rate=go(p.s);ev('model_piece_play',{part:p.id,slow:rate<1})});
 exs.forEach(function(x,i){x.addEventListener('click',function(e){var b=tapBeat(p.rows[i]);go(b);ev('model_piece_jump',{part:p.id,bar:barOf(b)})})});
 slow.addEventListener('click',function(){var on=slow.getAttribute('aria-pressed')!=='true';slow.setAttribute('aria-pressed',on?'true':'false');TP.paint();
  if(cur&&cur.owner===btn){stopAll();btn.click()}});
 });
/* ---------- the rhythm layer: a grid that plays in time, at three speeds ---------- */
D.rhythm.forEach(function(R){var el=document.getElementById(R.id);if(!el)return;var svg=el.querySelector('.grid'),btn=el.querySelector('.play'),exs=$$('.ex',el),cnt=el.querySelector('.cnt');
 var C=R.cells,nb=Math.round((R.e-R.s)),cw=Math.max(18,Math.min(44,620/(nb*C))),W=nb*C*cw+20,H=D.count?156:132,lane={0:[30,40],1:[78,40]};
 svg.setAttribute('viewBox','0 0 '+W+' '+H);svg.style.maxWidth=Math.round(W*1.15)+'px';svg.parentNode.style.setProperty('--c',W);
 var h='',cells=[];for(var k=0;k<nb*C;k++){var x=10+k*cw,big=k%C===0,bar=k%(C*BPB)===0;
  h+='<rect class="cl" data-k="'+k+'" x="'+(x+.5)+'" y="24" width="'+(cw-1)+'" height="100" fill="'+(Math.floor(k/C)%2?'#f6f5fb':'#fff')+'"/>';
  var q=C===6&&k%2===0;h+='<line x1="'+x+'" x2="'+x+'" y1="'+(bar?4:big?18:24)+'" y2="124" stroke="'+(bar?'#26296b':big?'#9a9bbd':q?'#c9c8dc':'#eeedf4')+'" stroke-width="'+(bar?2:big?1.4:1)+'"/>';
  if(big)h+='<text x="'+(x+4)+'" y="16" font-size="12" font-weight="700" fill="#26296b" font-family="Inter,system-ui,sans-serif">'+(bar?'bar '+(barOf(R.s+k/C))+' · ':'')+'beat '+((Math.floor(k/C)+Math.round(R.s))%BPB+1)+'</text>'}
 h+='<line x1="'+(10+nb*C*cw)+'" x2="'+(10+nb*C*cw)+'" y1="4" y2="124" stroke="#26296b" stroke-width="2"/>';
 var ns=D.notes.filter(function(n){return n[0]>=R.s-1e-6&&n[0]<R.e-1e-6}),blocks=[];
 /* one block per onset and hand (a chord is one block); its length to the note's written end (a tie makes it long) */
 /* the right hand's top note and the left hand's lowest note at each onset: the tune and the bass, not the inner voices */
 var seen={};ns.forEach(function(n){var k=n[0].toFixed(3)+'_'+n[4];var L=Math.min(n[1],R.e-n[0]),o=seen[k];if(o){if(n[4]===0?n[2]>o.m:n[2]<o.m){o.m=n[2];o.l=L}return}seen[k]={b:n[0],l:L,h:n[4],m:n[2]};blocks.push(seen[k])});
 blocks.forEach(function(o,i){var x=10+(o.b-R.s)*C*cw+1.5,w=Math.max(6,o.l*C*cw-3),y=lane[o.h][0];
  h+='<rect class="bk" data-b="'+o.b+'" data-l="'+o.l+'" x="'+x.toFixed(1)+'" y="'+y+'" width="'+w.toFixed(1)+'" height="'+(lane[o.h][1]-6)+'" rx="5" fill="'+(o.h?'#26296b':'#e4572e')+'" opacity=".5"/>'});
 h+='<rect class="gph" x="10" y="20" width="'+cw+'" height="106" fill="none" stroke="#e4572e" stroke-width="3" rx="4" opacity="0"/>';
 /* the count line: one word under each cell, lit in time */
 /* the count words: slowly every small beat (1-9), at speed the big beats (1 + a); swapped when the speed changes */
 function wordsFor(m){var set=D.count&&D.count[m==='slow'?'slow':'fast'],cw0=set&&set[R.id],w=[];if(cw0)for(var k2=0;k2<nb*C;k2++)w.push(cw0[k2%cw0.length]);return w}
 var words=wordsFor('steady');
 words.forEach(function(wd,k){h+='<text class="cw" data-k="'+k+'" x="'+(10+k*cw+cw/2)+'" y="148" text-anchor="middle" font-size="'+(k%C===0?15:13)+'" font-weight="'+(k%C===0?800:600)+'" fill="'+(k%C===0?'#26296b':'#8d8fb3')+'" font-family="Inter,system-ui,sans-serif">'+esc(wd)+'</text>'});
 svg.innerHTML=h;var gph=svg.querySelector('.gph'),bks=$$('.bk',svg);
 var spans=$$('text.cw',svg);spans.forEach(function(t){t.setAttribute('data-f',t.getAttribute('fill'))});
 function clear(){gph.setAttribute('opacity','0');bks.forEach(function(b){b.setAttribute('opacity','.5')});spans.forEach(function(s){s.classList.remove('on');s.setAttribute('fill',s.getAttribute('data-f'))});clearRows(exs);el.removeAttribute('data-cell')}
 function light(b){var k=Math.max(0,Math.min(nb*C-1,Math.floor((b-R.s)*C+1e-6)));gph.setAttribute('x',10+k*cw);gph.setAttribute('opacity','1');var gw=svg.parentNode;if(gw.scrollWidth>gw.clientWidth+1){var gx=(10+k*cw)/W*gw.scrollWidth-gw.clientWidth*.35;if(Math.abs(gw.scrollLeft-gx)>gw.clientWidth*.3)gw.scrollLeft=Math.max(0,gx)}el.setAttribute('data-cell',k);el.setAttribute('data-beat',b.toFixed(3));
  bks.forEach(function(r){var s=+r.getAttribute('data-b'),l=+r.getAttribute('data-l');r.setAttribute('opacity',b>=s&&b<s+l?'1':(b>=s+l?'.3':'.5'))});
  spans.forEach(function(s,i){var on=i===k;s.classList.toggle('on',on);s.setAttribute('fill',on?'#e4572e':s.getAttribute('data-f'))});lightRows(R.rows,exs,b)}
 var mode='steady';function setWords(){var w=wordsFor(mode);spans.forEach(function(t,i){t.textContent=w[i]||'';var big=i%C===0;t.setAttribute('data-f',big?'#26296b':'#8d8fb3');if(!t.classList.contains('on'))t.setAttribute('fill',t.getAttribute('data-f'))})}
 $$('.spd button',el).forEach(function(sb){sb.addEventListener('click',function(){mode=sb.getAttribute('data-v');setWords();$$('.spd button',el).forEach(function(o){o.setAttribute('aria-pressed',o===sb?'true':'false')});
  if(cur&&cur.owner===btn){stopAll();start()}})});
 var strip=[PBStrip(el.querySelector('.exs'))];strip[0].rows=R.rows;
 function start(from){var o=mode==='slow'?{clock:'steady',rate:TP.get()/D.base,ticks:true}:mode==='steady'?{clock:'steady',rate:1,ticks:true}:{clock:'rubato',rate:1,ticks:true};
  o.strips=function(){return strip};var c=play(typeof from==='number'?from:R.s,R.e,o,btn,light,null);c.clear=clear;c.from=typeof from==='number'?from:R.s;c.again=mode==='slow'?start:null;c.mode=mode;ev('model_rhythm_play',{part:R.id,mode:mode})}
 btn.addEventListener('click',function(){if(cur&&cur.owner===btn){stopAll();return}start()});
 exs.forEach(function(x,i){x.addEventListener('click',function(e){start(tapBeat(R.rows[i]))})});
 svg.addEventListener('click',function(e){var r=svg.getBoundingClientRect(),xx=(e.clientX-r.left)/r.width*W,k=Math.floor((xx-10)/cw);if(k<0||k>=nb*C)return;start(R.s+Math.floor(k/C))});
});
/* ---------- the Practice switch opens the piece you are reading ---------- */
(function(){var a=document.querySelector('.modes a[href$="-practice.html"]');if(!a)return;var base=a.getAttribute('href');
 function upd(){var best=null;D.pieces.forEach(function(p){var el=document.getElementById(p.id);if(!el)return;var r=el.getBoundingClientRect();if(r.top<innerHeight*.5)best=p.id});a.setAttribute('href',base+(best?'#'+best:''))}
 addEventListener('scroll',upd,{passive:true});addEventListener('hashchange',upd);upd()})();
/* ---------- the whole piece: the one map at the top (19 Dec) ---------- */
function mlight(b){var pn=0;D.pieces.forEach(function(p,i){if(b>=p.s&&b<p.e)pn=i});var S=PBWhole.partName(b),home=/^A:/.test(S)&&b>42;
 PBWhole.light(b,(home?'Home! ':'')+S+' · '+(pn+1)+'. '+D.pieces[pn].t+' · bar '+barOf(b),pn)}
function mplay(x,z,b){var c=play(x,z,{clock:'rubato',strips:PBWhole.strips},b,mlight,null);c.clear=PBWhole.clear;c.from=x}
PBWhole.init({owner:function(){return cur&&cur.owner},stop:stopAll,piece:function(i){return D.pieces[i]},play:function(x,b){mplay(x,D.end,b);ev('model_whole_play',{from:x,at:b.id})},part:function(s,e,b){mplay(s,e,b);ev('model_part_play',{from:s,to:e})}});
window.PB_CUR=function(){return cur};
/* ---------- Listen first: the storybook clips ---------- */
var go=document.getElementById('go'),capEl=document.getElementById('cap'),who=document.getElementById('who'),txt=document.getElementById('txt'),pb=capEl?capEl.querySelector('.prog i'):null,
    parts=$$('#parts button'),au=new Audio(),ci=-1;au.preload='none';
function barsLabel(s,e){var a=barOf(s),z=barOf(e-0.001);return a===z?'bar '+a:'bars '+a+'-'+z}
function setUI(){var on=!au.paused;go.setAttribute('aria-pressed',on?'true':'false');go.textContent=on?'■ Pause':'▶ Listen first ('+go.getAttribute('data-d')+')';
 parts.forEach(function(b,i){b.setAttribute('aria-current',i===ci?'true':'false')});capEl.classList.toggle('on',on||ci>=0&&au.currentTime>0)}
if(go){go.setAttribute('data-d',(go.textContent.match(/\(([^)]+)\)/)||[0,''])[1]);
 function playPart(i){if(cur)stopAll();ci=i;au.src='media/'+PIECE+'/model/'+CLIPS[i].f;au.play();ev('analysis_play',{clip:i+1})}
 go.addEventListener('click',function(){if(cur)stopAll();if(!au.paused){au.pause();return}if(ci<0)playPart(0);else au.play()});
 parts.forEach(function(b,i){b.addEventListener('click',function(){playPart(i)})});
 au.addEventListener('timeupdate',function(){if(ci<0)return;var t=au.currentTime,L=CLIPS[ci].l,ln=null;for(var i=0;i<L.length;i++)if(t>=L[i].t0&&t<L[i].t1){ln=L[i];break}
  if(pb)pb.style.width=(t/(au.duration||1)*100)+'%';if(!ln)return;
  if(ln.who==='M'){who.textContent='♪ Listen';txt.textContent=(ln.cap?ln.cap+' ':'')+barsLabel(ln.s,ln.e).charAt(0).toUpperCase()+barsLabel(ln.s,ln.e).slice(1)+'.';capEl.classList.remove('c')}
  else{who.textContent=ln.who==='P'?'Clara':'The Butler';txt.textContent=ln.text;capEl.classList.toggle('c',ln.who==='P')}});
 au.addEventListener('ended',function(){if(ci<CLIPS.length-1)playPart(ci+1);else{ev('analysis_done',{});ci=-1;setUI()}});
 au.addEventListener('play',setUI);au.addEventListener('pause',setUI)}
/* ---------- cards ---------- */
var sh=document.getElementById('sh'),shc=document.getElementById('shc'),last=null;
function openCard(k){var c=CARDS[k];if(!c)return;last=document.activeElement;
 var h='<h3 id="shh">'+esc(c.name)+'</h3><p class="kid">'+esc(c.kid)+'</p>';
 if(c.where)h+='<p><b>In this piece:</b> '+esc(c.where)+'</p>';
 h+='<div class="snd">';if(c.bars)h+='<button type="button" class="play" data-l="▶ Hear it in the piece" aria-pressed="false" data-bs="'+c.bars[0]+'" data-be="'+c.bars[1]+'">▶ Hear it in the piece</button>';h+='</div>';
 var more='';if(c.kid!==c.what)more+='<p>'+esc(c.what)+'</p>';if(c.other)more+='<p>Also called: '+esc(c.other)+'</p>';
 more+='<p class="nt">Source: '+esc(c.src)+'</p>';h+='<details class="more"><summary>More detail</summary><div>'+more+'</div></details>';
 shc.innerHTML=h;sh.classList.add('on');document.getElementById('shx').focus();ev('analysis_card',{term:k});
 $$('.play',shc).forEach(function(b){b.addEventListener('click',function(){if(cur&&cur.owner===b){stopAll();return}
  var s=+b.getAttribute('data-bs'),e=+b.getAttribute('data-be');var c2=play(s,e,{clock:'rubato'},b,function(x){b.setAttribute('data-beat',x.toFixed(3))},null);c2.clear=function(){}})})}
function closeCard(){if(cur&&shc.contains(cur.owner))stopAll();sh.classList.remove('on');if(last&&last.focus)last.focus()}
document.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('[data-t]');if(t&&!sh.contains(t)){e.preventDefault();openCard(t.getAttribute('data-t'))}});
document.getElementById('shx').addEventListener('click',closeCard);sh.addEventListener('click',function(e){if(e.target===sh)closeCard()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&sh.classList.contains('on'))closeCard()});
})();
