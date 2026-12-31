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
var nh=null;if($('#pRoll')&&$('.tgs')){nh=document.createElement('p');nh.innerHTML='<b>Names</b>: the note names, on the score, on each key as it sounds and on the picture under the keys. Try with them first, then turn them off.'}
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
 /* the same names on the score itself (her 31 Dec 23:15): each name takes the free place nearest its note (above, below or beside it); where none is free it is left out, never printed over a note */
 var NSV='http://www.w3.org/2000/svg',onScore=function(root){all('svg',root).forEach(function(sv){var bx=sv.getBoundingClientRect();if(!bx.width)return;var key=on+'/'+Math.round(bx.width);if(sv.pbN===key)return;sv.pbN=key;all('.sn',sv).forEach(function(x){x.remove()});if(!on)return;
  var vb=sv.viewBox.baseVal,k=vb.width/bx.width,fs=Math.max(1.3,Math.min(1.75,9/(1/k))),ob=[],heads=[];
  var box=function(e){var r=e.getBoundingClientRect();return[(r.left-bx.left)*k+vb.x,(r.top-bx.top)*k+vb.y,(r.right-bx.left)*k+vb.x,(r.bottom-bx.top)*k+vb.y]};
  all('.nh',sv).forEach(function(g){var b=box(g),n=by[g.dataset.h];ob.push([b,9]);if(n&&n[7]!==2)heads.push({n:n,b:b,g:g})});
  all('use,text',sv).forEach(function(e){if(!e.closest('.nh'))ob.push([box(e),e.tagName==='text'?8:7])});
  all('rect',sv).forEach(function(e){var b=box(e),w=b[2]-b[0],h=b[3]-b[1];if(e.closest('.bl'))ob.push([b,5]);else if(w<.4&&h>1)ob.push([[b[0]-.08,b[1],b[2]+.08,b[3]],6]);else if(w<3.2)ob.push([b,1]);else ob.push([b,6])});
  all('polygon,path',sv).forEach(function(e){var L,M=e.getScreenCTM(),i,n;try{L=e.getTotalLength()}catch(x){return}n=Math.max(8,Math.min(120,Math.round(L*1.5)));for(i=0;i<n;i++){var q=e.getPointAtLength(L*i/n).matrixTransform(M),x=(q.x-bx.left)*k+vb.x,y=(q.y-bx.top)*k+vb.y;ob.push([[x-.3,y-.25,x+.3,y+.25],e.tagName==='path'?3:6])}});
  all('.bar i',sv.closest('.sl')||sv.parentNode).forEach(function(e){ob.push([box(e),9])});
  var lap=function(a,b){return Math.max(0,Math.min(a[2],b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[3],b[3])-Math.max(a[1],b[1]))},all2=heads.map(function(o){return o.b}),miss=0;
  heads.forEach(function(o){var b=o.b,cx=(b[0]+b[2])/2,cy=(b[1]+b[3])/2,L=o.n[4],f=o.n[7]===3?fs*.85:fs,w=f*(o.n[9].length>1?1.2:.72),h=f*.78,best=null,up=L?.25:0,dn=L?0:.25;
   [[0,-1,0,up],[0,1,0,dn],[1,0,0,.5],[-1,0,0,1.1],[0,-1,.9,up+.7],[0,1,.9,dn+.7],[.5,-1,0,up+.35],[-.5,-1,0,up+.35],[.5,1,0,dn+.35],[-.5,1,0,dn+.35],[0,-1,1.9,up+1.5],[0,1,1.9,dn+1.5]].forEach(function(c){
    var x=cx+c[0]*((b[2]-b[0])/2+w/2+.18),y=c[1]?cy+c[1]*((b[3]-b[1])/2+h/2+.18+c[2]):cy,r=[x-w/2-.05,y-h/2,x+w/2+.05,y+h/2],s=c[3];
    all2.forEach(function(q){if(q!==b&&q[2]>r[0]-.3&&q[0]<r[2]+.3&&q[3]>r[1]-.1&&q[1]<r[3]+.1&&Math.abs((q[1]+q[3])/2-y)<Math.abs(cy-y)+.6)s+=.8});   /* not nearer to another note than to its own */
    ob.forEach(function(q){if(q[0][2]>r[0]&&q[0][0]<r[2])s+=lap(q[0],r)*q[1]*1.4});if(r[1]<vb.y-.6||r[3]>vb.y+vb.height+1.5||r[0]<vb.x||r[2]>vb.x+vb.width)s+=9;
    if(!best||s<best.s)best={s:s,x:x,y:y,r:r,h:h}});
   if(best.s>2.6){miss++;return}ob.push([best.r,12]);
   var t=document.createElementNS(NSV,'text');t.setAttribute('class','sn'+(L?' L':''));t.setAttribute('x',best.x.toFixed(2));t.setAttribute('y',(best.y+best.h/2).toFixed(2));t.setAttribute('font-size',f.toFixed(2));t.setAttribute('text-anchor','middle');t.textContent=o.n[9];sv.append(t)});
  sv.pbMiss=miss+'/'+heads.length})};
 var both=function(){onScore($('#pScore'));var w=$('.pmap .fw');if(w)onScore(w)},wt;
 var soon=function(){clearTimeout(wt);wt=setTimeout(both,30)};
 [$('#pScore'),$('.pmap .fw')].forEach(function(e){if(e)new MutationObserver(function(m){if(m.some(function(x){return x.type==='attributes'||all('svg',x.target).length&&!x.target.closest('svg')}))soon()}).observe(e,{childList:true,subtree:true,attributes:true,attributeFilter:['hidden']})});
 addEventListener('resize',soon);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(soon);
 new MutationObserver(function(){if(!$1('.nl',R)&&!R.dataset.back)plain=R.innerHTML;delete R.dataset.back;names()}).observe(R,{childList:true});
 B.onclick=function(){on=!on;try{localStorage.setItem(NK,on?'1':'0')}catch(e){}R.dataset.back=1;R.innerHTML=plain;both()};names();both()}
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
