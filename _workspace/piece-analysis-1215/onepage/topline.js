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
/* the line's window on a short screen (Gymnopédie at 1280 x 650, a phone held sideways): if its score line is taller than the room left under the line, or than the window's own
   score box, the line draws smaller (as the talk's window does), so the beat box stays in view and the chip just tapped stays free */
/* on a wide screen (her 29 Dec 18:58) the window stands right under the line, by the chip just tapped, and goes with it; at the foot only when it would cover the button just tapped, or when there is no room */
var seatY=-1;function seat(){if(innerWidth<1100||WN.hidden)return;var y=Math.round(M.getBoundingClientRect().bottom)+8,ft=WN.pbFoot||y<8||innerHeight-8-y<200;WN.classList.toggle('foot',!!ft);if(y!==seatY){seatY=y;document.documentElement.style.setProperty('--wt',y+'px');wsoon()}}
var place0=window.PBPlace,settle0=window.PBSettle;window.PBPlace=function(w,el){place0(w,el);if(w===WN){WN.pbFoot=false;WN.pbEl=el;seat()}};
window.PBSettle=function(w){var e=w.pbTap||w.pbEl;if(w!==WN||innerWidth<1100){settle0(w);return}w.pbTap=null;w.pbEl=null;seat();if(e&&!M.contains(e)){var a=e.getBoundingClientRect(),b=w.getBoundingClientRect();WN.pbFoot=a.bottom>b.top-4&&a.top<b.bottom}seat()};
$('.fwl',WN).addEventListener('click',function(){WN.pbFoot=true;seat()},true);   /* reading about the piece: the window leaves the heading free */
new MutationObserver(seat).observe(WN,{attributes:true,attributeFilter:['hidden']});addEventListener('scroll',seat,{passive:true});addEventListener('resize',seat);
var wq=0,wbusy=0;function fitWin(){wq=0;if(WN.hidden)return;wbusy=1;WN.classList.remove('wfit');WN.style.removeProperty('--wmax');var H=innerHeight,top=8,mr=M.getBoundingClientRect(),S=$$('.sl',WN).filter(function(e){return e.offsetParent}),e=S[0],sc=$('.score',WN);
 if((innerWidth>=1100||M.classList.contains('stuck'))&&mr.bottom>0&&mr.top<H)top=mr.bottom+8;var mh=sc&&sc.style.minHeight;if(sc)sc.style.minHeight='';var need=WN.classList.contains('atop')?0:WN.offsetHeight-(H-8-top);if(e&&sc)need=Math.max(need,e.getBoundingClientRect().bottom+(parseFloat(getComputedStyle(e).marginBottom)||0)-sc.getBoundingClientRect().bottom);/* the bar numbers stand in the line's bottom margin: count them too */
 if(sc){if(need>0){delete sc.dataset.mh}else sc.style.minHeight=mh}
 if(need>0&&e){var h=e.offsetHeight,w=e.offsetWidth;WN.style.setProperty('--wmax',Math.floor(Math.max(w*.4,w*(h-need-2)/h))+'px');WN.classList.add('wfit');if(!WN.classList.contains('atop'))shrink(WN,'--wmax',e,H-8-top)}setTimeout(function(){wbusy=0},0)}
function wsoon(){if(!wbusy&&!wq)wq=requestAnimationFrame(fitWin)}new MutationObserver(wsoon).observe(WN,{attributes:true,attributeFilter:['hidden','style'],childList:true,subtree:true});addEventListener('resize',wsoon);
addEventListener('scroll',function(){if(WN.dataset.end!=null&&Math.abs(scrollY-WN.dataset.end)>80)bye()},{passive:true});document.addEventListener('click',function(e){if(!WN.contains(e.target))bye()},true);
document.addEventListener('keydown',function(e){if(e.key!=='Escape'||!$('#sheet').hidden)return;bye();if(now)now.pbStop();else if(pbCur())pbStop()},true);
/* on a phone the big button has scrolled away: a small one stands in the line */
var G=$('#lineGo'),L1=$('#listenFirst'),L2=$('#playWhole');G.addEventListener('click',function(){(L2.classList.contains('on')?L2:L1).click()});L1.style.minWidth=L1.offsetWidth+'px';
var MO=new MutationObserver(function(){var on=L1.classList.contains('on')||L2.classList.contains('on');G.classList.toggle('on',on);G.textContent=on?'■':'▶';G.setAttribute('aria-label',on?'Stop':'Play the whole piece')});[L1,L2].forEach(function(b){MO.observe(b,{attributes:true,attributeFilter:['class']})});
function stick(){M.classList.toggle('stuck',innerWidth<1100&&M.getBoundingClientRect().top<-8)}addEventListener('scroll',stick,{passive:true});addEventListener('resize',stick);stick();
/* ---- the talks */
var W=$('#twin'),F=$('.score',W),BAR={};
/* the talk's window never covers the talk just tapped or the line (a phone held sideways, a short laptop screen): it takes the free stretch of the screen,
   the foot when it fits there, else the largest; if even that is short, its score draws smaller. Nothing on the page moves. */
