/* Piano Butler: two small helpers for the repertoire list pages and the home search (her 27 Dec 2026). Loaded in <head>, no defer.
   1. window.pbWho(composer): the name to search for. The surname alone, as before, unless other people on the site share it:
      then "C.P.E. BACH", "Clara SCHUMANN". Where one of them is the usual one (J.S. Bach, W.A. Mozart), that one stays the bare
      surname, so videos already saved keep working.
   2. On a narrow screen the row of grades slides so that the page's own grade is in view. */
(function () {
  // surname: null = always say who; a pattern = this one is the usual one and stays bare
  var S = { ADAMS: 0, 'ALBÉNIZ': /^I/, ARNOLD: /^M/, BACH: /^J\. ?S/, BAILEY: /^K/, BENDA: /^G/, BERG: /^A/, BERLIN: /^I/, BOULANGER: 0, BRIDGE: /^F/,
    BROWN: 0, BULLARD: 0, CARMICHAEL: /^H/, CARR: 0, CHEN: 0, COWAN: 0, FISCHER: 0, GOLDSTON: 0, HARVEY: 0, HENLEY: 0, HILL: 0, HOLST: /^G/, JONES: 0,
    KERN: /^J/, LEMOINE: /^H/, MARTIN: 0, MATTHEWS: 0, MILLER: 0, MOHRS: 0, MOZART: /^W/, OLSON: 0, PACHULSKI: 0, PETERSON: /^O/, PRICE: /^F/,
    SCARLATTI: /^D/, SCHMIDT: 0, SCHUMANN: /^R/, SMITH: 0, STRAUSS: 0, TAN: 0, WALKER: 0, WEDGWOOD: /^P/, WILD: 0, WILLIAMS: 0, WRIGHT: 0 };
  var FULL = { 'SCHUMANN C.': 'Clara', 'MOZART L.': 'Leopold', 'SCARLATTI A.': 'Alessandro', 'STRAUSS R.': 'Richard', 'PRICE F.': 'Florence' };
  window.pbWho = function (c) {
    c = String(c || ''); var i = c.indexOf(','), sur = (i < 0 ? c : c.slice(0, i)).trim();
    if (i < 0 || !Object.prototype.hasOwnProperty.call(S, sur)) return sur;
    var first = c.slice(i + 1).split(/\barr\b|\(|\band\b|[\/&,]/)[0].trim(), usual = S[sur];
    if (!first || (usual && usual.test(first))) return sur;
    return (FULL[sur + ' ' + first] || first) + ' ' + sur;
  };

  if (!/piano-repertoire/.test(location.pathname)) return;
  var n = 0, t = setInterval(function () {
    var lab = null, sp = document.getElementsByTagName('span');
    for (var i = 0; i < sp.length && !lab; i++) if (/^(AMEB|ABRSM|Trinity) grades$/.test(sp[i].textContent)) lab = sp[i];
    if (!lab) { if (++n > 80) clearInterval(t); return; }
    clearInterval(t);
    var row = lab.parentNode, kids = row.children, cur = null;
    for (var j = 0; j < kids.length; j++) if (kids[j] !== lab && kids[j].tagName === 'SPAN') cur = kids[j];
    if (!cur || row.scrollWidth <= row.clientWidth) return;
    var a = row.getBoundingClientRect(), b = cur.getBoundingClientRect();
    if (b.right > a.right - 8 || b.left < a.left) row.scrollLeft += b.left - a.left - (a.width - b.width) / 2;
  }, 150);
})();
