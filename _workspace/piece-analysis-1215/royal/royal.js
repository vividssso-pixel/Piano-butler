/* The royal clips: a recorded scene under the score it talks about. While it plays, the words light line by line and the notes light on the score. It never plays over the page's
   own music: either one stops the other. D.royal = {clips:[{lines:[[from,to]],notes:[[from,to,note id]]}]}. pbRoyal = the clip that plays now (the checks read it). */
(function(){var now=null,red=matchMedia('(prefers-reduced-motion: reduce)').matches;window.pbRoyal=function(){return now};
[].forEach.call(document.querySelectorAll('.ry'),function(R){var C=D.royal[+R.dataset.r],a=R.querySelector('audio'),b=R.querySelector('.btn'),L=[].slice.call(R.querySelectorAll('.ryw li')),W=R.querySelector('.ryw'),t0=b.textContent,S=R.closest('.piece'),last=-1,lit=[];
 if(C.strip){var s=document.createElement('div');s.className='score rys';C.strip.forEach(function(k){D.joins[k].forEach(function(l){var d=document.createElement('div');d.className='sl';d.style.width=l.w+'%';d.innerHTML=l.svg+l.bars.map(function(x){return'<i style="left:'+x[1]+'%">'+D.label[x[0]]+'</i>'}).join('');s.appendChild(d)})});R.insertBefore(s,W)}
 var H=C.notes.map(function(n){return[].slice.call((C.strip?R:S).querySelectorAll('.score [data-h="'+n[2]+'"]'))});
 function off(){if(now!==a)return;now=null;document.body.classList.remove('ry-on');b.textContent=t0;b.classList.remove('on');L.forEach(function(l){l.classList.remove('on')});H.forEach(function(h){h.forEach(function(e){e.classList.remove('lit')})});lit=[];last=-1}
 function stop(){a.pause();off()}a.pbStop=stop;
 function tick(){if(now!==a)return;if((window.pbCur&&pbCur())||document.querySelector('.gplay.on')){stop();return}var t=a.currentTime,k=-1;C.lines.forEach(function(x,i){if(t>=x[0]&&t<x[1])k=i});
  if(k!==last){if(last>=0)L[last].classList.remove('on');last=k;if(k>=0){var l=L[k];l.classList.add('on');var y=l.offsetTop-Math.max(0,Math.min(W.clientHeight*.35,W.clientHeight-l.offsetHeight-2));if(red)W.scrollTop=y;else W.scrollTo({top:y,behavior:'smooth'})}}
  var want={};C.notes.forEach(function(n){if(t>=n[0]&&t<n[1])want[n[2]]=1});C.notes.forEach(function(n,i){var on=!!want[n[2]];if(on!==!!lit[n[2]+'/'+i]){lit[n[2]+'/'+i]=on;H[i].forEach(function(e){e.classList.toggle('lit',on)})}});
  requestAnimationFrame(tick)}
 b.addEventListener('click',function(){if(now===a){stop();return}if(now)now.pbStop();if(window.pbStop)pbStop();var g=document.querySelector('.gplay.on');if(g)g.click();
  now=a;document.body.classList.add('ry-on');b.style.minWidth=b.offsetWidth+'px';b.textContent='■ Stop';b.classList.add('on');W.scrollTop=0;a.currentTime=0;var p=a.play();if(p&&p.catch)p.catch(function(){off()});pbEv(D.ev+'_royal',{clip:+R.dataset.r+1});requestAnimationFrame(tick)});
 a.addEventListener('ended',off);a.addEventListener('pause',function(){if(!a.ended&&now===a)off()})})})();
