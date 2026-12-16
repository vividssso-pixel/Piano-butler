(function(){
var HELD=/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||'');
var P=document.body.getAttribute('data-piece'),BASE=document.body.getAttribute('data-base');
function ev(n,p){p=p||{};p.piece=P;if(HELD)p.held=true;try{pbEv(n,p)}catch(e){}}
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s,r){return (r||document).querySelector(s)}function $$(s,r){return [].slice.call((r||document).querySelectorAll(s))}
var SD=JSON.parse($('#score-data').textContent),CARDS=JSON.parse($('#cards').textContent),LIGHTS=JSON.parse($('#lights').textContent);
var NS='http://www.w3.org/2000/svg';
function el(n,a,p){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
/* ---------- bars and systems ---------- */
function range(s){var m=String(s).split('-').map(Number);var a=m[0],b=m.length>1?m[1]:m[0],o=[];for(var i=a;i<=b;i++)o.push(i);return o}
function segs(bars){var o=[];SD.sys.forEach(function(s,si){s.bars.forEach(function(b,j){if(bars.indexOf(b)>=0)o.push({si:si,p:s.p,x0:s.xs[j],x1:s.xs[j+1],y0:s.y0,y1:s.y1,b:b,first:j===0||s.bars[j-1]!==b})})});return o}
function spotsOf(k){return SD.spots.filter(function(s){return s.k===k})}
function sysOfSpot(sp){var c=(sp.b[1]+sp.b[3])/2,best=-1,bd=1e9;SD.sys.forEach(function(s,i){if(s.p!==sp.p)return;var d=c<s.y0?s.y0-c:(c>s.y1?c-s.y1:0);if(d<bd){bd=d;best=i}});return bd<90?best:-1}
/* ---------- the full score ---------- */
function drawPage(svg){var pi=+svg.getAttribute('data-p'),pg=SD.pages[pi];if(svg.firstChild)return;
 el('image',{href:BASE+pg.src,x:0,y:0,width:pg.w,height:pg.h},svg);
 SD.sys.forEach(function(s,si){if(s.p!==pi)return;s.bars.forEach(function(b,j){
  el('rect',{'class':'br','data-b':b,x:s.xs[j]+2,y:s.y0-6,width:s.xs[j+1]-s.xs[j]-4,height:s.y1-s.y0+12},svg);
  var prev=j>0?s.bars[j-1]:(si>0?SD.sys[si-1].bars[SD.sys[si-1].bars.length-1]:-1);if(prev!==b&&b!==0){var t=el('text',{'class':'bn',x:s.xs[j]+4,y:s.y0-9},svg);t.textContent=b}})});
 SD.secs.forEach(function(sc){if(sc.p!==pi)return;var x=sc.x;el('line',{'class':'secl',x1:x,y1:sc.y0-4,x2:x,y2:sc.y1+4},svg);var w=Math.max(30,sc.l.length*11+16);
  el('line',{'class':'secl',x1:x,y1:sc.y1+4,x2:x,y2:sc.ty},svg);el('rect',{'class':'secr',x:x-w/2,y:sc.ty,width:w,height:24,rx:12},svg);var t=el('text',{'class':'sec',x:x,y:sc.ty+18,'text-anchor':'middle'},svg);t.textContent=sc.l});
 SD.spots.forEach(function(sp){if(sp.p!==pi)return;var g=el('g',{'class':'sp','data-k':sp.k,tabindex:0,role:'button','aria-label':sp.n+': '+(CARDS[sp.k]||{}).name},svg);
  el('rect',{x:sp.b[0]-2,y:sp.b[1]-2,width:sp.b[2]-sp.b[0]+4,height:sp.b[3]-sp.b[1]+4,rx:4},g);
  var cx=sp.b[2]+12,cy=sp.b[1]-8;el('circle',{cx:cx,cy:cy,r:13},g);var t=el('text',{x:cx,y:cy+5,'text-anchor':'middle'},g);t.textContent=sp.n;
  g.addEventListener('click',function(){card(sp.k,'score')});g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();card(sp.k,'score')}})})}
