/* The talks under the title and the sticky line (topline.py, topline.css). A talk plays with its words and the sounding score line in the small window; a talk and the page's own music stop each other.
   pbRoyal() = the talk that plays now; PBLineLit(piece) lights the line for whatever plays. */
(function(){var $=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))},red=matchMedia('(prefers-reduced-motion: reduce)').matches;
var now=null,M=$('#map'),SC=$('.lscr');
function bring(e){if(!e||SC.scrollWidth<=SC.clientWidth)return;var x=e.offsetLeft-(SC.clientWidth-e.offsetWidth)/2;SC.scrollTo({left:x,behavior:red?'auto':'smooth'})}
/* the line follows the music, but never while the reader moves it */
var lp=-1,hand=0;['touchstart','touchmove','pointerdown','wheel'].forEach(function(n){SC.addEventListener(n,function(){hand=Date.now()},{passive:true})});
window.PBLineLit=function(P){var e=$('.lp[data-p="'+P+'"]');$$('.ls').forEach(function(l){l.classList.toggle('lit',l.dataset.r===e.dataset.r)});$$('.lp').forEach(function(l){if(l===e)l.setAttribute('aria-current','true');else l.removeAttribute('aria-current')});if(P!==lp&&Date.now()-hand>4000)bring(e);lp=P};
/* a part that has ended leaves its window (Again, Read about) until the reader goes on */
var WN=$('#win');function bye(){if(WN.dataset.end!=null){delete WN.dataset.end;WN.hidden=true;WN.classList.remove('atop')}}
addEventListener('scroll',function(){if(WN.dataset.end!=null&&Math.abs(scrollY-WN.dataset.end)>80)bye()},{passive:true});document.addEventListener('click',function(e){if(!WN.contains(e.target))bye()},true);
document.addEventListener('keydown',function(e){if(e.key!=='Escape'||!$('#sheet').hidden)return;bye();if(now)now.pbStop();else if(pbCur())pbStop()},true);
/* on a phone the big button has scrolled away: a small one stands in the line */
var G=$('#lineGo'),L1=$('#listenFirst'),L2=$('#playWhole');G.addEventListener('click',function(){(L2.classList.contains('on')?L2:L1).click()});L1.style.minWidth=L1.offsetWidth+'px';
var MO=new MutationObserver(function(){var on=L1.classList.contains('on')||L2.classList.contains('on');G.classList.toggle('on',on);G.textContent=on?'■':'▶';G.setAttribute('aria-label',on?'Stop':'Play the whole piece')});[L1,L2].forEach(function(b){MO.observe(b,{attributes:true,attributeFilter:['class']})});
function stick(){M.classList.toggle('stuck',innerWidth<1100&&M.getBoundingClientRect().top<-8)}addEventListener('scroll',stick,{passive:true});addEventListener('resize',stick);stick();
/* ---- the talks */
var W=$('#twin'),F=$('.score',W),BAR={};D.notes.forEach(function(n){BAR[n[8]]=n[0]});window.pbRoyal=function(){return now};
$$('.tkb').forEach(function(b){var k=+b.dataset.r,C=D.royal[k],a=$('#talks audio[data-r="'+k+'"]'),I=$('i',b),LI=$$('#talks ol[data-r="'+k+'"] li'),last=-1,bar=null,lit={},P=C.notes.length?D.pieceOf[BAR[C.notes[0][2]]]:0,H=[];
 function show(x){if(x===bar)return;bar=x;var v=$$('.pw:not([hidden])>div',W).filter(function(e){return getComputedStyle(e).display!=='none'})[0],e=v&&$('.bar[data-b="'+x+'"]',v);if(e)PBLine(v,e.parentNode)}
 function off(){if(now!==a)return;now=null;W.hidden=true;I.textContent='▶';b.classList.remove('on');b.setAttribute('aria-pressed','false');$$('.lit',W).forEach(function(e){e.classList.remove('lit')});$$('.pb.lit,.ls.lit').forEach(function(e){e.classList.remove('lit')});lit={};last=-1;bar=null}
 a.pbStop=function(){a.pause();off()};
 function tick(){if(now!==a)return;if(window.pbCur&&pbCur()){a.pbStop();return}var t=a.currentTime,q=-1;C.lines.forEach(function(x,i){if(t>=x[0])q=i});
  if(q!==last&&q>=0){last=q;var l=LI[q],o=$('.twl',W);$('b',o).textContent=$('b',l).textContent;$('span',o).textContent=$('span',l).textContent;o.classList.toggle('M',l.classList.contains('M'))}
  var want={},nx=null;C.notes.forEach(function(n){if(t>=n[0]&&t<n[1]){want[n[2]]=1;nx=BAR[n[2]]}});
  if(nx==null)C.notes.some(function(n){if(n[0]>t&&n[0]-t<.4){nx=BAR[n[2]];return true}});   /* turn to the line a moment before its first note */
  if(nx!=null)show(nx);C.notes.forEach(function(n){var on=!!want[n[2]];if(on!==!!lit[n[2]]){lit[n[2]]=on;(H[n[2]]=H[n[2]]||$$('[data-h="'+n[2]+'"]',F)).forEach(function(e){e.classList.toggle('lit',on)})}});
  requestAnimationFrame(tick)}
 b.setAttribute('aria-pressed','false');
 b.addEventListener('click',function(){if(now===a){a.pbStop();return}if(now)now.pbStop();if(window.pbStop)pbStop();now=a;I.textContent='■';b.classList.add('on');b.setAttribute('aria-pressed','true');
  $('.fwT',W).textContent=$('b',b).textContent;W.hidden=false;pbStrip(W,P);H=[];bar=null;show(BAR[C.notes[0][2]]);$('b',$('.twl',W)).textContent='';$('span',$('.twl',W)).textContent='';PBLineLit(P);$('.lp[data-p="'+P+'"]').classList.add('lit');
  a.currentTime=0;var p=a.play();if(p&&p.catch)p.catch(function(){off()});pbEv(D.ev+'_royal',{clip:k+1});requestAnimationFrame(tick)});
 a.addEventListener('ended',off);a.addEventListener('pause',function(){if(!a.ended&&now===a)off()})});
$('.twX',W).addEventListener('click',function(){if(now)now.pbStop()});
/* at the bars in the text: back up to the talk about them */
$$('.tkl a').forEach(function(l){l.addEventListener('click',function(e){e.preventDefault();var b=$('.tkb[data-r="'+l.dataset.r+'"]');$('#talks').scrollIntoView({behavior:red?'auto':'smooth',block:'center'});b.focus({preventScroll:true});b.classList.add('hi');setTimeout(function(){b.classList.remove('hi')},3000)})});
})();
