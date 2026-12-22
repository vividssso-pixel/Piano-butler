#!/usr/bin/env python3
"""STEP 2 (her 23 Dec 2026 07:58 "A", 09:21 "넘어가줘 좋아"; claude/design-audit-2026-12-23.md):
G5's new top on the other 34 live list pages, and the filter box no longer sticky on phones (G5 too).
Run from the repo root. A page that already has the header is skipped (G5 only gets the sticky change).
Only the code lines of the top are changed: piece data, <title>, description, canonical and <noscript> are untouched."""
import io, re, sys, glob

V = "1223b"
HEADER = ('<header class="pbh"><div class="pbh-in"><a class="pbh-logo" href="/"><svg viewBox="0 0 40 24" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a>'
          '<nav class="pbh-nav" aria-label="Site"><a class="on" href="/">Find pieces</a><a href="/practise.html">Learn &amp; Practise</a><a href="/printables.html">Books &amp; Sheets</a></nav></div></header>\n')

class P:
    def __init__(self, path):
        self.path = path; self.s = io.open(path, encoding="utf8").read()
        self.pre = "../" * path.count("/")
    def stop(self, m): sys.exit("STOP %s: %s" % (self.path, m))
    def once(self, a, b, what):
        if self.s.count(a) != 1: self.stop("%s found %d times" % (what, self.s.count(a)))
        self.s = self.s.replace(a, b)
    def rx(self, pat, rep, what, flags=re.S):
        n = len(re.findall(pat, self.s, flags))
        if n != 1: self.stop("%s matched %d times" % (what, n))
        self.s = re.sub(pat, rep, self.s, count=1, flags=flags)
    def take(self, pat, what, flags=re.S):
        ms = list(re.finditer(pat, self.s, flags))
        if len(ms) != 1: self.stop("%s matched %d times" % (what, len(ms)))
        m = ms[0]; self.s = self.s[:m.start()] + self.s[m.end():]; return m
    def save(self): io.open(self.path, "w", encoding="utf8").write(self.s)

    # ---- the parts every page shares
    def shell(self, label):
        self.once('<style id="pb-staff-theme">', '<link rel="stylesheet" href="%slib/pb-header.css?v=%s">\n<style id="pb-staff-theme">' % (self.pre, V), "head")
        self.rx(r'^([ \t]*)<div id="root"></div>', lambda m: m.group(1) + HEADER + m.group(1) + '<div id="root"></div>', "root", re.M)
        self.once('lib/pb-measure.js?v=1210b" data-band="1" data-who="1" data-sheets="1" defer></script>',
                  'lib/pb-measure.js?v=%s" data-band="1" data-who="1" data-sheets="1" data-layout="2" data-label="%s" defer></script>' % (V, label), "measure tag")
    def old_head(self, pat):
        """cut the old heading block; give back (indent, title, subtitle, count expression, count word)"""
        m = self.take(pat, "old heading")
        blk = m.group(0)
        if "← Piano Butler" not in blk or blk.count("<h1") != 1: self.stop("old heading looks different")
        t = re.search(r"<h1[^>]*>(.*?)</h1>", blk, re.S).group(1).strip()
        sub = re.search(r"<p [^>]*>(.*?)</p>", blk, re.S).group(1).strip()
        cnt = re.search(r">\{([A-Za-z_.]+\.length)\}</span>\s*<span[^>]*>([^<]+)</span>", blk)
        if not cnt: self.stop("no count box")
        ind = re.match(r"[ \t]*", blk).group(0)
        return m.start(), ind, t, sub, cnt.group(1), cnt.group(2).strip().lower()
    def put(self, at, text): self.s = self.s[:at] + text + self.s[at:]

def fs(title): return "clamp(40px,6vw,60px)" if len(title) <= 16 else "clamp(30px,5vw,52px)"

def tw_title(ind, t, sub, cnt, word):
    return (ind + '<div className="mb-5">\n'
            + ind + "    <h1 className=\"font-black text-slate-800 tracking-tight\" style={{fontSize:'%s',lineHeight:1.05}}>%s</h1>\n" % (fs(t), t)
            + ind + '    <p className="text-slate-500 font-semibold mt-2" style={{fontSize:16}}>%s · {%s} %s</p>\n' % (sub, cnt, word)
            + ind + '</div>\n')