$$('svg.pg').forEach(function(s){if(s.getAttribute('data-p')==='0')drawPage(s)});
var more=$('#more');if(more)more.addEventListener('click',function(){var r=$('.scr .rest');var open=r.hidden;r.hidden=!open;
 if(open)$$('svg.pg',r).forEach(drawPage);more.textContent=open?'Show only the first page':more.getAttribute('data-l');ev('analysis_score_more',{open:open})});
if(more)more.setAttribute('data-l',more.textContent);
function lightScore(bars,keys){$$('svg.pg .br.lit, svg.pg .sp.lit').forEach(function(e){e.classList.remove('lit')});
 (bars||[]).forEach(function(b){$$('svg.pg .br[data-b="'+b+'"]').forEach(function(e){e.classList.add('lit')})});
 (keys||[]).forEach(function(k){$$('svg.pg .sp[data-k="'+k+'"]').forEach(function(e){e.classList.add('lit')})})}
/* ---------- a peek: the bars or signs, cut from the score ---------- */
function peek(box,bars,keys,max){box.innerHTML='';var regs=[];max=max||3;
 var sg=segs(bars||[]);var bySys={};sg.forEach(function(s){(bySys[s.si]=bySys[s.si]||[]).push(s)});
 Object.keys(bySys).forEach(function(si){var a=bySys[si];regs.push({si:+si,x0:Math.min.apply(null,a.map(function(s){return s.x0})),x1:Math.max.apply(null,a.map(function(s){return s.x1})),bars:a})});
 (keys||[]).forEach(function(k){spotsOf(k).forEach(function(sp){var si=sysOfSpot(sp),r=null;
  regs.forEach(function(g){if(g.si===si&&si>=0)r=g});
  if(r){r.x0=Math.min(r.x0,sp.b[0]);r.x1=Math.max(r.x1,sp.b[2]);(r.sp=r.sp||[]).push(sp)}
  else regs.push({si:si,p:sp.p,x0:sp.b[0],x1:sp.b[2],bars:[],sp:[sp],free:si<0})})});
 regs.sort(function(a,b){return (b.sp?1:0)-(a.sp?1:0)});regs=regs.slice(0,max);regs.sort(function(a,b){return a.si-b.si});
 regs.forEach(function(r){var s=r.si>=0?SD.sys[r.si]:null,pi=s?s.p:r.p,pg=SD.pages[pi];
  var y0=s?s.y0-60:Math.min.apply(null,r.sp.map(function(q){return q.b[1]}))-40,y1=s?s.y1+50:Math.max.apply(null,r.sp.map(function(q){return q.b[3]}))+40;
  (r.sp||[]).forEach(function(q){y0=Math.min(y0,q.b[1]-30);y1=Math.max(y1,q.b[3]+20)});
  var x0=Math.max(0,r.x0-50),x1=Math.min(pg.w,r.x1+50);if(x1-x0<420){var c=(x0+x1)/2;x0=Math.max(0,c-210);x1=Math.min(pg.w,x0+420)}
  y0=Math.max(0,y0);y1=Math.min(pg.h,y1);
  var svg=el('svg',{viewBox:x0+' '+y0+' '+(x1-x0)+' '+(y1-y0),role:'img','aria-label':'From the score'},box);
  el('image',{href:BASE+pg.src,x:0,y:0,width:pg.w,height:pg.h},svg);
  r.bars.forEach(function(b){el('rect',{'class':'br',x:b.x0+2,y:b.y0-6,width:b.x1-b.x0-4,height:b.y1-b.y0+12},svg)});
  if(r.bars.length){var bb=r.bars.map(function(b){return b.b}).filter(function(v,i,a){return a.indexOf(v)===i}),lb=bb.length>1?'bars '+(bb[0]===0?'upbeat':bb[0])+'-'+bb[bb.length-1]:(bb[0]===0?'upbeat':'bar '+bb[0]);
   el('rect',{x:x0+6,y:y0+6,width:lb.length*10+16,height:28,rx:14,fill:'#fff',stroke:'#26296b','stroke-width':1.5},svg);var t=el('text',{'class':'bn',x:x0+14,y:y0+26},svg);t.textContent=lb}
  (r.sp||[]).forEach(function(q){var g=el('g',{'class':'sp'},svg);el('rect',{x:q.b[0]-3,y:q.b[1]-3,width:q.b[2]-q.b[0]+6,height:q.b[3]-q.b[1]+6,rx:4},g);
   var cx=q.b[2]+14,cy=q.b[1]-10;el('circle',{cx:cx,cy:cy,r:14},g);var t=el('text',{x:cx,y:cy+6,'text-anchor':'middle'},g);t.textContent=q.n})});
 lightScore(bars,keys);return regs.length}
