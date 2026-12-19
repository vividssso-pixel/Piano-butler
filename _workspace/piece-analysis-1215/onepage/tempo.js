/* THE READER'S OWN TEMPO (her 19 Dec 14:55): − / + in steps of 1 (hold to run), a slider with a mark at the page's "At speed" tempo, Tap, and two
   presets, Slow and At speed. Every .tempo on the page shows the same number; it is kept for this piece on this device.
   PBTempo({key, full, slow, min, max, change}) -> {get(), set(bpm)}. change(bpm) comes 160 ms after the last move of the slider or the buttons. */
window.PBTempo=function(o){var K='pb_tempo_'+o.key,v=o.slow,t=null,taps=[],H=[].slice.call(document.querySelectorAll('.tempo'));
 function cl(x){return Math.max(o.min,Math.min(o.max,Math.round(x)))}
 try{var s=+localStorage.getItem(K);if(s)v=cl(s)}catch(e){}
 var mk=(o.full-o.min)/(o.max-o.min);
 H.forEach(function(h){h.innerHTML='<div class="tps"><span class="tpl">Speed</span><button type="button" data-tp="'+o.slow+'">Slow<span class="n"> '+o.slow+'</span></button><button type="button" data-tp="'+o.full+'">At speed<span class="n"> '+o.full+'</span></button></div>'+
  '<div class="tpo" role="group" aria-label="Your own speed, in beats a minute"><button type="button" class="tpb" data-d="-1" aria-label="One beat a minute slower">−</button><output aria-live="off"></output><button type="button" class="tpb" data-d="1" aria-label="One beat a minute faster">+</button>'+
  '<span class="tsl"><i style="left:calc(11px + (100% - 22px) * '+mk.toFixed(4)+')"></i><input type="range" min="'+o.min+'" max="'+o.max+'" step="1" aria-label="Speed, beats a minute"></span><button type="button" class="tap" aria-label="Tap the beat to set the speed">Tap</button></div>'});
 function q(s){var r=[];H.forEach(function(h){r=r.concat([].slice.call(h.querySelectorAll(s)))});return r}
 function paint(){q('output').forEach(function(e){e.textContent=v});q('input').forEach(function(e){e.value=v;e.setAttribute('aria-valuetext',v+' beats a minute')});q('[data-tp]').forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.tp===v?'true':'false')});
  [].forEach.call(document.querySelectorAll('[data-my]'),function(b){var x=b.dataset.my+(v===o.slow?'Slow':'My speed')+' ('+v+')'+(b.getAttribute('aria-pressed')==='true'?' ✓':'');b.dataset.label=x;if(!b.classList.contains('on'))b.textContent=x})}
 function set(x,quiet){x=cl(x);var ch=x!==v;v=x;paint();if(!ch||quiet)return;try{localStorage.setItem(K,v)}catch(e){}clearTimeout(t);t=setTimeout(function(){o.change(v)},160)}
 q('[data-tp]').forEach(function(b){b.addEventListener('click',function(){set(+b.dataset.tp)})});
 q('input').forEach(function(e){e.addEventListener('input',function(){set(+e.value)})});
 q('.tpb').forEach(function(b){var a=null,d=+b.dataset.d;function end(){clearTimeout(a);a=null}
  b.addEventListener('pointerdown',function(e){if(e.button)return;end();set(v+d);a=setTimeout(function run(){set(v+d);a=setTimeout(run,70)},420)});
  ['pointerup','pointercancel','pointerleave','blur'].forEach(function(n){b.addEventListener(n,end)});b.addEventListener('contextmenu',function(e){e.preventDefault()});
  b.addEventListener('click',function(e){if(e.detail===0)set(v+d)})});
 function tap(){var n=performance.now();if(taps.length&&n-taps[taps.length-1]>Math.max(2500,75000/o.min))taps=[];taps.push(n);if(taps.length>5)taps.shift();if(taps.length>1)set(60000*(taps.length-1)/(n-taps[0]))}
 q('.tap').forEach(function(b){b.addEventListener('pointerdown',function(e){if(!e.button)tap()});b.addEventListener('click',function(e){if(e.detail===0)tap()})});
 paint();return{get:function(){return v},set:set,paint:paint}};
