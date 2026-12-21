/* THE BEAT YOU CAN SEE, ON THE SCORE (her 19 Dec 14:52-14:55): one orange box stands on the score over the beat that sounds now; the first beat of a
   bar is stronger. No separate row. With "Count" on, the count word stands in a small label under (or at the foot of) the box.
   PBBox(host) -> one box for one score. box.at(frame, left %, width %, word, first, i, late, tag, at): frame = the positioned line or tile;
   late = seconds between the cell's own time and this frame, at = the cell's time on the audio clock (the checks read PBBeat.log). */
(function(){
window.PBBeat={log:[]};
function Box(h){this.h=h;var e=this.e=document.createElement('div');e.className='bbx';e.setAttribute('aria-hidden','true');e.innerHTML='<b></b>';this.w=e.firstChild;this.key=''}
Box.prototype.at=function(f,l,w,word,first,i,late,tag,at,wait){var k=tag+'/'+i;if(k===this.key&&this.e.parentNode===f)return;if(this.e.parentNode!==f)f.appendChild(this.e);
 var s=this.e.style;s.left=l+'%';s.width=w+'%';this.w.textContent=word;this.e.classList.toggle('one',!!first);this.e.classList.toggle('wait',!!wait);if(document.body.classList.contains('cmid'))midAt(f,this.w);if(k!==this.key){this.key=k;if(late!=null)PBBeat.log.push([tag,i,late,at])}};
/* the count word between the staves (her 21 Dec 12:38: the default; a piece with no room there keeps it below, for the whole piece):
 half way between the lowest line of the top staff and the highest line of the bottom staff, measured from the drawn staff lines */
function midAt(f,w){var r=f.getBoundingClientRect(),k=Math.round(r.width)+'x'+Math.round(r.height);if(f.pbMidK!==k){var Y=[];
 [].forEach.call(f.querySelectorAll('svg .st line'),function(x){var b=x.getBoundingClientRect();if(b.width>b.height*20)Y.push(Math.round((b.top+b.bottom)/2-r.top))});
 Y=Y.filter(function(y,i,a){return a.indexOf(y)===i}).sort(function(a,b){return a-b});f.pbMid=Y.length>=10?(Y[4]+Y[5])/2:null;f.pbMidK=k}
 if(f.pbMid==null){w.style.top='';return}w.style.top=(f.pbMid-11-w.parentNode.clientTop)+'px'}
Box.prototype.off=function(){if(this.e.parentNode)this.e.parentNode.removeChild(this.e);this.key=''};
var all=[];window.PBBox=function(h){if(!h.pbBox){h.pbBox=new Box(h);all.push(h.pbBox)}return h.pbBox};window.PBBoxOff=function(){all.forEach(function(b){b.off()})};
/* the small score window under the map shows one line of the score at a time: the line that holds the element el */
window.PBLine=function(W,el){if(el.pbOn)return;var K=[].slice.call(W.children);K.forEach(function(x){x.pbOn=false;x.style.display=''});var t=el.offsetTop;
 var keep=K.map(function(x){return Math.abs(x.offsetTop-t)<3});K.forEach(function(x,i){x.pbOn=keep[i];if(!keep[i])x.style.display='none'});
 var p=W.closest('.fw').querySelector('.score')||W.parentNode,m=+(p.dataset.mh||0);if(p.offsetHeight>m){p.dataset.mh=p.offsetHeight;p.style.minHeight=p.offsetHeight+'px'}};
/* where the window stands: at the foot of the screen; at the top when the number just tapped is so low that the window would cover it */
window.PBPlace=function(w,el){w.classList.remove('atop');w.pbTap=el||null};
window.PBSettle=function(w){var e=w.pbTap;if(!e)return;w.pbTap=null;var a=e.getBoundingClientRect(),b=w.getBoundingClientRect();w.classList.toggle('atop',a.bottom>b.top-4&&a.top<b.bottom)};
addEventListener('resize',function(){[].forEach.call(document.querySelectorAll('.fw [data-mh]'),function(p){p.removeAttribute('data-mh');p.style.minHeight=''})});
/* "↑ Map": back to the map from anywhere below it */
document.addEventListener('DOMContentLoaded',up);function up(){var a=document.getElementById('upMap'),m=document.getElementById('map');if(!a||!m||a.pbU)return;a.pbU=1;function f(){var b=m.getBoundingClientRect().bottom;a.hidden=b>0;if(b<150){var w=m.querySelector('.fw.atop');if(w)w.classList.remove('atop')}}
 addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f();a.addEventListener('click',function(e){e.preventDefault();m.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})})}
})();
