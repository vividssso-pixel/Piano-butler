(function(){
/* THE MODEL piece analysis (16 Dec 2026): one sound engine (the site's piano samples) for every Listen on the page;
   what sounds lights: the bars on the score excerpt, the notes in the picture, the part on the map. */
var D=JSON.parse(document.getElementById('data').textContent),CARDS=JSON.parse(document.getElementById('cards').textContent),
    CLIPS=JSON.parse(document.getElementById('clips').textContent),PIECE=document.body.getAttribute('data-piece');
var HELD=/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||'');
function ev(n,p){p=p||{};p.piece=PIECE;if(HELD)p.held=true;if(window.pbEv)pbEv(n,p)}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function barOf(b){return b<1?0:Math.floor((b-1)/2)+1}
function barsLabel(s,e){var a=barOf(s),z=barOf(e-0.001);return a===z?(a===0?'the upbeat':'bar '+a):(a===0?'the upbeat to bar '+z:'bars '+a+'-'+z)}
/* ---------- sound ---------- */
var FILES=[];[2,3,4,5,6].forEach(function(o){[['C',0],['Ds',3],['Fs',6],['A',9]].forEach(function(x){FILES.push({n:x[0]+o,m:(o+1)*12+x[1]})})});FILES.push({n:'C7',m:96});
var ctx=null,out=null,bufs={},cur=null;
function near(m){var b=FILES[0];FILES.forEach(function(f){if(Math.abs(f.m-m)<Math.abs(b.m-m))b=f});return b}
function onset(b){var d=b.getChannelData(0),sr=b.sampleRate,w=Math.round(sr*.02),h=Math.round(sr*.002),lim=Math.min(d.length,Math.round(sr*1.2)),env=[],i,j,e,mx=0;
 for(i=0;i+w<=lim;i+=h){e=0;for(j=i;j<i+w;j+=2)e+=d[j]*d[j];e=Math.sqrt(e/(w/2));env.push(e);if(e>mx)mx=e}
 if(!mx)return 0;for(i=0;i<env.length;i++)if(env[i]>=mx*.05)break;return i<=0?0:(i*h+w/2)/sr}
function ensure(){if(!ctx){var C=window.AudioContext||window.webkitAudioContext;ctx=new C();out=ctx.createGain();out.gain.value=.9;out.connect(ctx.destination)}if(ctx.state==='suspended')ctx.resume();return ctx}
function load(ms){var need={};ms.forEach(function(m){var f=near(m);need[f.n]=f});
 return Promise.all(Object.keys(need).map(function(n){if(bufs[n])return bufs[n];
  return bufs[n]=fetch('../audio/piano/'+n+'.mp3').then(function(r){return r.ok?r.arrayBuffer():Promise.reject()})
   .then(function(ab){return new Promise(function(res,rej){ctx.decodeAudioData(ab,res,rej)})})
   .then(function(b){return{b:b,on:onset(b),m:need[n].m}}).catch(function(){return null})}))}
function voice(m,t,len,vel,nodes){var f=near(m),x=bufs[f.n];Promise.resolve(x).then(function(x){if(!x)return;
 var g=ctx.createGain(),v=.12+.5*vel;g.connect(out);g.gain.setValueAtTime(v,t);g.gain.setValueAtTime(v,t+len);g.gain.exponentialRampToValueAtTime(.0008,t+len+.22);
 var s=ctx.createBufferSource();s.buffer=x.b;s.playbackRate.value=Math.pow(2,(m-x.m)/12);s.connect(g);s.start(t,x.on);s.stop(t+len+.25);nodes.push(s)})}
/* segs: [[s,e],...] in score beats, played one after another; rate 1 or D.slow */
/* holds (16 Dec): a pause sign lasts longer than its beat. W: score beat -> played beat; Wi: back. */
function W(b){var x=b;(D.holds||[]).forEach(function(h){x+=h[1]*Math.max(0,Math.min(1,b-h[0]))});return x}
function Wi(x){var hs=(D.holds||[]).slice().sort(function(a,c){return a[0]-c[0]}),off=0;for(var i=0;i<hs.length;i++){var h=hs[i],s0=h[0]+off;if(x<=s0)break;if(x<s0+1+h[1])return h[0]+(x-s0)/(1+h[1]);off+=h[1]}return x-off}
function lat(){try{return ctx.outputLatency||ctx.baseLatency||0}catch(e){return 0}}
function play(segs,rate,owner,onTick,onEnd){stopAll();ensure();var spb=60/D.tempo/rate,nodes=[],me={owner:owner,nodes:nodes,raf:0,stop:null};cur=me;
 var ns=[];segs.forEach(function(sg){D.notes.forEach(function(n){if(n[0]>=sg[0]&&n[0]<sg[1])ns.push(n[2])})});
 owner.setAttribute('aria-pressed','true');owner.textContent='■ Stop';
 load(ns).then(function(){if(cur!==me)return;var t0=ctx.currentTime+.12,acc=0,map=[];
  segs.forEach(function(sg){map.push([acc,sg[0],sg[1]]);D.notes.forEach(function(n){if(n[0]>=sg[0]&&n[0]<sg[1]){var len=Math.max(.06,(W(n[0]+n[1])-W(n[0]))*spb*.96);
   voice(n[2],t0+(acc+W(n[0])-W(sg[0]))*spb,len,n[4]===1?n[3]*.78:n[3],nodes)}});acc+=W(sg[1])-W(sg[0])});
  var total=acc;
  function tick(){if(cur!==me)return;var el=(ctx.currentTime-lat()-t0)/spb;if(el>=total+.2){var f=onEnd;stopAll();if(f)f();return}
   var b=null;for(var i=map.length-1;i>=0;i--){if(el>=map[i][0]){b=Wi(W(map[i][1])+(el-map[i][0]));if(b>map[i][2])b=map[i][2];break}}
   if(b!==null&&el>=0)onTick(b,i);me.raf=requestAnimationFrame(tick)}
  me.raf=requestAnimationFrame(tick)});
 me.stop=function(){nodes.forEach(function(n){try{n.stop()}catch(e){}});cancelAnimationFrame(me.raf);owner.setAttribute('aria-pressed','false');owner.textContent=owner.getAttribute('data-l')};
 return me}
function stopAll(){if(cur){var c=cur;cur=null;c.stop();if(c.clear)c.clear()}if(au&&!au.paused){au.pause()}}
/* ---------- the pieces ---------- */
var NOTEH={};
function drawRoll(svg,p){var W=640,H=150,ns=D.notes.filter(function(n){return n[0]>=p.s&&n[0]<p.e}),lo=127,hi=0;ns.forEach(function(n){lo=Math.min(lo,n[2]);hi=Math.max(hi,n[2])});
 lo-=2;hi+=2;var span=p.e-p.s,h='';for(var b=Math.ceil(p.s);b<p.e;b++){var x=(b-p.s)/span*(W-20)+10;var bar=(b>=1&&(b-1)%2===0);h+='<line x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="6" y2="'+(H-6)+'" stroke="'+(bar?'#c9c8dc':'#eeedf4')+'" stroke-width="'+(bar?1.2:1)+'"/>'}
 ns.forEach(function(n,i){var x=(n[0]-p.s)/span*(W-20)+10,w=Math.max(3,n[1]/span*(W-20)-1.5),y=H-8-(n[2]-lo)/(hi-lo)*(H-16);
  h+='<rect class="nt" data-b="'+n[0]+'" data-d="'+n[1]+'" x="'+x.toFixed(1)+'" y="'+(y-3.5).toFixed(1)+'" width="'+w.toFixed(1)+'" height="7" rx="2" fill="'+(n[4]?'#26296b':'#e4572e')+'" opacity=".55"/>'});
 h+='<line class="rph" x1="10" x2="10" y1="2" y2="'+(H-2)+'" stroke="#e4572e" stroke-width="2.5" opacity="0"/>';svg.innerHTML=h;
 return{rects:$$('.nt',svg),ph:svg.querySelector('.rph'),W:W,span:span}}
D.pieces.forEach(function(p){var el=document.getElementById(p.id);if(!el)return;var svg=el.querySelector('.roll'),r=drawRoll(svg,p),btn=el.querySelector('.play'),slow=el.querySelector('.slow');
 var exs=$$('.ex',el);
 function clear(){exs.forEach(function(x){x.querySelector('.lt').style.display='none';x.querySelector('.ph').style.display='none'});r.ph.setAttribute('opacity','0');r.rects.forEach(function(x){x.setAttribute('opacity','.55')})}
 function light(b){if(b>=p.e)b=p.e-1e-6;var hit=false;p.rows.forEach(function(row,i){var x=exs[i],lt=x.querySelector('.lt'),ph=x.querySelector('.ph'),on=null;
   row.bars.forEach(function(br){if(b>=br[0]&&b<br[1])on=br});
   if(on&&!hit){hit=true;var w=row.w;lt.style.display='block';lt.style.left=(on[2]/w*100)+'%';lt.style.width=((on[3]-on[2])/w*100)+'%';
    var f=(b-on[0])/(on[1]-on[0]),px=on[2]+14+(on[3]-on[2]-20)*f;ph.style.display='block';ph.style.left=(px/w*100)+'%'}
   else{lt.style.display='none';ph.style.display='none'}});
  var x=(b-p.s)/r.span*(r.W-20)+10;var rw=svg.parentNode;if(rw.scrollWidth>rw.clientWidth+1){var sx=x/r.W*rw.scrollWidth-rw.clientWidth*0.35;if(Math.abs(rw.scrollLeft-sx)>rw.clientWidth*0.3)rw.scrollLeft=Math.max(0,sx)}r.ph.setAttribute('x1',x.toFixed(1));r.ph.setAttribute('x2',x.toFixed(1));r.ph.setAttribute('opacity','1');
  r.rects.forEach(function(rc){var s=+rc.getAttribute('data-b'),d=+rc.getAttribute('data-d');rc.setAttribute('opacity',b>=s&&b<s+d?'1':(b>=s+d?'.3':'.55'))})}
 function go(from){var rate=slow.getAttribute('aria-pressed')==='true'?D.slow:1;var c=play([[from,p.e]],rate,btn,light,null);c.clear=clear;return rate}
 btn.addEventListener('click',function(){if(cur&&cur.owner===btn){stopAll();return}
  var rate=go(p.s);ev('model_piece_play',{part:p.id,slow:rate<1})});
 /* tap a bar on the score: play from that bar at once, also while playing (her 14:21; Director's note 15:03) */
 exs.forEach(function(x,i){x.addEventListener('click',function(e){var row=p.rows[i],r=x.getBoundingClientRect(),px=(e.clientX-r.left)/r.width*row.w,b=row.bars[0][0];
  row.bars.forEach(function(br){if(px>=br[2]-14)b=br[0]});go(b);ev('model_piece_jump',{part:p.id,bar:barOf(b)})})});
 slow.addEventListener('click',function(){var on=slow.getAttribute('aria-pressed')!=='true';slow.setAttribute('aria-pressed',on?'true':'false');slow.textContent=on?'Slow ✓':'Slow';
  if(cur&&cur.owner===btn){stopAll();btn.click()}});
 });
/* ---------- the Practice switch opens the piece you are reading (16 Dec) ---------- */
(function(){var a=document.querySelector('.modes a[href$="-practice.html"]');if(!a)return;var base=a.getAttribute('href');
 function upd(){var best=null;D.pieces.forEach(function(p){var el=document.getElementById(p.id);if(!el)return;var r=el.getBoundingClientRect();if(r.top<innerHeight*.5)best=p.id});a.setAttribute('href',base+(best?'#'+best:''))}
 addEventListener('scroll',upd,{passive:true});addEventListener('hashchange',upd);upd()})();
/* ---------- the whole piece ---------- */
var wb=document.getElementById('wplay'),map=document.getElementById('map'),now=document.getElementById('now');
if(wb&&map){var mph=map.querySelector('.ph'),secB=$$('.mrow.sec button',map),pcB=$$('.mrow.pcs button',map);
 function mclear(){lastSec=-1;mph.style.display='none';secB.concat(pcB).forEach(function(b){b.classList.remove('on')});now.textContent=''}
 var lastSec=-1;
 function mlight(b,seg){var x=seg===0?b:b+(D.repeat[1]-D.repeat[0]);mph.style.display='block';mph.style.left=(x/D.pend*100)+'%';var si=-1,pname='',pn=0;
  secB.forEach(function(el,i){var on=x>=+el.getAttribute('data-s')&&x<+el.getAttribute('data-e');el.classList.toggle('on',on);if(on)si=i});
  pcB.forEach(function(el){var on=x>=+el.getAttribute('data-s')&&x<+el.getAttribute('data-e');el.classList.toggle('on',on);if(on){pn=+el.getAttribute('data-i')+1;pname=D.pieces[pn-1].t}});
  var S=si>=0?D.sections[si]:null,home=S&&S.l==='A'&&si>1&&D.sections[si-1].l!=='A';
  now.textContent=(home?'Home! ':'')+'Now: '+(S?S.l+': '+S.n:'')+' · '+pn+'. '+pname+' · '+(barOf(b)===0?'upbeat':'bar '+barOf(b));lastSec=si}
 /* heard time x (the repeat unfolded) -> the segments still to play; seg index 0 = first time through, so mlight's offsets hold */
 function wholeFrom(x){var RL=D.repeat[1]-D.repeat[0];if(x<RL)return[[x,D.repeat[1]],[D.repeat[0],D.repeat[1]],[D.repeat[1],D.end]];
  if(x<2*RL)return[[D.repeat[1],D.repeat[1]],[x-RL,D.repeat[1]],[D.repeat[1],D.end]];return[[D.repeat[1],D.repeat[1]],[D.repeat[1],D.repeat[1]],[x-RL,D.end]]}
 function wplay(x){var c=play(wholeFrom(x),1,wb,mlight,null);c.clear=mclear}
 wb.addEventListener('click',function(){if(cur&&cur.owner===wb){stopAll();return}wplay(0);ev('model_whole_play',{})});
 $$('.mrow button',map).forEach(function(b){b.addEventListener('click',function(){
  if(cur&&cur.owner===wb){wplay(+b.getAttribute('data-s'));ev('model_whole_jump',{part:b.getAttribute('data-go')});return}
  var t=document.getElementById(b.getAttribute('data-go'));if(t){t.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'});ev('model_map_go',{part:b.getAttribute('data-go')})}})})}
/* the compact map at the top (Director's note 15:03): a box goes to its piece */
$$('#tmap button').forEach(function(b){b.addEventListener('click',function(){var t=document.getElementById(b.getAttribute('data-go'));if(t){t.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'});ev('model_topmap_go',{part:b.getAttribute('data-go')})}})});
/* ---------- Listen first: the storybook clips ---------- */
var go=document.getElementById('go'),capEl=document.getElementById('cap'),who=document.getElementById('who'),txt=document.getElementById('txt'),pb=capEl?capEl.querySelector('.prog i'):null,
    parts=$$('#parts button'),au=new Audio(),ci=-1;au.preload='none';
function setUI(){var on=!au.paused;go.setAttribute('aria-pressed',on?'true':'false');go.textContent=on?'■ Pause':'▶ Listen first ('+go.getAttribute('data-d')+')';
 parts.forEach(function(b,i){b.setAttribute('aria-current',i===ci?'true':'false')});capEl.classList.toggle('on',on||ci>=0&&au.currentTime>0)}
if(go){go.setAttribute('data-d',(go.textContent.match(/\(([^)]+)\)/)||[0,''])[1]);
 function playPart(i){if(cur)stopAll();ci=i;au.src='media/'+PIECE+'/model/'+CLIPS[i].f;au.play();ev('analysis_play',{clip:i+1})}
 go.addEventListener('click',function(){if(cur)stopAll();if(!au.paused){au.pause();return}if(ci<0)playPart(0);else au.play()});
 parts.forEach(function(b,i){b.addEventListener('click',function(){playPart(i)})});
 au.addEventListener('timeupdate',function(){if(ci<0)return;var t=au.currentTime,L=CLIPS[ci].l,ln=null;for(var i=0;i<L.length;i++)if(t>=L[i].t0&&t<L[i].t1){ln=L[i];break}
  if(pb)pb.style.width=(t/(au.duration||1)*100)+'%';if(!ln)return;
  if(ln.who==='M'){who.textContent='♪ Listen';txt.textContent=(ln.how==='smooth'?'Played the wrong way: every note joined. ':ln.how==='loudleft'?'Played the wrong way: the left hand too loud. ':'')+barsLabel(ln.s,ln.e)[0].toUpperCase()+barsLabel(ln.s,ln.e).slice(1)+'.';capEl.classList.remove('c')}
  else{who.textContent=ln.who==='P'?'Clara':'The Butler';txt.textContent=ln.text;capEl.classList.toggle('c',ln.who==='P')}});
 au.addEventListener('ended',function(){if(ci<CLIPS.length-1)playPart(ci+1);else{ev('analysis_done',{});ci=-1;setUI()}});
 au.addEventListener('play',setUI);au.addEventListener('pause',setUI)}
/* ---------- cards ---------- */
var sh=document.getElementById('sh'),shc=document.getElementById('shc'),last=null;
function openCard(k){var c=CARDS[k];if(!c)return;last=document.activeElement;
 var h='<h3 id="shh">'+esc(c.name)+'</h3><p class="kid">'+esc(c.kid)+'</p>';
 if(c.where)h+='<p><b>In this piece:</b> '+esc(c.where)+'</p>';
 h+='<div class="snd">';if(c.bars)h+='<button type="button" class="play" data-l="▶ Hear it in the piece" aria-pressed="false" data-bs="'+c.bars[0]+'" data-be="'+c.bars[1]+'">▶ Hear it in the piece</button>';
 else if(c.snd)c.snd.forEach(function(s,i){h+='<button type="button" class="play" data-l="▶ '+esc(s[0])+'" aria-pressed="false" data-s="'+i+'">▶ '+esc(s[0])+'</button>'});h+='</div>';
 var more='';if(c.kid!==c.what)more+='<p>'+esc(c.what)+'</p>';if(c.other)more+='<p>Also called: '+esc(c.other)+'</p>';(c.facts||[]).forEach(function(f){more+='<p><b>'+esc(f[0])+':</b> '+esc(f[1])+'</p>'});
 more+='<p class="nt">Source: '+esc(c.src)+'</p>';h+='<details class="more"><summary>More detail</summary><div>'+more+'</div></details>';
 shc.innerHTML=h;sh.classList.add('on');document.getElementById('shx').focus();ev('analysis_card',{term:k});
 $$('.play',shc).forEach(function(b){b.addEventListener('click',function(){if(cur&&cur.owner===b){stopAll();return}
  if(b.hasAttribute('data-bs')){play([[+b.getAttribute('data-bs'),+b.getAttribute('data-be')]],1,b,function(){},null)}
  else{var s=c.snd[+b.getAttribute('data-s')],spb0=60/s[1];playSeq(s,b)}})})}
function playSeq(s,b){stopAll();ensure();var nodes=[],me={owner:b,nodes:nodes,stop:null};cur=me;var spb=60/s[1];b.setAttribute('aria-pressed','true');b.textContent='■ Stop';
 load(s[2].map(function(x){return x[0]})).then(function(){if(cur!==me)return;var t0=ctx.currentTime+.1,end=0;s[2].forEach(function(x){voice(x[0],t0+x[1]*spb,Math.max(.06,x[2]*spb*.95),x[3],nodes);end=Math.max(end,(x[1]+x[2])*spb)});
  me.t=setTimeout(function(){if(cur===me)stopAll()},(end+.6)*1000)});
 me.stop=function(){clearTimeout(me.t);nodes.forEach(function(n){try{n.stop()}catch(e){}});b.setAttribute('aria-pressed','false');b.textContent=b.getAttribute('data-l')}}
function closeCard(){if(cur&&shc.contains(cur.owner))stopAll();sh.classList.remove('on');if(last&&last.focus)last.focus()}
document.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('[data-t]');if(t&&!sh.contains(t)){e.preventDefault();openCard(t.getAttribute('data-t'))}});
document.getElementById('shx').addEventListener('click',closeCard);sh.addEventListener('click',function(e){if(e.target===sh)closeCard()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&sh.classList.contains('on'))closeCard()});
})();
