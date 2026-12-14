/* Learn deck: every card face shows a STILL frame of its moving picture; only cards on screen move.
   A card gets a picture from data-pic (the moving .webp) and data-still (its still frame). The still is what loads first;
   when at least half of a card is on screen its <img> switches to the moving picture, and back to the still when it
   leaves. With prefers-reduced-motion, or without IntersectionObserver, the still stays. (14 Dec 2026, held) */
(function () {
  var cards = document.querySelectorAll('.card[data-pic][data-still]');
  if (!cards.length) return;
  var still = false;
  try { still = matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
  [].forEach.call(cards, function (c) {
    var im = document.createElement('img');
    im.className = 'pic'; im.alt = ''; im.decoding = 'async'; im.loading = 'lazy';
    im.src = c.getAttribute('data-still');
    c.classList.add('has-pic'); c.insertBefore(im, c.firstChild);
  });
  if (still || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      var c = e.target, im = c.querySelector('img.pic'); if (!im) return;
      var want = e.isIntersecting && e.intersectionRatio >= 0.5 ? c.getAttribute('data-pic') : c.getAttribute('data-still');
      if (im.getAttribute('src') !== want) im.setAttribute('src', want);
      c.classList.toggle('moving', want === c.getAttribute('data-pic'));
    });
  }, { threshold: [0, 0.5] });
  [].forEach.call(cards, function (c) { io.observe(c); });
})();