def st_title(ind, t, sub, cnt, word, top):
    return (ind + "<div style={{marginTop:%d, marginBottom:20}}>\n" % top
            + ind + "  <h1 style={{color:'#26296b', fontSize:'%s', fontWeight:900, margin:0, letterSpacing:'-0.01em', lineHeight:1.05}}>%s</h1>\n" % (fs(t), t)
            + ind + "  <p style={{color:'#6d6f9c', fontSize:16, fontWeight:600, margin:'8px 0 0'}}>%s · {%s} %s</p>\n" % (sub, cnt, word)
            + ind + '</div>\n')

NAVY_TAB = 'style={isActive ? { background: "#26296b", color: "#ffffff", border: "2px solid #26296b" } : { background: "#ffffff", color: "#26296b", border: "2px solid #d6d7e8" }}'
def navy_tabs(p):
    p.rx(r"[ \t]*const tabColors = \{.*?\n[ \t]*\};\n[ \t]*const tc = [^\n]*\n", "", "tab colours")
    p.once('style={isActive ? { background: tc.active, color: tc.text, border: `2px solid ${tc.active}` } : { background: tc.bg, color: "#8a8cb0", border: "2px solid transparent" }}', NAVY_TAB, "tab style")
    p.once('rounded-xl text-[11px] font-black transition-all flex flex-col items-center gap-0.5 shadow-sm"', 'rounded-xl text-[12px] font-black transition-all flex flex-col items-center gap-0.5"', "tab class")
    p.once('style={{ fontSize: "0.65rem", fontWeight: 600, opacity: isActive ? 0.85 : 0.6 }}', 'style={{ fontSize: "0.7rem", fontWeight: 600, opacity: isActive ? 0.9 : 0.65 }}', "tab count")

def search_first(p, box_pat, cls_from=None, cls_to=None, sty_from=None, sty_to=None):
    """move the search box to the top of the filter box"""
    m = p.take(r"(?:[ \t]*\{/\* Search \*/\}\n)?[ \t]*<input\b.*?/>\n", "search box")
    inp = m.group(0)
    if "earch" not in inp: p.stop("not the search box")
    if cls_from:
        if inp.count(cls_from) != 1: p.stop("search class")
        inp = inp.replace(cls_from, cls_to)
    if sty_from:
        if inp.count(sty_from) != 1: p.stop("search style")
        inp = inp.replace(sty_from, sty_to)
    ms = list(re.finditer(box_pat, p.s))
    if len(ms) != 1: p.stop("filter box matched %d times" % len(ms))
    p.put(ms[0].end(), inp + "\n")

# ---------------------------------------------------------------- AMEB Preliminary to Grade 8
def ameb_grade(path, label):
    p = P(path); p.shell(label)
    at, ind, t, sub, cnt, word = p.old_head(r'[ \t]*<header className="mb-8 flex flex-wrap items-start justify-between gap-3">.*?</header>\n')
    if "filtered.length" != cnt: p.stop("count " + cnt)
    p.put(at, tw_title(ind, t, sub.replace(" Master", ""), "data.length", "pieces"))
    p.once('overflow-x-auto no-scrollbar mb-6">\n                        <span className="text-[10px] font-bold uppercase tracking-widest text-slate-400 shrink-0 mr-1">AMEB grades</span>',
           'overflow-x-auto no-scrollbar mb-4">\n                        <span className="text-[10px] font-bold uppercase tracking-widest text-slate-400 shrink-0 mr-1">AMEB grades</span>', "grades")
    p.once('<div className="sticky top-4 z-20 mb-8">', '<div className="pbf-sticky mb-3">', "sticky")
    search_first(p, r'<div className="pbf-sticky mb-3">\n[ \t]*<div className="bg-white/80[^\n]*\n\n?', 'className="w-full px-5 py-3 bg-slate-50', 'className="w-full px-5 py-3 mb-2 bg-slate-50')
    navy_tabs(p)
    p.once('{/* Era filter chips */}\n                            <div className="flex gap-1 mb-2 overflow-x-auto no-scrollbar">', '{/* Era filter chips */}\n                            <div className="flex gap-1 overflow-x-auto no-scrollbar">', "eras")
    p.once('                    <div className="space-y-2">', '                    <div data-pbm-slot="sheets" className="mb-6"></div>\n\n                    <div className="space-y-2">', "sheets slot")
    p.once('''                        )}
                    </div>
                <VideoModal modal={videoModal} onClose={closeVideo} />''', '''                        )}
                    </div>
                    <div data-pbm-slot="who" className="mt-8"></div>
                <VideoModal modal={videoModal} onClose={closeVideo} />''', "who slot")
    p.once('<div className="max-w-4xl mx-auto p-4 md:p-10">', '<div className="max-w-4xl mx-auto px-4 pb-4 pt-6 md:px-10 md:pb-10 md:pt-10">', "container")
    p.save()

