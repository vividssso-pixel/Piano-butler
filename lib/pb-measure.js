/* Piano Butler measuring kit (Library, 5 Dec 2026; board: "The measuring kit", marketing plan rules 1-3, D1).
 * Hidden preview first: only pages that include this file use it; it goes on the repertoire lists only on Sohyun's yes
 * (_workspace/measure-kit-1205.py --go). It needs the site's GA tag (G-D232EW4QWF) already on the page; without gtag it is silent.
 *
 * Events (GA4):
 *   download   {item, from_page, from}   any click on a free download: a link to a .pdf, an <a download>, or [data-pb-item]
 *   band_click {page}                    the quiet band on a repertoire list pointing to Scales and Chords Books 1-2
 *   who_am_i   {role, page}              the one-tap question; role = student | teacher | parent. No free text, no personal data.
 * Every event carries preview:true when the page's address contains "-preview", so test taps can be told apart.
 * Options on the <script> tag: data-band="1" shows the band, data-who="1" asks the question (repertoire list pages only).
 */
(function () {
  var me = document.currentScript || {};
  var opt = function (k) { return me.getAttribute && me.getAttribute('data-' + k) === '1'; };
  var page = location.pathname;
  var preview = page.indexOf('-preview') !== -1;
  var slug = (page.split('/').pop() || 'index').replace(/\.html$/, '').replace(/-preview$/, '');
  function ev(name, params) {
    params = params || {};
    if (preview) params.preview = true;
    try { if (typeof window.gtag === 'function') window.gtag('event', name, params); } catch (e) {}
  }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  var from = (location.search.match(/[?&]from=([\w-]{1,60})/) || [])[1] || '';

  // 1. download: one event for every free download on the page
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href], [data-pb-item]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var isDl = a.hasAttribute('data-pb-item') || a.hasAttribute('download') || /\.pdf(\?|#|$)/i.test(href);
    if (!isDl) return;
    var item = a.getAttribute('data-pb-item') || decodeURIComponent(href.split(/[?#]/)[0].split('/').pop() || 'file');
    ev('download', { item: item.slice(0, 100), from_page: page, from: from });
  }, true);

  if (!opt('band') && !opt('who')) return;

  var css = '.pbm{max-width:56rem;margin:0 auto 18px;font-family:Inter,system-ui,sans-serif;color:#26296b}' +
    '.pbm-who{display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:13px;margin:0 0 10px}' +
    '.pbm-who b{font-weight:600;color:#6b6d93;margin-right:2px}' +
    '.pbm-who button{font:inherit;font-size:13px;font-weight:600;color:#26296b;background:#fff;border:1px solid #d9d7e6;border-radius:999px;padding:4px 12px;cursor:pointer;min-height:32px}' +
    '.pbm-who button:hover{border-color:#26296b}.pbm-who .x{border:0;background:none;color:#8a8cb0;padding:4px 8px;font-size:16px;line-height:1}' +
    '.pbm-band{display:flex;align-items:center;gap:12px;text-decoration:none;color:#26296b;background:#fbf8f0;border:1px solid #e8e1d0;border-left:3px solid #d9482b;border-radius:10px;padding:10px 14px;font-size:14px;line-height:1.4}' +
    '.pbm-band:hover{border-color:#d6d0be;border-left-color:#d9482b;background:#f5f0e3}.pbm-band span{flex:1}.pbm-band small{display:block;color:#6b6d93;font-size:12.5px}' +
    '.pbm-band i{font-style:normal;font-weight:700;color:#c0431f;white-space:nowrap}';

  function build() {
    var box = document.createElement('div'); box.className = 'pbm'; box.setAttribute('data-pbm', '1');
    var st = document.createElement('style'); st.textContent = css; box.appendChild(st);
    if (opt('who') && !store('pb_who_v1')) {
      var w = document.createElement('div'); w.className = 'pbm-who'; w.setAttribute('role', 'group'); w.setAttribute('aria-label', 'Who is visiting');
      var lab = document.createElement('b'); lab.textContent = 'I am a…'; w.appendChild(lab);
      ['student', 'teacher', 'parent'].forEach(function (r) {
        var b = document.createElement('button'); b.type = 'button'; b.textContent = r.charAt(0).toUpperCase() + r.slice(1);
        b.onclick = function () { ev('who_am_i', { role: r, page: slug }); store('pb_who_v1', r); w.textContent = 'Thank you.'; setTimeout(function () { w.remove(); }, 1500); };
        w.appendChild(b);
      });
      var x = document.createElement('button'); x.type = 'button'; x.className = 'x'; x.setAttribute('aria-label', 'Close'); x.textContent = '×';
      x.onclick = function () { store('pb_who_v1', 'closed'); w.remove(); };
      w.appendChild(x); box.appendChild(w);
    }
    if (opt('band')) {
      var a = document.createElement('a'); a.className = 'pbm-band';
      a.href = '/printables/scales-and-chords.html?from=' + encodeURIComponent(slug);
      a.innerHTML = '<span>Free printable: <b>Scales and Chords, Books 1 and 2</b><small>Every major and minor scale and its chords on the keyboard, with fingering for both hands.</small></span><i>Get the PDFs →</i>';
      a.addEventListener('click', function () { ev('band_click', { page: slug }); });
      box.appendChild(a);
    }
    return box;
  }
  // The lists are drawn by React: wait for the header under the title, put the box straight after it, and put it back if a redraw removes it.
  var box = null;
  function place() {
    var root = document.getElementById('root'); if (!root) return;
    var head = root.querySelector('header'); if (!head || !head.parentNode) return;
    if (!box) box = build();
    if (head.nextSibling !== box) head.parentNode.insertBefore(box, head.nextSibling);
  }
  var mo = new MutationObserver(function () { if (!box || !box.isConnected) place(); });
  function start() { place(); var r = document.getElementById('root'); if (r) mo.observe(r, { childList: true, subtree: true }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