/* ---------- the sheet (cards and bar peeks) ---------- */
var sh=$('#sh'),shc=$('#shc'),lastFocus=null;
function openSheet(html){lastFocus=document.activeElement;shc.innerHTML=html;sh.classList.add('on');document.body.style.overflow='hidden';$('#shx').focus()}
function closeSheet(){sndStop();sh.classList.remove('on');document.body.style.overflow='';if(lastFocus)try{lastFocus.focus()}catch(e){}}
$('#shx').addEventListener('click',closeSheet);sh.addEventListener('click',function(e){if(e.target===sh)closeSheet()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&sh.classList.contains('on'))closeSheet()});
function card(k,from){var c=CARDS[k];if(!c)return;var h='<h3 id="shh">'+(c.n?'<span style="color:var(--coral)">'+c.n+' · </span>':'')+esc(c.name)+'</h3>';
 if(c.other)h+='<p class="ot">Also: '+esc(c.other)+'</p>';h+='<p class="wh">'+esc(c.what)+'</p>';
 if(c.facts&&c.facts.length){h+='<dl>';c.facts.forEach(function(f){h+='<dt>'+esc(f[0])+'</dt><dd>'+esc(f[1])+'</dd>'});h+='</dl>'}
 if(c.sound){h+='<div class="snd">';if(c.sound.ex){h+='<button type="button" class="play" data-ex="'+esc(c.sound.ex)+'" aria-pressed="false">▶ Hear it in the piece</button>'}
  else c.sound.forEach(function(s,i){h+='<button type="button" class="play" data-s="'+i+'" aria-pressed="false">▶ '+esc(s[0])+'</button>'});h+='</div>';if(c.note)h+='<p class="nt">'+esc(c.note)+'</p>'}
 var keys=spotsOf(k).length?[k]:[],bars=c.peek?range(c.peek):[];
 if(keys.length||bars.length)h+='<p class="nt" style="margin:10px 0 0">On the score'+(keys.length&&c.n?': circle '+c.n:'')+'</p><div class="pk" id="spk"></div>';
 if(c.src)h+='<p class="src">Source: '+esc(c.src)+'</p>';openSheet(h);
 if(keys.length||bars.length)peek($('#spk'),bars,keys);
 $$('.snd .play',shc).forEach(function(b){b.addEventListener('click',function(){if(b.getAttribute('aria-pressed')==='true'){sndStop();return}sndStop();
  b.setAttribute('aria-pressed','true');b.setAttribute('data-l',b.textContent);b.textContent='■ Stop';
  if(b.getAttribute('data-ex'))playEx(BASE+b.getAttribute('data-ex')+'.mp3',b);else playSeq(c.sound[+b.getAttribute('data-s')],b)})});
 ev('analysis_term',{term:k,from:from||'text'})}
function bars(s,from){var bs=range(s);var lbl=bs[0]===0?(bs.length>1?'From the upbeat to bar '+bs[bs.length-1]:'The upbeat'):(bs.length>1?'Bars '+bs[0]+'-'+bs[bs.length-1]:'Bar '+bs[0]);
 openSheet('<h3 id="shh">'+lbl+'</h3><div class="pk" id="spk"></div><p class="nt" style="margin-top:8px">'+(bs.length>14?'The first systems are shown; the whole part is lit on the score below.':'Lit on the score.')+'</p>');peek($('#spk'),bs,[]);ev('analysis_bars',{bars:s,from:from||'text'})}
document.addEventListener('click',function(e){var t=e.target.closest('.tm,.chip');if(t){card(t.getAttribute('data-t'),t.classList.contains('chip')?'list':'text');return}
 var b=e.target.closest('.bm');if(b){bars(b.getAttribute('data-b'),b.closest('table')?'plan':'text')}
 var d=e.target.closest('.dl a');if(d)ev('analysis_download',{file:d.getAttribute('data-dl')})});
