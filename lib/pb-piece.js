/* Piece pages, the calmer look (with pb-piece.css): the long notes fold into one line of help, and on the practice page the joins (1+2) stand beside
   the piece they belong to instead of between all the numbers. The page's own buttons do the work; nothing of its engine is changed. */
document.addEventListener('DOMContentLoaded',function(){
'use strict';
var $=function(s){return document.querySelector(s)},$1=function(s,r){return r.querySelector(s)},all=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
function fold(title,nodes,where,before){nodes=nodes.filter(Boolean);if(!nodes.length)return;var d=document.createElement('details'),s=document.createElement('summary');d.className='pbHow';s.textContent=title;d.append(s);where.parentNode.insertBefore(d,before?where:where.nextSibling);nodes.forEach(function(n){n.classList.remove('legend');d.append(n)})}
var one=$('#piece1'),h=$('#pieces');
if(one&&h){var L=[],e=h.nextElementSibling;while(e&&e!==one){if(e.matches('p.legend'))L.push(e);e=e.nextElementSibling}if(L.length)fold('How to read this page',L,L[0],true)}
/* a computer: once the row with the two buttons has scrolled away, the line carries ▶ (and Practice, where there is room) */
var mp=$('#map');if(mp){var stk=function(){mp.classList.toggle('pbStk',innerWidth>=1100&&mp.getBoundingClientRect().top<-8)};addEventListener('scroll',stk,{passive:true});addEventListener('resize',stk);stk()}
var pr=$('#practise');if(!pr)return;
var sub=$('main>.sub'),g=all('.legend',pr),more=null;
if(sub){var t=sub.innerHTML,i=t.indexOf('. ');if(i>0&&i<90){more=document.createElement('p');more.innerHTML=t.slice(i+2);sub.innerHTML=t.slice(0,i+1)+' Tap a number to begin.'}}
var nh=null;if($('#pRoll')&&$('.tgs')){nh=document.createElement('p');nh.innerHTML='<b>Names</b>: the note names, on the picture under the keys and on each key as it sounds. Try with them first, then turn them off.'}
fold('What the numbers and buttons do',[more].concat(g.slice(1),nh),$('.cbar'),false);
/* Names (her 31 Dec 22:27: "계이름 보는게 있었는데 없다"): the note names on the picture of the notes and on the lit keys, as on the first practice page; on or off, kept on this device */
var R=$('#pRoll'),K=$('#kb'),tg=$('.tgs'),NK='pb_practice_names';
if(R&&K&&tg&&window.D&&D.notes){var on=true;try{on=localStorage.getItem(NK)!=='0'}catch(e){}
 var B=document.createElement('button'),by={},plain=R.innerHTML;B.type='button';B.id='pNames';B.textContent='Names';tg.append(B);D.notes.forEach(function(n){by[n[8]]=n});
 var names=function(){B.classList.toggle('sel',on);B.setAttribute('aria-pressed',on);R.classList.toggle('nm',on);K.classList.toggle('nm',on);if(!on)return;
  var svg=$1('svg',R),box=$1('.in',R),rc=all('rect.n',R);if(!svg||!rc.length||$1('.nl',R))return;
  var vb=svg.viewBox.baseVal,lo=200,hi=0,ls=[],sp={},rows=rc.map(function(r){var n=by[r.dataset.h];lo=Math.min(lo,n[3]);hi=Math.max(hi,n[3]);if(n[7]!==3)ls.push(+r.getAttribute('width')+1.2);sp[n[3]]=sp[n[3]]&&sp[n[3]]!==n[9]?' ':n[9];return{r:r,n:n,x:+r.getAttribute('x'),w:+r.getAttribute('width')}});
  ls.sort(function(a,b){return a-b});
  var PX=Math.max(190,Math.min(330,(hi-lo)*6.4+64)),u=vb.height/PX,step=(PX-62)/Math.max(1,hi-lo),sh=ls[Math.floor(ls.length*.1)]||20;   /* the shortest notes stay wide enough for a letter; then the picture scrolls */
  box.style.minWidth=Math.round(Math.min(vb.width*18/sh,vb.width*3))+'px';svg.style.height=PX+'px';
  /* the long notes take their place first; a name that would sit on another one moves to the start of its bar, and the tiniest notes of a trill or a turn go without */
  var cw=box.clientWidth||vb.width,set=[],hit=function(x,y,w){return set.some(function(q){return Math.abs(q[1]-y)<12&&Math.abs(q[0]-x)<(q[2]+w)/2})};
  rows.sort(function(a,b){return b.w-a.w}).forEach(function(o){var top=12+(hi-o.n[3])*step;o.r.setAttribute('y',top*u);o.r.setAttribute('height',19*u);if(o.n[7]===2)return;
   var w=o.n[9].length>1?17:10,x=(o.x+o.w/2)/vb.width*cw,l=o.x/vb.width*cw+w/2+2,bw=o.w/vb.width*cw;if(hit(x,top,w)){if(bw<2*w+4||hit(l,top,w))return;x=l}set.push([x,top,w]);
   var s=document.createElement('span');s.className='nl'+(o.n[4]?' L':'')+(o.n[7]===3?' g':'');s.dataset.h=o.n[8];s.textContent=o.n[9];s.style.left=100*x/cw+'%';s.style.top=top+'px';box.append(s)});
  Object.keys(sp).forEach(function(m){var k=$1('[data-m="'+m+'"]',K);if(k)k.dataset.n=sp[m]})};
 new MutationObserver(function(){if(!$1('.nl',R)&&!R.dataset.back)plain=R.innerHTML;delete R.dataset.back;names()}).observe(R,{childList:true});
 B.onclick=function(){on=!on;try{localStorage.setItem(NK,on?'1':'0')}catch(e){}R.dataset.back=1;R.innerHTML=plain};names()}
/* the joins */
var T=all('.ptab'),hd=$('.phd');if(!hd||!T.length)return;var J=document.createElement('div');J.className='jns';hd.append(J);
all('.tabrow').forEach(function(r){var l=$1('.tl',r),b=$1('.ptab',r);if(l&&b&&l.parentNode===r){var g=document.createElement('span');g.className='tlg';r.insertBefore(g,l);g.append(l,b)}});   /* a letter never stands alone at the end of a line */
var name=function(b){return(b.firstChild&&b.firstChild.nodeType===3?b.firstChild.data:b.textContent).trim()};
function draw(){var k=T.findIndex(function(b){return b.classList.contains('sel')});if(k<0)return;var on=T[k].classList.contains('join'),P=[T[k-1],T[k+1]].filter(Boolean);
 T.forEach(function(b){b.classList.toggle('near',on&&P.indexOf(b)>=0)});
 var h=$('#pTitle'),q=h&&/^(.*?)(\([^()]*\))$/.exec(h.textContent);if(q&&!h.querySelector('span')){var z=document.createElement('span');z.textContent=q[2];h.textContent=q[1];h.append(z)}
 J.textContent='';J.append(on?'Back to':P.length>1?'Join':'Join');P.forEach(function(b){var x=document.createElement('button');x.type='button';x.textContent=name(b)+(b.querySelector('.st')?' ★':'');x.setAttribute('aria-label',on?'Piece '+name(b):'Join '+name(b).replace('+',' and '));if(b.hasAttribute('data-lock'))x.className='off';x.onclick=function(){b.click()};J.append(x)})}
new MutationObserver(draw).observe($('.ptabs'),{subtree:true,childList:true,attributes:true,attributeFilter:['data-lock','aria-pressed']});
var last=null;setInterval(function(){var s=$('.ptab.sel');if(s!==last){last=s;draw()}},150);draw();
});
