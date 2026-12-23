/* Piano Butler measuring kit (Library, 5 Dec 2026; board: "The measuring kit", marketing plan rules 1-3, D1).
 * Hidden preview first: only pages that include this file use it; it goes on the repertoire lists only on Sohyun's yes
 * (_workspace/measure-kit-1205.py --go). It needs the site's GA tag (G-D232EW4QWF) already on the page; without gtag it is silent.
 *
 * Events (GA4):
 *   download   {item, from_page, from}   any click on a free download: a link to a .pdf, an <a download>, or [data-pb-item]
 *   band_click {page, link}              the quiet band on a repertoire list: link = scales (the free book Scales) | scale_finder (10 Dec)
 *   who_am_i   {role, page}              the one-tap question, asked once per visitor (remembered in localStorage);
 *                                        role = student | parent | teacher | other. No free text, no personal data.
 *   sheet_band_click {page, item}        the free sheets band on a repertoire list (10 Dec): item = the sheet's page name
 * Every event carries preview:true when the page's address contains "-preview", so test taps can be told apart.
 * Options on the <script> tag: data-band="1" shows the band, data-who="1" asks the question (repertoire list pages only),
 * data-sheets="1" shows the free sheets that serve this list (its technical work checklist or diploma planner first).
 * The sheets data below is written by _workspace/list-bands-1210/make-bands.py from the inventory; an item shows on a
 * public page only once its own page is open (open:true); held items show only on a preview (-preview or ?preview=1).
 * data-layout="2" (23 Dec, G5 first): the page gives two places, [data-pbm-slot="sheets"] under its filter box and
 * [data-pbm-slot="who"] at the foot of its list. The sheets become ONE line ("Free to print for <data-label>: …") whose
 * last link opens the full list in place; the question moves to the foot. Same events, same names, same fields.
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
  var SHEETS = /*SHEETS-BEGIN*/{"items":{"cadences-and-non-chord-notes":{"open":true,"t":"Cadences and non-chord notes"},"chords-chart":{"open":true,"t":"Chords in a key"},"chromatic-chords":{"open":true,"t":"Chromatic chords"},"diploma-programme-planner-abrsm":{"d":"Works in order, timings with a running total, and the rules from the board’s own syllabus.","open":false,"t":"Recital programme planner"},"diploma-programme-planner-ameb":{"d":"Works in order, timings with a running total, and the rules from the board’s own syllabus.","open":false,"t":"Recital programme planner"},"diploma-programme-planner-trinity":{"d":"Works in order, timings with a running total, and the rules from the board’s own syllabus.","open":false,"t":"Recital programme planner"},"instruments-of-the-orchestra":{"open":true,"t":"Instruments and their ranges"},"intervals-chart":{"open":true,"t":"Intervals"},"inversions-and-figured-bass":{"open":true,"t":"Inversions and figured bass"},"italian-music-terms":{"open":true,"t":"Words for speed and loudness"},"italian-words-for-touch-and-mood":{"open":true,"t":"Words for touch and mood"},"key-signatures-chart":{"open":true,"t":"Keys and key signatures"},"kinds-of-chords":{"open":true,"t":"Chord symbols"},"kinds-of-pieces":{"open":true,"t":"Kinds of pieces"},"movements-and-styles":{"open":true,"t":"Styles in between"},"music-signs-and-symbols":{"open":true,"t":"Signs: bars, repeats, sharps and flats"},"music-signs-dynamics-touch-pedals":{"open":true,"t":"Signs: loud, soft, touch, pedals"},"musical-form":{"open":true,"t":"Form"},"musical-texture":{"open":true,"t":"Texture"},"notes-of-every-scale":{"open":true,"t":"Every scale: the notes"},"notes-rests-and-rhythm":{"open":true,"t":"Notes, rests and rhythm"},"ornaments-chart":{"open":true,"t":"Ornaments"},"periods-of-music":{"open":true,"t":"Periods and composers"},"related-keys-and-modes":{"open":true,"t":"Related keys and transposition"},"scale-fingering-chart":{"open":true,"t":"All 24 scales: the fingers"},"scale-patterns":{"open":true,"t":"Scale patterns"},"staff-and-clefs":{"open":true,"t":"The staff and the clefs"},"technical-work-checklist-grade-1":{"d":"The numbered scales and arpeggios for Grade 1 on one page (1.1-1.11), with lines to write in your technical exercises.","open":true,"t":"AMEB Grade 1 technical work checklist"},"technical-work-checklist-grade-2":{"d":"The numbered scales and arpeggios for Grade 2 on one page (2.1-2.12), with lines to write in your technical exercises.","open":true,"t":"AMEB Grade 2 technical work checklist"},"technical-work-checklist-grade-3":{"d":"The numbered scales and arpeggios for Grade 3 on one page (3.1-3.13), with lines to write in your technical exercises.","open":true,"t":"AMEB Grade 3 technical work checklist"},"technical-work-checklist-grade-4":{"d":"The numbered scales and arpeggios for Grade 4 on one page (4.1-4.20), with lines to write in your technical exercises.","open":true,"t":"AMEB Grade 4 technical work checklist"},"technical-work-checklist-grade-5":{"d":"The numbered scales and arpeggios for Grade 5 on one page (5.1-5.18), with lines to write in your technical exercises.","open":true,"t":"AMEB Grade 5 technical work checklist"},"technical-work-checklist-grade-6":{"d":"The numbered scales and arpeggios for Grade 6 on one page (6.1-6.23), with lines to write in your technical exercises.","open":true,"t":"AMEB Grade 6 technical work checklist"},"technical-work-checklist-grade-7":{"d":"The numbered scales and arpeggios for Grade 7 on one page (7.1-7.22), with lines to write in your technical exercises.","open":true,"t":"AMEB Grade 7 technical work checklist"},"technical-work-checklist-grade-8":{"d":"The numbered scales and arpeggios for Grade 8 on one page (8.1-8.27), with lines to write in your technical exercises.","open":true,"t":"AMEB Grade 8 technical work checklist"},"technical-work-checklist-preliminary":{"d":"The numbered scales and arpeggios for Preliminary on one page (P.1-P.8), with lines to write in your technical exercises.","open":true,"t":"AMEB Preliminary technical work checklist"},"time-signatures-chart":{"open":true,"t":"Time signatures"}},"lists":{"piano-repertoire_abrsm_frsm":{"lead":"diploma-programme-planner-abrsm","more":[]},"piano-repertoire_abrsm_lrsm":{"lead":"diploma-programme-planner-abrsm","more":[]},"piano-repertoire_amusa":{"lead":"diploma-programme-planner-ameb","more":["music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","related-keys-and-modes","italian-music-terms","italian-words-for-touch-and-mood","musical-form","musical-texture","kinds-of-pieces","periods-of-music","movements-and-styles"]},"piano-repertoire_certp":{"lead":"diploma-programme-planner-ameb","more":["staff-and-clefs","notes-rests-and-rhythm","time-signatures-chart","music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","key-signatures-chart","related-keys-and-modes","italian-music-terms","italian-words-for-touch-and-mood","musical-form","musical-texture","kinds-of-pieces","periods-of-music","movements-and-styles"]},"piano-repertoire_g1":{"lead":"technical-work-checklist-grade-1","more":["scale-fingering-chart","staff-and-clefs","notes-rests-and-rhythm","time-signatures-chart","music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","key-signatures-chart","scale-patterns","notes-of-every-scale","italian-music-terms","italian-words-for-touch-and-mood","kinds-of-pieces"]},"piano-repertoire_g2":{"lead":"technical-work-checklist-grade-2","more":["scale-fingering-chart","staff-and-clefs","notes-rests-and-rhythm","time-signatures-chart","music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","key-signatures-chart","related-keys-and-modes","scale-patterns","notes-of-every-scale","italian-music-terms","italian-words-for-touch-and-mood","kinds-of-pieces"]},"piano-repertoire_g3":{"lead":"technical-work-checklist-grade-3","more":["scale-fingering-chart","staff-and-clefs","notes-rests-and-rhythm","time-signatures-chart","music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","key-signatures-chart","related-keys-and-modes","scale-patterns","notes-of-every-scale","italian-music-terms","italian-words-for-touch-and-mood","kinds-of-pieces"]},"piano-repertoire_g4":{"lead":"technical-work-checklist-grade-4","more":["scale-fingering-chart","staff-and-clefs","notes-rests-and-rhythm","time-signatures-chart","music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","key-signatures-chart","related-keys-and-modes","scale-patterns","notes-of-every-scale","italian-music-terms","italian-words-for-touch-and-mood","kinds-of-pieces"]},"piano-repertoire_g5":{"lead":"technical-work-checklist-grade-5","more":["scale-fingering-chart","staff-and-clefs","notes-rests-and-rhythm","time-signatures-chart","music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","key-signatures-chart","related-keys-and-modes","scale-patterns","notes-of-every-scale","italian-music-terms","italian-words-for-touch-and-mood","musical-form","musical-texture","kinds-of-pieces","periods-of-music","movements-and-styles"]},"piano-repertoire_g6":{"lead":"technical-work-checklist-grade-6","more":["scale-fingering-chart","staff-and-clefs","notes-rests-and-rhythm","time-signatures-chart","music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","key-signatures-chart","related-keys-and-modes","scale-patterns","notes-of-every-scale","chords-chart","inversions-and-figured-bass","kinds-of-chords","italian-music-terms","italian-words-for-touch-and-mood","musical-form","musical-texture","kinds-of-pieces","periods-of-music","movements-and-styles"]},"piano-repertoire_g7":{"lead":"technical-work-checklist-grade-7","more":["scale-fingering-chart","staff-and-clefs","notes-rests-and-rhythm","time-signatures-chart","music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","key-signatures-chart","related-keys-and-modes","scale-patterns","notes-of-every-scale","chords-chart","inversions-and-figured-bass","kinds-of-chords","italian-music-terms","italian-words-for-touch-and-mood","musical-form","musical-texture","kinds-of-pieces","periods-of-music","movements-and-styles"]},"piano-repertoire_g8":{"lead":"technical-work-checklist-grade-8","more":["scale-fingering-chart","staff-and-clefs","notes-rests-and-rhythm","time-signatures-chart","music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","key-signatures-chart","related-keys-and-modes","scale-patterns","notes-of-every-scale","chords-chart","inversions-and-figured-bass","kinds-of-chords","italian-music-terms","italian-words-for-touch-and-mood","musical-form","musical-texture","kinds-of-pieces","periods-of-music","movements-and-styles"]},"piano-repertoire_lmusa":{"lead":"diploma-programme-planner-ameb","more":["music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","related-keys-and-modes","italian-music-terms","italian-words-for-touch-and-mood","musical-form","musical-texture","kinds-of-pieces","periods-of-music","movements-and-styles"]},"piano-repertoire_prelim":{"lead":"technical-work-checklist-preliminary","more":["scale-fingering-chart","staff-and-clefs","notes-rests-and-rhythm","time-signatures-chart","music-signs-and-symbols","music-signs-dynamics-touch-pedals","ornaments-chart","key-signatures-chart","scale-patterns","notes-of-every-scale","italian-music-terms","italian-words-for-touch-and-mood","kinds-of-pieces"]},"piano-repertoire_trinity_atcl":{"lead":"diploma-programme-planner-trinity","more":[]},"piano-repertoire_trinity_ftcl":{"lead":"diploma-programme-planner-trinity","more":[]},"piano-repertoire_trinity_ltcl":{"lead":"diploma-programme-planner-trinity","more":[]}}}/*SHEETS-END*/;
  var showHeld = preview || /[?&]preview=1(&|$)/.test(location.search);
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

  if (!opt('band') && !opt('who') && !opt('sheets')) return;

  var css = '.pbm{max-width:56rem;margin:0 auto 18px;font-family:Inter,system-ui,sans-serif;color:#26296b}' +
    '.pbm-who{display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:13px;margin:0 0 10px}' +
    '.pbm-who b{font-weight:600;color:#6b6d93;margin-right:2px}' +
    '.pbm-who button{font:inherit;font-size:13px;font-weight:600;color:#26296b;background:#fff;border:1px solid #d9d7e6;border-radius:999px;padding:4px 12px;cursor:pointer;min-height:32px}' +
    '.pbm-who button:hover{border-color:#26296b}.pbm-who .x{border:0;background:none;color:#8a8cb0;padding:4px 8px;font-size:16px;line-height:1}' +
    '.pbm-band{display:flex;align-items:center;gap:12px;text-decoration:none;color:#26296b;background:#fbf8f0;border:1px solid #e8e1d0;border-left:3px solid #d9482b;border-radius:10px;padding:10px 14px;font-size:14px;line-height:1.4}' +
    '.pbm-band:hover{border-color:#d6d0be;border-left-color:#d9482b;background:#f5f0e3}.pbm-band span{flex:1}.pbm-band small{display:block;color:#6b6d93;font-size:12.5px}' +
    '.pbm-band i{font-style:normal;font-weight:700;color:#c0431f;white-space:nowrap}' +
    '.pbm-sf{display:inline-block;margin:6px 0 0 2px;font-size:13px;color:#6b6d93;text-decoration:none;min-height:24px}.pbm-sf b{color:#26296b}.pbm-sf:hover b{text-decoration:underline}' +
    '.pbm-sh{margin-top:8px}.pbm-more{margin:8px 0 0;font-size:13px;line-height:1.9;color:#6b6d93}' +
    '.pbm-more summary{display:list-item;font-weight:600;cursor:pointer;min-height:28px;list-style-position:inside}' +
    '.pbm-more a{display:inline-block;color:#26296b;text-decoration:none;background:#fff;border:1px solid #e3dfd2;border-radius:999px;padding:1px 10px;margin:0 4px 4px 0;font-size:12.5px;line-height:1.7}' +
    '.pbm-more a:hover{border-color:#26296b}' +
    '@media (max-width:480px){.pbm-band{flex-wrap:wrap;gap:4px 12px}.pbm-band i{margin-left:auto}.pbm-who{gap:4px}.pbm-who button{padding:4px 9px;font-size:12.5px}.pbm-who .x{padding:4px 4px}}';

  // The free sheets for this list: lead sheet as a band, the others as small links under it.
  function sheetsBox() {
    var l = SHEETS.lists && SHEETS.lists[slug]; if (!l) return null;
    var vis = function (p) { var it = SHEETS.items[p]; return it && (it.open || showHeld) ? it : null; };
    var lead = vis(l.lead), more = (l.more || []).filter(vis);
    if (!lead && !more.length) return null;
    var href = function (p) { return '/printables/' + p + '.html?from=' + encodeURIComponent(slug); };
    var track = function (a, p) { a.addEventListener('click', function () { ev('sheet_band_click', { page: slug, item: p }); }); };
    var wrap = document.createElement('div'); wrap.className = 'pbm-sh';
    if (lead) {
      var a = document.createElement('a'); a.className = 'pbm-band'; a.href = href(l.lead);
      var s = document.createElement('span'); s.appendChild(document.createTextNode('Free printable: '));
      var b = document.createElement('b'); b.textContent = lead.t; s.appendChild(b);
      var sm = document.createElement('small'); sm.textContent = lead.d || ''; s.appendChild(sm);
      var i = document.createElement('i'); i.textContent = 'Get the sheet \u2192';
      a.appendChild(s); a.appendChild(i); track(a, l.lead); wrap.appendChild(a);
    }
    if (more.length) {
      // On a phone the small links fold away under one line, so the list itself stays near the top.
      var p = document.createElement('details'); p.className = 'pbm-more';
      try { p.open = !window.matchMedia('(max-width:640px)').matches; } catch (e) { p.open = true; }
      var lab = document.createElement('summary'); lab.textContent = (lead ? 'More free sheets for this list' : 'Free sheets for this list') + ' (' + more.length + ')'; p.appendChild(lab);
      l.more.forEach(function (k) {
        var it = vis(k); if (!it) return;
        var m = document.createElement('a'); m.href = href(k); m.textContent = it.t; track(m, k); p.appendChild(m);
      });
      wrap.appendChild(p);
    }
    return wrap;
  }

  function build() {
    var box = document.createElement('div'); box.className = 'pbm'; box.setAttribute('data-pbm', '1');
    var st = document.createElement('style'); st.textContent = css; box.appendChild(st);
    if (opt('who') && !store('pb_who_v1')) {
      var w = document.createElement('div'); w.className = 'pbm-who'; w.setAttribute('role', 'group'); w.setAttribute('aria-label', 'Who is visiting');
      var lab = document.createElement('b'); lab.textContent = 'I am a…'; w.appendChild(lab);
      ['student', 'parent', 'teacher', 'other'].forEach(function (r) {
        var b = document.createElement('button'); b.type = 'button'; b.textContent = r.charAt(0).toUpperCase() + r.slice(1);
        b.onclick = function () { ev('who_am_i', { role: r, page: slug }); store('pb_who_v1', r); w.textContent = 'Thank you.'; setTimeout(function () { w.remove(); }, 1500); };
        w.appendChild(b);
      });
      var x = document.createElement('button'); x.type = 'button'; x.className = 'x'; x.setAttribute('aria-label', 'Close'); x.textContent = '×';
      x.onclick = function () { store('pb_who_v1', 'closed'); w.remove(); };
      w.appendChild(x); box.appendChild(w);
    }
    if (opt('band')) {
      // Only what is public today: the free book Scales (Books & Sheets) and the Scale finder (Learn & Practise).
      var a = document.createElement('a'); a.className = 'pbm-band';
      a.href = '/printables/scales.html?from=' + encodeURIComponent(slug);
      a.innerHTML = '<span>Free printable: <b>Scales</b><small>Every major and minor scale on the keyboard, with fingering for both hands.</small></span><i>Get the PDF \u2192</i>';
      a.addEventListener('click', function () { ev('band_click', { page: slug, link: 'scales' }); });
      box.appendChild(a);
      var f = document.createElement('a'); f.className = 'pbm-sf';
      f.href = '/drills.html?tool=scale-finder&from=repertoire';
      f.innerHTML = 'Hear any scale and see its fingers: <b>Scale finder</b> \u2192';
      f.addEventListener('click', function () { ev('band_click', { page: slug, link: 'scale_finder' }); });
      box.appendChild(f);
    }
    if (opt('sheets')) { var sh = sheetsBox(); if (sh) box.appendChild(sh); }
    return box;
  }
  // ---- layout 2: one line under the filters, the question at the foot of the list
  var L2 = !!(me.getAttribute && me.getAttribute('data-layout') === '2');
  var css2 = '.pbm2{font-family:Inter,system-ui,sans-serif;color:#26296b;font-size:15px;line-height:1.5}' +
    '.pbm2-line{margin:0}.pbm2-line b{font-weight:700}' +
    '.pbm2 a,.pbm2 button.pbm2-btn{color:#26296b;font:inherit;font-weight:600;text-decoration:underline;text-decoration-color:#b3b5cf;text-underline-offset:3px;background:none;border:0;padding:6px 0;margin:0;cursor:pointer;display:inline-block;min-height:32px}' +
    '.pbm2 a:hover,.pbm2 button.pbm2-btn:hover{text-decoration-color:#26296b}' +
    '.pbm2 .dot{color:#8a8cb0;margin:0 7px}' +
    '.pbm2-more{margin:6px 0 0;padding:12px 14px;background:#fff;border:1px solid #e8e1d0;border-radius:12px}' +
    '.pbm2-more a.chip{text-decoration:none;background:#fff;border:1px solid #d6d7e8;border-radius:999px;padding:3px 12px;margin:0 6px 6px 0;font-size:13.5px;min-height:0;line-height:1.7}' +
    '.pbm2-more a.chip:hover{border-color:#26296b}.pbm2-more .sf{display:block;margin-top:4px;font-size:14px;font-weight:400;text-decoration:none;color:#6b6d93}.pbm2-more .sf b{color:#26296b;text-decoration:underline;text-decoration-color:#b3b5cf;text-underline-offset:3px}' +
    '.pbm2-who{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-size:14px;color:#6b6d93;padding:14px 0 0;border-top:1px solid #e8e1d0}' +
    '.pbm2-who b{font-weight:600;margin-right:2px}' +
    '.pbm2-who button{font:inherit;font-weight:600;color:#26296b;background:#fff;border:1px solid #d6d7e8;border-radius:999px;padding:6px 14px;cursor:pointer;min-height:36px}' +
    '.pbm2-who button:hover{border-color:#26296b}.pbm2-who .x{border:0;background:none;color:#8a8cb0;padding:6px 8px;font-size:18px;line-height:1}' +
    '@media (max-width:560px){.pbm2 .dot{display:none}.pbm2-line b{display:block}.pbm2-line a,.pbm2-line button.pbm2-btn{margin-right:20px}}';
  function mk(tag, cls, text) { var x = document.createElement(tag); if (cls) x.className = cls; if (text != null) x.textContent = text; return x; }
  function line2() {
    var label = (me.getAttribute && me.getAttribute('data-label')) || 'this list';
    var l = (opt('sheets') && SHEETS.lists && SHEETS.lists[slug]) || {};
    var vis = function (p) { var it = SHEETS.items[p]; return it && (it.open || showHeld) ? it : null; };
    var lead = l.lead && vis(l.lead) ? l.lead : null, more = (l.more || []).filter(vis);
    if (!lead && !more.length && !opt('band')) return null;
    var href = function (p) { return '/printables/' + p + '.html?from=' + encodeURIComponent(slug); };
    var box = mk('div', 'pbm2'); box.setAttribute('data-pbm', '1');
    var st = mk('style'); st.textContent = css2; box.appendChild(st);
    var line = mk('p', 'pbm2-line'); line.appendChild(mk('b', '', (lead || more.length) ? 'Free to print for ' + label + ': ' : 'Scales: '));   // no sheets mapped: only the Scales book and the Scale finder (her 23 Dec 10:42)
    var n = 0, add = function (node) { if (n++) line.appendChild(mk('span', 'dot', '\u00b7')); line.appendChild(node); };
    if (lead) {
      var a = mk('a', '', /^technical-work-checklist/.test(lead) ? 'Technical work checklist' : SHEETS.items[lead].t); a.href = href(lead);
      a.addEventListener('click', function () { ev('sheet_band_click', { page: slug, item: lead }); }); add(a);
    }
    var sf = function () {
      var f = mk('a', 'sf'); f.href = '/drills.html?tool=scale-finder&from=repertoire';
      f.innerHTML = 'Hear any scale and see its fingers: <b>Scale finder</b> \u2192';
      f.addEventListener('click', function () { ev('band_click', { page: slug, link: 'scale_finder' }); }); return f;
    };
    if (opt('band')) {
      var sc = mk('a', '', 'Scales book'); sc.href = '/printables/scales.html?from=' + encodeURIComponent(slug);
      sc.addEventListener('click', function () { ev('band_click', { page: slug, link: 'scales' }); }); add(sc);
    }
    box.appendChild(line);
    if (!more.length && opt('band')) {   // sfLine: nothing to open, so the Scale finder is a link in the line
      var f2 = mk('a', '', 'Scale finder'); f2.href = '/drills.html?tool=scale-finder&from=repertoire';
      f2.addEventListener('click', function () { ev('band_click', { page: slug, link: 'scale_finder' }); }); add(f2);
    } else if (more.length) {
      var panel = mk('div', 'pbm2-more'); panel.hidden = true; panel.id = 'pbm2-more';
      more.forEach(function (k) { var m = mk('a', 'chip', SHEETS.items[k].t); m.href = href(k); m.addEventListener('click', function () { ev('sheet_band_click', { page: slug, item: k }); }); panel.appendChild(m); });
      if (opt('band')) panel.appendChild(sf());
      var btn = mk('button', 'pbm2-btn', more.length ? more.length + ' more sheet' + (more.length === 1 ? '' : 's') + ' \u2192' : 'Scale finder \u2192');
      btn.type = 'button'; btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-controls', 'pbm2-more');
      btn.onclick = function () { panel.hidden = !panel.hidden; btn.setAttribute('aria-expanded', panel.hidden ? 'false' : 'true'); };
      add(btn); box.appendChild(panel);
    }
    return box;
  }
  function who2() {
    if (!opt('who') || store('pb_who_v1')) return null;
    var box = mk('div', 'pbm2'); box.setAttribute('data-pbm', '1');
    var st = mk('style'); st.textContent = css2; box.appendChild(st);
    var w = mk('div', 'pbm2-who'); w.setAttribute('role', 'group'); w.setAttribute('aria-label', 'Who is visiting');
    w.appendChild(mk('b', '', 'I am a\u2026'));
    ['student', 'parent', 'teacher', 'other'].forEach(function (r) {
      var b = mk('button', '', r.charAt(0).toUpperCase() + r.slice(1)); b.type = 'button';
      b.onclick = function () { ev('who_am_i', { role: r, page: slug }); store('pb_who_v1', r); w.textContent = 'Thank you.'; setTimeout(function () { box.remove(); whoDone = true; }, 1500); };
      w.appendChild(b);
    });
    var x = mk('button', 'x', '\u00d7'); x.type = 'button'; x.setAttribute('aria-label', 'Close');
    x.onclick = function () { store('pb_who_v1', 'closed'); box.remove(); whoDone = true; };
    w.appendChild(x); box.appendChild(w); return box;
  }
  var box2 = null, boxWho = null, whoDone = false;
  function place2() {
    var root = document.getElementById('root'); if (!root) return;
    var a = root.querySelector('[data-pbm-slot="sheets"]'), b = root.querySelector('[data-pbm-slot="who"]');
    if (a) { if (!box2) box2 = line2(); if (box2 && box2.parentNode !== a) a.appendChild(box2); }
    if (b && !whoDone) { if (!boxWho) boxWho = who2(); if (boxWho && boxWho.parentNode !== b) b.appendChild(boxWho); }
  }
  if (L2) {
    var mo2 = new MutationObserver(function () { if (!box2 || !box2.isConnected || (boxWho && !whoDone && !boxWho.isConnected)) place2(); });
    var start2 = function () { place2(); var r = document.getElementById('root'); if (r) mo2.observe(r, { childList: true, subtree: true }); };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start2); else start2();
    return;
  }
  // The lists are drawn by React: wait for the header under the title, put the box straight after it, and put it back if a redraw removes it.
  var box = null;
  function place() {
    var root = document.getElementById('root'); if (!root) return;
    // Most lists have a <header>; the ABRSM grade lists have none: there the title row (the h1's flex row) is the anchor.
    var h1 = root.querySelector('h1');
    var head = root.querySelector('header') || (h1 && h1.closest && h1.closest('.justify-between'));
    if (!head || !head.parentNode) return;
    if (!box) box = build();
    if (head.nextSibling !== box) head.parentNode.insertBefore(box, head.nextSibling);
  }
  var mo = new MutationObserver(function () { if (!box || !box.isConnected) place(); });
  function start() { place(); var r = document.getElementById('root'); if (r) mo.observe(r, { childList: true, subtree: true }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
