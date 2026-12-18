/* The whole piece on the long pages (19 Dec 2026): two Play buttons (under the map, and at the end), one map. The page's engine calls
   PBWhole.init once, PBWhole.light(x, text, message) every frame with the heard beat x, and PBWhole.clear() when the sound stops. */
window.PBWhole=(function(){var q=function(s){return[].slice.call(document.querySelectorAll(s))},id=function(s){return document.getElementById(s)},last='',A=null;
function on(){q('.wp,.wk,.ws,#nowbar .mini i').forEach(function(e){e._s=+e.getAttribute('data-s');e._e=+e.getAttribute('data-e')})}
return{init:function(o){if(!id('map'))return;A=q('#map .wp,#map .wk,#map .ws,#nowbar .mini i');on();
  ['wplay','wplay2'].forEach(function(k){var b=id(k);b.addEventListener('click',function(){if(o.owner()===b)o.stop();else o.play(0,b)})});id('nowX').addEventListener('click',o.stop);
  q('#map .wp').forEach(function(w){w.addEventListener('click',function(){var b=o.owner();if(b&&/^wplay/.test(b.id)){o.play(w._s,b);return}
   var t=id(w.getAttribute('data-go'));if(t)t.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})})})},
 part:function(x){for(var i=0;i<A.length;i++)if(A[i].classList.contains('ws')&&x>=A[i]._s&&x<A[i]._e)return A[i].getAttribute('data-n');return''},
 light:function(x,t){A.forEach(function(e){e.classList.toggle('lit',x>=e._s&&x<e._e)});if(t!==last){last=t;id('now').textContent=t;id('nowT').textContent=t}
  var r=id('map').getBoundingClientRect();id('nowbar').hidden=r.bottom>90&&r.top<innerHeight-120},
 clear:function(){last='';A.forEach(function(e){e.classList.remove('lit')});id('now').textContent='';id('nowbar').hidden=true}}})();
/* the beat row: where it stands for the button that plays */
window.PBHosts=function(owner){if(!owner)return[];if(/^wplay/.test(owner.id))return[].slice.call(document.querySelectorAll('.beat.bw'));var p=owner.closest&&owner.closest('.pc'),b=p&&p.querySelector('.beat');return b?[b]:[]};
/* a click: level 0 the first beat, 1 a big beat, 2 a small beat */
window.PBClick=function(ctx,t,lev,nodes){if(t<ctx.currentTime)return;var o=ctx.createOscillator(),g=ctx.createGain();o.frequency.value=[1500,1100,900][lev];g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime([.2,.11,.045][lev],t+.004);g.gain.exponentialRampToValueAtTime(.0001,t+.05);o.connect(g);g.connect(ctx.destination);o.start(t);o.stop(t+.06);nodes.push(o)};
/* the practice switches Beat, Click, Count, Count-in: the same on every practice page, kept on this device */
window.PBSwitches=function(row,change){var S={beat:1,click:1,words:0,count:1},K='pb_practice_switches';try{var v=JSON.parse(localStorage.getItem(K)||'null');if(v)S=Object.assign(S,v)}catch(e){}
 var B=[].slice.call(document.querySelectorAll('[data-tg]'));function paint(){row.classList.toggle('nowords',!S.words);row.classList.toggle('nosq',!S.beat);row.hidden=!S.beat&&!S.words;B.forEach(function(b){b.setAttribute('aria-pressed',S[b.getAttribute('data-tg')]?'true':'false')})}
 B.forEach(function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-tg');S[k]=S[k]?0:1;paint();try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}change(k,!!S[k])})});paint();return S};