# ---------------------------------------------------------------- AMEB CertP, AMusA, LMusA
def ameb_dip(path, label):
    p = P(path); p.shell(label)
    at, ind, t, sub, cnt, word = p.old_head(r'[ \t]*<header className="mb-6 flex flex-wrap items-start justify-between gap-3">.*?</header>\n')
    p.put(at, tw_title(ind, t, sub, cnt, word))
    p.once('overflow-x-auto no-scrollbar mb-6">\n          <span className="text-[10px] font-bold uppercase tracking-widest text-slate-400 shrink-0 mr-1">AMEB grades</span>',
           'overflow-x-auto no-scrollbar mb-4">\n          <span className="text-[10px] font-bold uppercase tracking-widest text-slate-400 shrink-0 mr-1">AMEB grades</span>', "grades")
    p.once('<div className="sticky top-4 z-20 mb-8">', '<div className="pbf-sticky mb-3">', "sticky")
    search_first(p, r'<div className="pbf-sticky mb-3">\n[ \t]*<div className="bg-white/80[^\n]*\n', 'className="w-full border', 'className="w-full mb-2 border')
    p.once('<div className="flex flex-wrap gap-1.5 mb-2 items-center">', '<div className="flex flex-wrap gap-1.5 items-center">', "eras")
    p.once('          </div>\n        </div>\n      </div>\n\n      {/* Results */}', '          </div>\n        </div>\n        <div data-pbm-slot="sheets"></div>\n      </div>\n\n      {/* Results */}', "sheets slot")
    p.once('        )}\n      </div>\n\n      <footer', '        )}\n        <div data-pbm-slot="who" className="mt-8"></div>\n      </div>\n\n      <footer', "who slot")
    p.once('<div className="max-w-4xl mx-auto p-4 md:p-10">', '<div className="max-w-4xl mx-auto px-4 pt-6 md:px-10 md:pt-10">', "container")
    p.save()

# ---------------------------------------------------------------- ABRSM Initial to Grade 8
def abrsm_grade(path, label):
    p = P(path); p.shell(label)
    at, ind, t, sub, cnt, word = p.old_head(r'[ \t]*<div className="flex flex-wrap items-start justify-between gap-3 mb-8">\n.*?\n                    </div>\n')
    p.put(at, tw_title(ind, t, sub, cnt, word))
    p.once('overflow-x-auto no-scrollbar mb-6">', 'overflow-x-auto no-scrollbar mb-4">', "grades")
    p.once('<div className="sticky top-4 z-20 mb-8">', '<div className="pbf-sticky mb-3">', "sticky")
    search_first(p, r'<div className="pbf-sticky mb-3">\n[ \t]*<div className="bg-white/80[^\n]*\n', 'className="w-full px-5 py-3 bg-slate-50', 'className="w-full px-5 py-3 mb-2 bg-slate-50')
    navy_tabs(p)
    p.once('{/* Era chips */}\n                            <div className="flex gap-1 mb-2 overflow-x-auto no-scrollbar">', '{/* Era chips */}\n                            <div className="flex gap-1 overflow-x-auto no-scrollbar">', "eras")
    p.once('                    </select>\n                </div>\n            </div>\n\n            {/* Results */}',
           '                    </select>\n                    <div data-pbm-slot="sheets" className="mt-4"></div>\n                </div>\n            </div>\n\n            {/* Results */}', "sheets slot")
    p.once('                }\n            </div>\n            <VideoModal', '                }\n                <div data-pbm-slot="who" className="mt-8"></div>\n            </div>\n            <VideoModal', "who slot")
    p.once('            <div>\n                <div className="max-w-4xl mx-auto px-4 py-6 md:py-10">', '            <div>\n                <div className="max-w-4xl mx-auto px-4 pt-6 md:pt-10">', "container")
    p.save()