var zone=null;
function free(bt,line){var H=innerHeight,ob=[bt.getBoundingClientRect()].concat(line&&(innerWidth>=1100||M.classList.contains('stuck'))?[M.getBoundingClientRect()]:[]).filter(function(r){return r.bottom>0&&r.top<H}).map(function(r){return[Math.max(0,r.top),Math.min(H,r.bottom)]}).sort(function(a,b){return a[0]-b[0]}),z=[],y=8;
 ob.forEach(function(o){if(o[0]-8>y)z.push([y,o[0]-8]);y=Math.max(y,o[1]+8)});if(H-8>y)z.push([y,H-8]);return z}
/* shrink a window's score line until the window fits its room: each step measures again (labels under the staff do not shrink with it); never below 40 % */
function shrink(Wd,v,e,room){var w0=e.offsetWidth;for(var i=0;i<14&&Wd.offsetHeight>room;i++){var h=e.offsetHeight,w=e.offsetWidth,nw=Math.floor(Math.min(w-6,w*(h-(Wd.offsetHeight-room))/h));if(nw<w0*.4)nw=Math.floor(w0*.4);if(nw>=w)break;Wd.style.setProperty(v,nw+'px')}}
function fit(){if(!zone)return;var S=$$('.sl',F).filter(function(e){return e.offsetParent}),e=S[0];W.classList.remove('fit');W.style.removeProperty('--twmax');var Z=zone[1]-zone[0],need0=W.offsetHeight-Z,mh=F.style.minHeight;F.style.minHeight='';var need=W.offsetHeight-Z;F.style.minHeight=mh;var sc=$('.score',W);if(e&&sc)need=Math.max(need,e.getBoundingClientRect().bottom+(parseFloat(getComputedStyle(e).marginBottom)||0)-sc.getBoundingClientRect().bottom);if(need0>0)W.classList.add('fit');
 if(need>0&&e){var h=e.offsetHeight,w=e.offsetWidth;W.style.setProperty('--twmax',Math.floor(Math.max(w*.4,w*(h-need)/h))+'px');W.classList.add('fit');F.style.minHeight='';delete F.dataset.mh;shrink(W,'--twmax',e,Z)}}
function place(bt){W.classList.remove('fit','up');W.style.removeProperty('--twmax');W.style.top='';F.style.minHeight='';delete F.dataset.mh;var z=free(bt,1),H=innerHeight,N=W.offsetHeight,
 MIN=$('.fwh',W).offsetHeight+$('.twl',W).offsetHeight+70;if(!z.some(function(x){return x[1]-x[0]>=MIN}))z=free(bt,0);   /* no room beside the line: the line may be covered, never the button */
 var foot=z.filter(function(x){return x[1]===H-8&&x[1]-x[0]>=N})[0];
 zone=foot||z.filter(function(x){return x[1]-x[0]>=N})[0]||z.sort(function(a,b){return(b[1]-b[0])-(a[1]-a[0])})[0]||[8,H-8];
 if(zone[1]!==H-8){W.classList.add('up');W.style.top=zone[0]+'px'}fit()}D.notes.forEach(function(n){BAR[n[8]]=n[0]});window.pbRoyal=function(){return now};