/* ---------- sound: the site's piano samples ---------- */
var FILES=[];[2,3,4,5,6].forEach(function(o){[['C',0],['Ds',3],['Fs',6],['A',9]].forEach(function(x){FILES.push({n:x[0]+o,m:(o+1)*12+x[1]})})});
var ctx=null,out=null,bufs={},nodes=[],sb=null,xa=new Audio(),timer=null;
function near(m){var b=FILES[0];FILES.forEach(function(f){if(Math.abs(f.m-m)<Math.abs(b.m-m))b=f});return b}
function load(ms){var need={};ms.forEach(function(m){var f=near(m);need[f.n]=f});return Promise.all(Object.keys(need).map(function(n){if(bufs[n])return bufs[n];
 return bufs[n]=fetch('../audio/piano/'+n+'.mp3').then(function(r){return r.ok?r.arrayBuffer():Promise.reject()}).then(function(ab){return new Promise(function(res,rej){ctx.decodeAudioData(ab,res,rej)})}).then(function(b){return{b:b,m:need[n].m}}).catch(function(){return null})}))}
function sndStop(){nodes.forEach(function(n){try{n.stop()}catch(e){}});nodes=[];clearTimeout(timer);xa.pause();if(sb){sb.setAttribute('aria-pressed','false');sb.textContent=sb.getAttribute('data-l')||sb.textContent;sb=null}}
function playSeq(s,b){var bpm=s[1],notes=s[2],spb=60/bpm;sb=b;au.pause();
 if(!ctx){var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;ctx=new AC();try{out=ctx.createDynamicsCompressor();out.threshold.value=-9;out.ratio.value=12;var g=ctx.createGain();g.gain.value=.9;out.connect(g);g.connect(ctx.destination)}catch(e){out=ctx.destination}}
 if(ctx.state==='suspended')ctx.resume();var me=b;
 load(notes.map(function(n){return n[0]})).then(function(){if(sb!==me)return;var t0=ctx.currentTime+.1,end=0;
  notes.forEach(function(n){var f=near(n[0]),x=bufs[f.n];Promise.resolve(x).then(function(x){if(sb!==me||!x)return;var st=t0+n[1]*spb,d=n[2]*spb,g=ctx.createGain();g.connect(out);
   g.gain.setValueAtTime(.12+.75*n[3],st);g.gain.setValueAtTime(.12+.75*n[3],st+d);g.gain.exponentialRampToValueAtTime(.0008,st+d+.18);
   var src=ctx.createBufferSource();src.buffer=x.b;src.playbackRate.value=Math.pow(2,(n[0]-x.m)/12);src.connect(g);src.start(st);src.stop(st+d+.2);nodes.push(src)});end=Math.max(end,(n[1]+n[2])*spb)});
  timer=setTimeout(function(){if(sb===me)sndStop()},(end+.5)*1000)});ev('analysis_sound',{label:s[0]})}
function playEx(src,b){sb=b;au.pause();xa.src=src;xa.play().catch(function(){})}
xa.addEventListener('ended',function(){if(sb)sndStop()});
/* ---------- the listen player: one button, the parts below, the caption only while playing ---------- */
var data=JSON.parse($('#clips').textContent),au=new Audio(),cur=-1,go0=document.getElementById('go');if(go0)go0._au=au;
var go=$('#go'),cap=$('#cap'),who=$('#who'),txt=$('#txt'),cpk=$('#cpk'),pb=$('#cap .prog i'),pbtn=$$('#parts button'),GOL=go.textContent,lastLine=null;
function setUI(){var on=cur>=0&&!au.paused;go.setAttribute('aria-pressed',on);go.textContent=on?'❚❚ Pause':(cur>=0?'▶ Go on':GOL);cap.classList.toggle('on',on);
 pbtn.forEach(function(b,i){b.setAttribute('aria-current',i===cur&&cur>=0)})}