# ---------------------------------------------------------------- ABRSM LRSM, FRSM
def abrsm_dip(path, label):
    p = P(path); p.shell(label)
    at, ind, t, sub, cnt, word = p.old_head(r'[ \t]*<header style=\{\{ display: "flex".*?</header>\n')
    p.put(at, st_title(ind, t, sub, cnt, word, 0))
    p.once('<div style={{ position: "sticky", top: 16, zIndex: 20, marginBottom: 32 }}>', '<div className="pbf-sticky" style={{ marginBottom: 12 }}>', "sticky")
    search_first(p, r'<div className="pbf-sticky" style=\{\{ marginBottom: 12 \}\}>\n[ \t]*<div style=\{\{ background: "rgba[^\n]*\n', sty_from='background: "#fbf8f0", boxSizing: "border-box" }}', sty_to='background: "#fbf8f0", boxSizing: "border-box", marginBottom: 8 }}')
    p.once('{/* Era chips */}\n            <div style={{ display: "flex", flexWrap: "wrap", gap: 4, marginBottom: 8 }}>', '{/* Era chips */}\n            <div style={{ display: "flex", flexWrap: "wrap", gap: 4 }}>', "eras")
    p.once('          </select>\n          <span style={{ fontSize: "0.8rem", color: "#8a8cb0" }}>{filtered.length} of {%s} pieces</span>\n        </div>\n      </div>' % cnt,
           '          </select>\n          <span style={{ fontSize: "0.8rem", color: "#8a8cb0" }}>{filtered.length} of {%s} pieces</span>\n        </div>\n        <div data-pbm-slot="sheets" style={{ marginTop: 14 }}></div>\n      </div>' % cnt, "sheets slot")
    p.once('        )}\n      </div>\n    </div>\n  );\n}\n\nReactDOM', '        )}\n        <div data-pbm-slot="who" style={{ marginTop: 32 }}></div>\n      </div>\n    </div>\n  );\n}\n\nReactDOM', "who slot")
    p.save()

# ---------------------------------------------------------------- Trinity Initial to Grade 8, and the diplomas
TR_STICKY = "<div style={{position:'sticky', top:16, zIndex:20, marginBottom:32}}>"
def trinity_grade(path, label):
    p = P(path); p.shell(label)
    at, ind, t, sub, cnt, word = p.old_head(r"[ \t]*<header style=\{\{display:'flex'.*?</header>\n")
    p.put(at, st_title(ind, t, sub, cnt, word, 28))
    p.once(TR_STICKY, '<div className="pbf-sticky" style={{marginBottom:12}}>', "sticky")
    search_first(p, r"<div className=\"pbf-sticky\" style=\{\{marginBottom:12\}\}>\n[ \t]*<div style=\{\{background:'rgba[^\n]*\n", sty_from="boxSizing:'border-box'}}", sty_to="boxSizing:'border-box', marginBottom:8}}")
    p.once("{/* Era filter */}\n          <div style={{display:'flex', flexWrap:'wrap', gap:4, marginBottom:8}}>", "{/* Era filter */}\n          <div style={{display:'flex', flexWrap:'wrap', gap:4}}>", "eras")
    if "setGrpFilter" in p.s:   # Grades 6 to 8: Group A / B, navy and white like the list tabs
        p.rx(r"\{/\* Group A / B filter \*/\}\n          <div style=\{\{display:'flex',gap:8,marginBottom:10\}\}>", "{/* Group A / B filter */}\n          <div style={{display:'flex',gap:8,marginBottom:8}}>", "groups")
        p.rx(r"padding:'6px 16px', borderRadius:20, border:'none', cursor:'pointer',\n(\s*)fontWeight: grpFilter===grp \? 700 : 500,\n\s*background: grpFilter===grp\n\s*\? \(grp==='A' \? '#1d4ed8' : grp==='B' \? '#7c3aed' : '#b91c1c'\)\n\s*: '#f5f0e3',\n\s*color: grpFilter===grp \? '#fff' : '#3a3d78',",
             lambda m: "padding:'6px 16px', borderRadius:20, cursor:'pointer',\n" + m.group(1) + "border: grpFilter===grp ? '2px solid #26296b' : '2px solid #d6d7e8',\n" + m.group(1) + "fontWeight:700,\n" + m.group(1) + "background: grpFilter===grp ? '#26296b' : '#fff',\n" + m.group(1) + "color: grpFilter===grp ? '#fff' : '#26296b',", "group buttons")
        p.once("          {/* Era filter */}\n          <div style={{display:'flex', flexWrap:'wrap', gap:4}}>", "          {/* Era filter */}\n          <div style={{display:'flex', flexWrap:'wrap', gap:4}}>", "eras2")
    p.once("      {/* Piece list */}", '      <div data-pbm-slot="sheets" style={{marginBottom:20}}></div>\n\n      {/* Piece list */}', "sheets slot")
    p.once("      ))}\n    </div>\n  );\n}\n\nReactDOM", '      ))}\n      <div data-pbm-slot="who" style={{marginTop:32}}></div>\n    </div>\n  );\n}\n\nReactDOM', "who slot")
    p.save()