$$('.tkb').forEach(function(b){var k=+b.dataset.r,C=D.royal[k],a=$('#talks audio[data-r="'+k+'"]'),I=$('i',b),LI=$$('#talks ol[data-r="'+k+'"] li'),last=-1,bar=null,lit={},P=C.notes.length?D.pieceOf[BAR[C.notes[0][2]]]:0,SP=P,H=[],cnt={},HOME=null,END=0;
 /* once the talk's music is over, the window goes back to the line that holds most of its notes (not the line of the last bar heard) */
 C.notes.forEach(function(n){var x=BAR[n[2]];cnt[x]=(cnt[x]||0)+1;END=Math.max(END,n[1]);if(HOME==null||cnt[x]>cnt[HOME])HOME=x});
 function vis(){return $$('.pw:not([hidden])>div',W).filter(function(e){return getComputedStyle(e).display!=='none'})[0]}
 /* a talk whose bars run into the next piece: the window turns to that piece's score (L'arabesque, talk 2: bars 18-21) */
 function show(x){if(x===bar)return;bar=x;var v=vis(),e=v&&$('.bar[data-b="'+x+'"]',v),q=D.pieceOf[x];if(!e&&q!=null&&q!==SP){SP=q;pbStrip(W,q);H=[];lit={};PBLineLit(q);$$('#map .lp.lit').forEach(function(l){l.classList.remove('lit')});$('.lp[data-p="'+q+'"]').classList.add('lit');v=vis();e=v&&$('.bar[data-b="'+x+'"]',v)}if(e){PBLine(v,e.parentNode);fit()}}
 function off(){if(now!==a)return;now=null;W.hidden=true;I.textContent='▶';b.classList.remove('on');b.setAttribute('aria-pressed','false');$$('.lit',W).forEach(function(e){e.classList.remove('lit')});$$('.pb.lit,.ls.lit').forEach(function(e){e.classList.remove('lit')});lit={};last=-1;bar=null;zone=null;F.style.minHeight='';delete F.dataset.mh;W.classList.remove('fit','up');W.style.removeProperty('--twmax');W.style.top=''}
 a.pbStop=function(){a.pause();off()};
 function tick(){if(now!==a)return;if(window.pbCur&&pbCur()){a.pbStop();return}var t=a.currentTime,q=-1;C.lines.forEach(function(x,i){if(t>=x[0])q=i});
  if(q!==last&&q>=0){last=q;var l=LI[q],o=$('.twl',W);$('b',o).textContent=$('b',l).textContent;$('span',o).textContent=$('span',l).textContent;o.classList.toggle('M',l.classList.contains('M'))}
  var want={},nx=null;C.notes.forEach(function(n){if(t>=n[0]&&t<n[1]){want[n[2]]=1;nx=BAR[n[2]]}});
  if(nx==null&&HOME!=null&&t>END+.3)nx=HOME;if(nx==null)C.notes.some(function(n){if(n[0]>t&&n[0]-t<.4){nx=BAR[n[2]];return true}});   /* turn to the line a moment before its first note */
  if(nx!=null)show(nx);C.notes.forEach(function(n){var on=!!want[n[2]];if(on!==!!lit[n[2]]){lit[n[2]]=on;(H[n[2]]=H[n[2]]||$$('[data-h="'+n[2]+'"]',F)).forEach(function(e){e.classList.toggle('lit',on)})}});
  requestAnimationFrame(tick)}
 b.setAttribute('aria-pressed','false');
 b.addEventListener('click',function(){if(now===a){a.pbStop();return}if(now)now.pbStop();if(window.pbStop)pbStop();now=a;I.textContent='■';b.classList.add('on');b.setAttribute('aria-pressed','true');
  $('.fwT',W).textContent=$('b',b).textContent;W.hidden=false;pbStrip(W,P);SP=P;H=[];lit={};bar=null;show(BAR[C.notes[0][2]]);place(b);$('b',$('.twl',W)).textContent='';$('span',$('.twl',W)).textContent='';PBLineLit(P);$('.lp[data-p="'+P+'"]').classList.add('lit');
  a.currentTime=0;var p=a.play();if(p&&p.catch)p.catch(function(){off()});pbEv(D.ev+'_royal',{clip:k+1});requestAnimationFrame(tick)});
 addEventListener('resize',function(){if(now===a)place(b)});a.addEventListener('ended',off);a.addEventListener('pause',function(){if(!a.ended&&now===a)off()})});
$('.twX',W).addEventListener('click',function(){if(now)now.pbStop()});
/* at the bars in the text: back up to the talk about them */
$$('.tkl a').forEach(function(l){l.addEventListener('click',function(e){e.preventDefault();var b=$('.tkb[data-r="'+l.dataset.r+'"]');$('#talks').scrollIntoView({behavior:red?'auto':'smooth',block:'center'});b.focus({preventScroll:true});b.classList.add('hi');setTimeout(function(){b.classList.remove('hi')},3000)})});
})();