function playPart(i){sndStop();cur=i;au.src=BASE+data[i].f;au.play().catch(function(){});lastLine=null;ev('analysis_play',{clip:i+1})}
go.addEventListener('click',function(){if(cur<0){playPart(0);return}if(au.paused){sndStop();au.play()}else au.pause()});
pbtn.forEach(function(b,i){b.addEventListener('click',function(){playPart(i)})});
au.addEventListener('timeupdate',function(){if(cur<0)return;var t=au.currentTime,L=data[cur].l,ln=null,li=-1;for(var k=0;k<L.length;k++){if(t>=L[k].t0&&t<L[k].t1){ln=L[k];li=k;break}}
 pb.style.width=(100*t/(au.duration||1))+'%';var key=cur+'.'+li;if(key===lastLine)return;lastLine=key;
 if(!ln){who.textContent='Part '+(cur+1);txt.textContent=data[cur].t||'';cpk.innerHTML='';return}
 if(ln.who==='ex'){who.textContent='Listen';txt.textContent='♪ '+((document.querySelector('[data-ex="'+ln.ex+'"] .cap2')||{}).firstChild||{}).textContent;cap.classList.remove('c')}
 else{who.textContent=ln.who==='P'?'Clara':'The Butler';txt.textContent=ln.text;cap.classList.toggle('c',ln.who==='P')}
 var lt=LIGHTS[key];if(lt){var bs=[],ks=[];lt.forEach(function(x){if(x.indexOf('b:')===0)bs=bs.concat(range(x.slice(2)));else ks.push(x)});peek(cpk,bs,ks,2)}else{cpk.innerHTML='';lightScore([],[])}});
au.addEventListener('ended',function(){if(cur<data.length-1){playPart(cur+1)}else{ev('analysis_done');cur=-1;cpk.innerHTML='';lightScore([],[]);pb.style.width='0';setUI()}});
au.addEventListener('pause',setUI);au.addEventListener('play',setUI);setUI();
/* ---------- examples ---------- */
$$('.ex .play').forEach(function(b){b.addEventListener('click',function(){if(sb===b){sndStop();return}sndStop();b.setAttribute('data-l','▶ Listen');b.textContent='■ Stop';b.setAttribute('aria-pressed','true');playEx(b.getAttribute('data-src'),b);ev('analysis_example',{ex:b.getAttribute('data-id')})})});
/* ---------- moving pictures ---------- */
var hs=document.getElementById('mv-hands');
if(hs){var sv=hs.querySelector('svg'),rh=sv.querySelector('#rh'),lh=sv.querySelector('#lh'),arc=sv.querySelector('#arc'),kw=660/22;
 function kx(k){return k*kw+kw/2}var rk=[9,10,11,10,12,11,10,9],t0=null;
 arc.setAttribute('d','M'+kx(3)+' 118 Q '+(kx(3)+kx(16))/2+' -62 '+kx(16)+' 118');
 function fr(ts){if(t0===null)t0=ts;var t=((ts-t0)/1000)%2.4,step=Math.floor(t/0.3);rh.setAttribute('transform','translate('+kx(rk[step%8])+',118)');
  var a=t/2.4,x,y;if(a<.25){x=kx(3);y=118}else if(a<.5){var u=(a-.25)/.25;x=kx(3)+(kx(16)-kx(3))*u;y=118-90*Math.sin(Math.PI*u)}else if(a<.75){x=kx(16);y=118}else{var v=(a-.75)/.25;x=kx(16)+(kx(3)-kx(16))*v;y=118}
  lh.setAttribute('transform','translate('+x+','+y+')');requestAnimationFrame(fr)}
 if(RM){rh.setAttribute('transform','translate('+kx(10)+',118)');lh.setAttribute('transform','translate('+kx(16)+',118)')}else requestAnimationFrame(fr)}
var tf=document.getElementById('mv-threefour');
if(tf){var cells=$$('.cell',tf),rn=$$('.rn',tf),ln2=$$('.ln',tf);
 function lit(s){cells.forEach(function(c){c.setAttribute('fill',+c.getAttribute('data-i')===s?'#e2e1ec':'#fbfaf6')});rn.forEach(function(c){c.setAttribute('fill',+c.getAttribute('data-i')===s?'#e4572e':'#fff')});ln2.forEach(function(c){c.setAttribute('fill',+c.getAttribute('data-i')===s?'#26296b':'#fff')})}
 if(RM)lit(0);else{var s3=0,nc=cells.length;setInterval(function(){lit(s3);s3=(s3+1)%nc},260)}}
})();