def trinity_dip(path, label):
    p = P(path); p.shell(label)
    at, ind, t, sub, cnt, word = p.old_head(r"[ \t]*<header style=\{\{display:'flex'.*?</header>\n")
    p.put(at, st_title(ind, t, sub, cnt, word, 28))
    p.once(TR_STICKY, '<div className="pbf-sticky" style={{marginBottom:12}}>', "sticky")
    search_first(p, r"<div className=\"pbf-sticky\" style=\{\{marginBottom:12\}\}>\n[ \t]*<div style=\{\{background:'rgba[^\n]*\n")
    p.once("      {/* Results count */}", '      <div data-pbm-slot="sheets" style={{marginBottom:16}}></div>\n\n      {/* Results count */}', "sheets slot")
    p.once("        )}\n      </div>\n\n      <p style={{fontSize:11", '        )}\n      </div>\n      <div data-pbm-slot="who" style={{marginTop:32}}></div>\n\n      <p style={{fontSize:11', "who slot")
    p.save()

JOBS = []
JOBS.append((ameb_grade, "Prelim/piano-repertoire_prelim.html", "Preliminary"))
for n in (1, 2, 3, 4, 6, 7, 8): JOBS.append((ameb_grade, "G%d/piano-repertoire_g%d.html" % (n, n), "Grade %d" % n))
JOBS += [(ameb_dip, "CertP/piano-repertoire_certp.html", "Certificate of Performance"), (ameb_dip, "AMusA/piano-repertoire_amusa.html", "AMusA"), (ameb_dip, "LMusA/piano-repertoire_lmusa.html", "LMusA")]
JOBS.append((abrsm_grade, "ABRSM/Initial/piano-repertoire_abrsm_initial.html", "Initial Grade"))
for n in range(1, 9): JOBS.append((abrsm_grade, "ABRSM/G%d/piano-repertoire_abrsm_g%d.html" % (n, n), "Grade %d" % n))
JOBS += [(abrsm_dip, "ABRSM/Diploma/piano-repertoire_abrsm_lrsm.html", "LRSM"), (abrsm_dip, "ABRSM/Diploma/piano-repertoire_abrsm_frsm.html", "FRSM")]
JOBS.append((trinity_grade, "Trinity/Initial/piano-repertoire_trinity_initial.html", "Initial"))
for n in range(1, 9): JOBS.append((trinity_grade, "Trinity/G%d/piano-repertoire_trinity_g%d.html" % (n, n), "Grade %d" % n))
for d in ("atcl", "ltcl", "ftcl"): JOBS.append((trinity_dip, "Trinity/Diploma/piano-repertoire_trinity_%s.html" % d, d.upper()))
assert len(JOBS) == 34

only = sys.argv[1:]
done = 0
for fn, path, label in JOBS:
    if only and path not in only: continue
    if "pb-header.css" in io.open(path, encoding="utf8").read(): print("skip (already has the header):", path); continue
    fn(path, label); done += 1; print("ok", path)

# ---- G5: the same phone rule for its filter box, and the new file versions
p = P("G5/piano-repertoire_g5.html")
if 'pbf-sticky' not in p.s and not only:
    p.once('<div className="sticky top-4 z-20 mb-3">', '<div className="pbf-sticky mb-3">', "G5 sticky")
    p.once('lib/pb-header.css?v=1223a', 'lib/pb-header.css?v=' + V, "G5 css v"); p.once('lib/pb-measure.js?v=1223a', 'lib/pb-measure.js?v=' + V, "G5 js v"); p.save(); print("ok G5 sticky")

# ---- lib/pb-header.css: the filter box follows the scroll on computers only
p = P("lib/pb-header.css")
if "pbf-sticky" not in p.s:
    p.s = p.s.rstrip("\n") + "\n/* the list pages' filter box: follows the scroll on computers, not on phones (her 23 Dec 07:58) */\n@media (min-width:768px){.pbf-sticky{position:sticky;top:16px;z-index:20}}\n"; p.save(); print("ok css")

# ---- lib/pb-measure.js: a list with no extra sheets gets the Scale finder as a plain link in the line
p = P("lib/pb-measure.js")
if "sfLine" not in p.s:
    p.once("    if (more.length || opt('band')) {\n      var panel", "    if (!more.length && opt('band')) {   // sfLine: nothing to open, so the Scale finder is a link in the line\n      var f2 = mk('a', '', 'Scale finder'); f2.href = '/drills.html?tool=scale-finder&from=repertoire';\n      f2.addEventListener('click', function () { ev('band_click', { page: slug, link: 'scale_finder' }); }); add(f2);\n    } else if (more.length) {\n      var panel", "sf line")
    p.save(); print("ok measure")
print("done", done)
