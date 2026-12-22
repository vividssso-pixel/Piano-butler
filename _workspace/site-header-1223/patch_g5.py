#!/usr/bin/env python3
"""STEP 1 (her 23 Dec 2026 00:07; claude/design-audit-2026-12-23.md): the shared header and the new top on the G5 list page.
Run from the repo root. Exact-once; a second run stops. Piece data, <title>, description, canonical and <noscript> untouched."""
import io, sys
p = "G5/piano-repertoire_g5.html"; s = io.open(p, encoding="utf8").read()
if "pb-header.css" in s: sys.exit("STOP: already applied")
def once(a, b, what):
    global s
    if s.count(a) != 1: sys.exit("STOP: %s found %d times" % (what, s.count(a)))
    s = s.replace(a, b)
def cut(a, b):
    i = s.index(a); j = s.index(b, i); return s[i:j]
HEADER = ('<header class="pbh"><div class="pbh-in"><a class="pbh-logo" href="/"><svg viewBox="0 0 40 24" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a>'
          '<nav class="pbh-nav" aria-label="Site"><a class="on" href="/">Find pieces</a><a href="/practise.html">Learn &amp; Practise</a><a href="/printables.html">Books &amp; Sheets</a></nav></div></header>\n')
once('<style id="pb-staff-theme">', '<link rel="stylesheet" href="../lib/pb-header.css?v=1223a">\n<style id="pb-staff-theme">', "head")
once('    <div id="root"></div>', '    ' + HEADER + '    <div id="root"></div>', "root")
A = '                    <header className="mb-8 flex flex-wrap items-start justify-between gap-3">'
B = '                    <div className="space-y-2">'
assert s.count(A) == 1 and s.count(B) == 1
grades = cut('                    <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar mb-6">', '                    <div className="sticky top-4 z-20 mb-8">')
toggle = cut('                            {/* General / Leisure toggle */}', '                            {/* List tabs */}')
collab = cut('                            {activeList === "Collab" && <p', '                            {/* Era filter chips */}')
eras = cut('                            {/* Era filter chips */}', '                            {/* Search */}')
search = cut('                            {/* Search */}', '                        </div>\n                    </div>\n\n' + B)
assert 'value={search}' in search and 'ERAS.map' in eras and 'handleMode' in toggle and 'AMEB grades' in grades
search = search.replace('className="w-full px-5 py-3 bg-slate-50', 'className="w-full px-5 py-3 mb-2 bg-slate-50')
NEW = '''                    <div className="mb-5">
                        <h1 className="font-black text-slate-800 tracking-tight" style={{fontSize:'clamp(40px,6vw,60px)',lineHeight:1.05}}>AMEB Grade 5</h1>
                        <p className="text-slate-500 font-semibold mt-2" style={{fontSize:16}}>2026 Piano Syllabus · {data.length} pieces</p>
                    </div>

''' + grades.replace('no-scrollbar mb-6">', 'no-scrollbar mb-4">') + '''                    <div className="sticky top-4 z-20 mb-3">
                        <div className="bg-white/80 backdrop-blur-md p-3 rounded-2xl shadow-xl shadow-slate-200/50 border border-white">

''' + search + '\n' + toggle + '''                            {/* List tabs: navy and white (23 Dec) */}
                            <div className="flex gap-1.5 mb-2 overflow-x-auto no-scrollbar">
                                {lists.map(list => {
                                    const cnt = data.filter(p => p.l === list).length;
                                    const isActive = activeList === list;
                                    return (
                                        <button key={list} onClick={() => setActiveList(list)}
                                            style={isActive ? { background: "#26296b", color: "#ffffff", border: "2px solid #26296b" } : { background: "#ffffff", color: "#26296b", border: "2px solid #d6d7e8" }}
                                            className="flex-1 min-w-[60px] py-2 px-1 rounded-xl text-[12px] font-black transition-all flex flex-col items-center gap-0.5">
                                            <span>{listLabel(list)}</span>
                                            <span style={{ fontSize: "0.7rem", fontWeight: 600, opacity: isActive ? 0.9 : 0.65 }}>{cnt}</span>
                                        </button>
                                    );
                                })}
                            </div>

''' + collab + eras.replace('<div className="flex gap-1 mb-2 overflow-x-auto no-scrollbar">', '<div className="flex gap-1 overflow-x-auto no-scrollbar">') + '''                        </div>
                    </div>

                    <div data-pbm-slot="sheets" className="mb-6"></div>

'''
i = s.index(A); j = s.index(B)
s = s[:i] + NEW + s[j:]
once('''                        )}
                    </div>
                <VideoModal modal={videoModal} onClose={closeVideo} />''', '''                        )}
                    </div>
                    <div data-pbm-slot="who" className="mt-8"></div>
                <VideoModal modal={videoModal} onClose={closeVideo} />''', "who slot")
once('<div className="max-w-4xl mx-auto p-4 md:p-10">', '<div className="max-w-4xl mx-auto px-4 pb-4 pt-6 md:px-10 md:pb-10 md:pt-10">', "container")
once('<script src="../lib/pb-measure.js?v=1210b" data-band="1" data-who="1" data-sheets="1" defer></script>',
     '<script src="../lib/pb-measure.js?v=1223a" data-band="1" data-who="1" data-sheets="1" data-layout="2" data-label="Grade 5" defer></script>', "measure tag")
io.open(p, "w", encoding="utf8").write(s)

# ---- lib/pb-measure.js: the new layout only where the page sets data-layout="2"
p = "lib/pb-measure.js"; s = io.open(p, encoding="utf8").read()
if "data-layout" in s: sys.exit("STOP: pb-measure already has the layout")
once(" * public page only once its own page is open (open:true); held items show only on a preview (-preview or ?preview=1).\n */",
     " * public page only once its own page is open (open:true); held items show only on a preview (-preview or ?preview=1).\n"
     " * data-layout=\"2\" (23 Dec, G5 first): the page gives two places, [data-pbm-slot=\"sheets\"] under its filter box and\n"
     " * [data-pbm-slot=\"who\"] at the foot of its list. The sheets become ONE line (\"Free to print for <data-label>: …\") whose\n"
     " * last link opens the full list in place; the question moves to the foot. Same events, same names, same fields.\n */", "doc")
once("  // The lists are drawn by React: wait for the header under the title,", r'''  // ---- layout 2: one line under the filters, the question at the foot of the list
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
    var line = mk('p', 'pbm2-line'); line.appendChild(mk('b', '', 'Free to print for ' + label + ': '));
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
    if (more.length || opt('band')) {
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
  // The lists are drawn by React: wait for the header under the title,''', "place")
io.open(p, "w", encoding="utf8").write(s)
print("ok")
