/* Piano Butler page frame: fit the staff title to its column (15 Dec 2026, sample).
   The staff space shrinks with the title until the title fits beside two spaces of staff on each side;
   below the smallest size (a 22 px title) the title wraps instead. Never clipped. */
(function(){
  function fit(t){
    var h=t.querySelector('h1'); if(!h) return;
    t.classList.remove('pbf-multi'); t.style.removeProperty('--s');
    var s=parseFloat(getComputedStyle(t).getPropertyValue('--s'))||12, min=22/3.8;
    for(var i=0;i<40;i++){
      var room=t.clientWidth-4*s;          /* stub 2 s + fill at least 2 s */
      if(h.scrollWidth<=room) return;
      s=Math.max(min,s*room/h.scrollWidth-0.05);
      t.style.setProperty('--s',s.toFixed(2)+'px');
      if(s<=min){ if(h.scrollWidth>t.clientWidth-4*s) t.classList.add('pbf-multi'); return; }
    }
  }
  function all(){ var l=document.querySelectorAll('.pbf-title'); for(var i=0;i<l.length;i++) fit(l[i]); }
  all();
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(all);
  var r; addEventListener('resize',function(){ clearTimeout(r); r=setTimeout(all,60); });
})();
