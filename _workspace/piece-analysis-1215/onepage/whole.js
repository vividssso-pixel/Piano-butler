/* The whole piece on the long pages (19 Dec 2026): two Play buttons (under the map, and at the end), one map, and the small score window.
   o: {owner(), stop(), play(x, button) the whole from heard beat x, part(s, e, button) heard beats s to e only, strip(i) -> rows of piece i, cur()}.
   A tap on a part or a piece of the map plays it there (her 19 Dec 14:55); the page does not move.
   PBWhole.light(x, text, piece, score beat) every frame; PBWhole.clear() when the sound stops; PBWhole.strips() -> the strip in the open window. */
window.PBTiles=function(rows){var h='';rows.forEach(function(r,i){if(i&&r.sys!==rows[i-1].sys)h+='<span class="sb" aria-hidden="true"></span>';h+='<div class="ex" style="--w:'+r.w+'"><img src="'+r.src+'" width="'+r.w+'" height="'+r.h+'" alt="The score, '+(r.bar===0?'the upbeat':'bar '+r.bar)+'"><div class="lt"></div><div class="ph"></div></div>'});return h};
window.PBStrip=function(W){return{rows:W.pbRows,exs:[].slice.call(W.querySelectorAll('.ex')),h:W}};
/* the box over score beat b: rows[i].bt = [[from, to, left %, width %, big beat from, to, left %, width %], ...] (beats.py) */
window.PBPut=function(S,b,big,word,first,i,late,tag,at,wait){S.forEach(function(s){for(var n=0;n<s.rows.length;n++){var T=s.rows[n].bt;for(var k=0;k<T.length;k++){var t=T[k];if(b>=t[0]-1e-4&&b<t[1]-1e-4){if(s.line&&s.exs[n])PBLine(s.h,s.exs[n]);PBBox(s.h).at(s.exs[n],t[big?4:2],t[big?5:3],word,first,i,late,tag,at,wait);return}}}})};
window.PBSettleSoon=function(w){if(w.pbTap)requestAnimationFrame(function(){PBSettle(w)})};
/* fill a window with the strip of one piece or phrase */
window.PBFill=function(w,key,rows,like){var x=w.querySelector('.exs');if(w.pbKey!==key){w.pbKey=key;PBBox(x).off();x.innerHTML=PBTiles(rows);x.pbRows=rows;x.setAttribute('style',like||'')}w.hidden=false;w.querySelector('.fwX').textContent='■ Stop';var s=PBStrip(x);s.line=true;PBSettleSoon(w);return s};
window.PBWhole=(function(){var q=function(s){return[].slice.call(document.querySelectorAll(s))},id=function(s){return document.getElementById(s)},last='',A=null,O=null,st=[],now=null,old=null;
function win(){var b=O.owner();return b&&b.id==='wplay2'?b.closest('main').querySelectorAll('.fw')[1]:id('map').querySelector('.fw')}
var DM=document.createElement('button'),at=0;DM.id='wpart';   /* the owner while one part plays: the big button stays "Play the whole" */
function part(w){O.part(w._s,w._e,DM);now=old=[w._s,w._e]}
function whole(x,b){if(!now||!O.owner())PBPlace(id('map').querySelector('.fw'));O.play(x,b);now=old=null}
return{init:function(o){if(!id('map'))return;O=o;A=q('#map .wp,#map .wk,#map .ws,#nowbar .mini i');A.forEach(function(e){e._s=+e.getAttribute('data-s');e._e=+e.getAttribute('data-e')});
  ['wplay','wplay2'].forEach(function(k){var b=id(k);b.addEventListener('click',function(){if(o.owner()===b)o.stop();else whole(0,b)})});id('nowX').addEventListener('click',o.stop);
  q('#map .wp,#map .ws').forEach(function(w){w.addEventListener('click',function(){var b=o.owner(),on=b&&/^wp/.test(b.id);if(on&&!now){whole(w._s,b);return}if(on&&now[0]===w._s&&now[1]===w._e){o.stop();return}PBPlace(win(),w);part(w)})});
  q('.fwX').forEach(function(x,n){x.addEventListener('click',function(){var b=o.owner();if(b&&/^wp/.test(b.id))o.stop();else if(!n&&old)part({_s:old[0],_e:old[1]});else whole(at,id(n?'wplay2':'wplay'))})})},
 strips:function(){return st},
 partName:function(x){for(var i=0;i<A.length;i++)if(A[i].classList.contains('ws')&&x>=A[i]._s&&x<A[i]._e)return A[i].getAttribute('data-n');return''},
 light:function(x,t,i){at=x>A[A.length-1]._e-1.2?0:Math.floor(x);A.forEach(function(e){e.classList.toggle('lit',x>=e._s&&x<e._e)});var w=win(),p=O.piece(i),el=document.querySelector('#'+p.id+' .exs');st=[PBFill(w,p.id,p.rows,el?el.getAttribute('style'):'')];
  if(t!==last){last=t;id('nowT').textContent=t;w.querySelector('.fwT').textContent=t;var a=w.querySelector('.fwl');if(a){a.href='#'+p.id;var tg=document.getElementById(p.id),up=tg&&(tg.compareDocumentPosition(w)&4);a.textContent='Read about piece '+(i+1)+(up?' ↑':' ↓')}var nx=O.piece(i+1);if(nx)nx.rows.forEach(function(r){(new Image()).src=r.src})}
  var r=id('map').getBoundingClientRect();if(r.bottom<150)w.classList.remove('atop');id('nowbar').hidden=r.bottom>90&&r.top<innerHeight-120},
 clear:function(){last='';st=[];A.forEach(function(e){e.classList.remove('lit')});q('.fwX').forEach(function(b){b.textContent='▶ Play'});id('nowbar').hidden=true}}})();
/* a click: level 0 the first beat, 1 a big beat, 2 a small beat */
window.PBClick=function(ctx,t,lev,nodes){if(t<ctx.currentTime)return;var o=ctx.createOscillator(),g=ctx.createGain();o.frequency.value=[1500,1100,900][lev];g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime([.2,.11,.045][lev],t+.004);g.gain.exponentialRampToValueAtTime(.0001,t+.05);o.connect(g);g.connect(ctx.destination);o.start(t);o.stop(t+.06);nodes.push(o)};
/* the practice switches Beat, Click, Count, Count-in: the same on every practice page, kept on this device. hosts: the score strips */
window.PBSwitches=function(hosts,change){var S={beat:1,click:1,words:0,count:1},K='pb_practice_switches';try{var v=JSON.parse(localStorage.getItem(K)||'null');if(v)S=Object.assign(S,v)}catch(e){}
 var B=[].slice.call(document.querySelectorAll('[data-tg]'));function paint(){hosts.forEach(function(h){h.classList.toggle('words-on',!!S.words);h.classList.toggle('nobeat',!S.beat)});B.forEach(function(b){b.setAttribute('aria-pressed',S[b.getAttribute('data-tg')]?'true':'false')})}
 B.forEach(function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-tg');S[k]=S[k]?0:1;paint();try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}change(k,!!S[k])})});paint();return S};
