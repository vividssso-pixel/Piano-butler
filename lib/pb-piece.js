/* Piece pages, the calmer look (with pb-piece.css): the long notes fold into one line of help, and on the practice page the joins (1+2) stand beside
   the piece they belong to instead of between all the numbers. The page's own buttons do the work; nothing of its engine is changed. */
document.addEventListener('DOMContentLoaded',function(){
'use strict';
var $=function(s){return document.querySelector(s)},$1=function(s,r){return r.querySelector(s)},all=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
function fold(title,nodes,where,before){nodes=nodes.filter(Boolean);if(!nodes.length)return;var d=document.createElement('details'),s=document.createElement('summary');d.className='pbHow';s.textContent=title;d.append(s);where.parentNode.insertBefore(d,before?where:where.nextSibling);nodes.forEach(function(n){n.classList.remove('legend');d.append(n)})}
var one=$('#piece1'),h=$('#pieces');
if(one&&h){var L=[],e=h.nextElementSibling;while(e&&e!==one){if(e.matches('p.legend'))L.push(e);e=e.nextElementSibling}if(L.length)fold('How to read this page',L,L[0],true)}
var pr=$('#practise');if(!pr)return;
var sub=$('main>.sub'),g=all('.legend',pr),more=null;
if(sub){var t=sub.innerHTML,i=t.indexOf('. ');if(i>0&&i<90){more=document.createElement('p');more.innerHTML=t.slice(i+2);sub.innerHTML=t.slice(0,i+1)+' Tap a number to begin.'}}
fold('What the numbers and buttons do',[more].concat(g.slice(1)),$('.cbar'),false);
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
