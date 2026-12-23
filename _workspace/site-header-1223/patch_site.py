#!/usr/bin/env python3
"""STEP 3 (her 23 Dec 2026 10:42 "응 괜찮아 진행해줘"; claude/design-audit-2026-12-23.md): the one site header on the
other public pages. Run from the repo root:  python3 _workspace/site-header-1223/patch_site.py <group>
groups: lib | shelves | home | tools | sheets | learn | check
A page that already has the header is skipped, so every group can be run again (after a generator rebuilt a page, say).
`check` changes nothing: it lists pages in sitemap.xml that have no shared header."""
import io, re, sys, subprocess

V = "1223b"
BOW = '<svg viewBox="0 0 40 24" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
def header(on, extra=False):
    a = lambda k, href, text: '<a%s href="%s">%s</a>' % (' class="on"' if on == k else '', href, text)
    return ('<header class="pbh"><div class="pbh-in%s"><a class="pbh-logo" href="/">%sPiano Butler</a>' % (' pbh-has-extra' if extra else '', BOW)
            + '<nav class="pbh-nav" aria-label="Site">' + a('find', '/', 'Find pieces') + a('learn', '/practise.html', 'Learn &amp; Practise') + a('print', '/printables.html', 'Books &amp; Sheets') + '</nav>'
            + ('<span class="pbh-extra" id="pbh-extra"></span>' if extra else '') + '</div></header>\n')
LINK = '<link rel="stylesheet" href="/lib/pb-header.css?v=%s">\n' % V

class P:
    def __init__(self, path): self.path = path; self.s = io.open(path, encoding="utf8").read()
    def stop(self, m): sys.exit("STOP %s: %s" % (self.path, m))
    def has(self): return 'class="pbh"' in self.s
    def once(self, a, b, what):
        if self.s.count(a) != 1: self.stop("%s found %d times" % (what, self.s.count(a)))
        self.s = self.s.replace(a, b)
    def rx(self, pat, rep, what, flags=re.S):
        n = len(re.findall(pat, self.s, flags))
        if n != 1: self.stop("%s matched %d times" % (what, n))
        self.s = re.sub(pat, rep, self.s, count=1, flags=flags)
    def link(self): self.once("</head>", LINK + "</head>", "head")
    def save(self): io.open(self.path, "w", encoding="utf8").write(self.s); print("ok", self.path)

def lib():
    p = P("lib/pb-header.css")
    if "pbh-has-extra" not in p.s:
        p.s = p.s.rstrip("\n") + """
/* STEP 3: the header on pages that style bare header / nav / a themselves, or whose body is a flex column */
.pbh{display:block;width:100%;max-width:none;height:auto;flex:none;top:auto;box-shadow:none;gap:0;z-index:auto;background-image:none}
.pbh-nav{margin:0;padding:0;flex-wrap:nowrap}
.pbh-nav a{padding:0;margin:0;background:none;border-radius:0;border-left:0;border-right:0}
.pbh-logo{margin:0;padding:0}
/* the home page's "My Lists" button sits in .pbh-extra, after the menu (beside the logo on phones) */
.pbh-extra:empty{display:none}
@media (min-width:861px){.pbh-has-extra .pbh-nav{margin-left:auto}}
@media (max-width:860px){.pbh-in{position:relative}.pbh-logo{align-self:flex-start}.pbh-extra{position:absolute;right:16px;top:14px}}
"""; p.save()
    p = P("lib/pb-measure.js")
    if "'Scales: '" not in p.s:
        p.once("line.appendChild(mk('b', '', 'Free to print for ' + label + ': '));",
               "line.appendChild(mk('b', '', (lead || more.length) ? 'Free to print for ' + label + ': ' : 'Scales: '));   // no sheets mapped: only the Scales book and the Scale finder (her 23 Dec 10:42)", "label")
        p.save()

def shelves():
    for path, on in (("practise.html", "learn"), ("printables.html", "print")):
        p = P(path)
        if p.has(): print("skip", path); continue
        p.rx(r'<header><a class="logo" href="/">.*?</nav></header>\n', lambda m: header(on), "old header"); p.link(); p.save()

def home():
    for path in ("index.html", "home-preview.html"):
        p = P(path)
        if p.has(): print("skip", path); continue
        m = re.search(r"[ \t]*\{/\* Nav \*/\}\n[ \t]*<header style=\{\{background:'#ffffff',backgroundImage.*?</header>\n", p.s, re.S)
        if not m or 'className="pb-topnav"' not in m.group(0): p.stop("React header not found")
        btn = re.search(r"\{hasLists && \(\n\s*(<button onClick=\{\(\)=>setShowMyLists\(true\)\}.*?</button>)\n\s*\)\}", m.group(0), re.S)
        if not btn: p.stop("My Lists button not found")
        new = ("            {/* The site header is static HTML above #root (lib/pb-header.css); My Lists is drawn into its .pbh-extra */}\n"
               "            {hasLists && document.getElementById('pbh-extra') && ReactDOM.createPortal(\n                " + btn.group(1) + ",\n                document.getElementById('pbh-extra'))}\n")
        p.s = p.s[:m.start()] + new + p.s[m.end():]
        p.once("minHeight:'calc(100vh - 56px)'}}>", "minHeight:'calc(100vh - 106px)'}}>", "main height")
        p.rx(r'^([ \t]*)<div id="root"></div>', lambda m: m.group(1) + header("find", True) + m.group(1) + '<div id="root"></div>', "root", re.M)
        p.link(); p.save()

def tools():
    p = P("diagnose.html")
    if not p.has():
        p.rx(r'<nav style="background:#fff;border-bottom:1px solid #cfcfe2;.*?</nav>\n', lambda m: header("find"), "old nav"); p.link(); p.save()
    p = P("recommend.html")
    if not p.has():
        p.rx(r'^([ \t]*)<div id="root"></div>', lambda m: m.group(1) + header("find") + m.group(1) + '<div id="root"></div>', "root", re.M); p.link(); p.save()
    p = P("sight-reading.html")
    if not p.has():
        p.rx(r'<header class="nav">.*?</header>\n', lambda m: header("learn"), "old header"); p.link(); p.save()
    p = P("privacy.html")
    if not p.has():
        p.once('<body>\n<div class="wrap">\n  <a class="back" href="index.html">&larr; Piano Butler</a>\n', '<body>\n' + header("") + '<div class="wrap">\n', "top"); p.link(); p.save()

def sheets():
    files = subprocess.check_output(["git", "ls-files", "printables/*.html"]).decode().split()
    n = 0
    for path in files:
        p = P(path)
        if p.has(): continue
        m = re.search(r'<body[^>]*>(?=<div class="wrap">)', p.s)
        if not m or 'class="crumb"' not in p.s: print("left alone (no page frame):", path); continue
        p.s = p.s[:m.end()] + header("print").rstrip("\n") + p.s[m.end():]
        p.link(); io.open(path, "w", encoding="utf8").write(p.s); n += 1
    print("sheets:", n, "pages")

def learn():
    """the held Learn pages (noindex stays): their own four-word menu becomes the site header"""
    import glob
    n = 0
    for path in sorted(glob.glob("learn/*.html")):
        p = P(path)
        if p.has(): continue
        p.rx(r'<header><a class="logo" href="/".*?</nav></header>\n?', lambda m: header("learn"), "old header"); p.link()
        io.open(path, "w", encoding="utf8").write(p.s); n += 1
    print("learn:", n, "pages")

def check():
    bad = 0
    for u in re.findall(r"<loc>https://thepianobutler.com/([^<]*)</loc>", io.open("sitemap.xml", encoding="utf8").read()):
        f = u or "index.html"
        try: s = io.open(f, encoding="utf8").read()
        except IOError: print("missing file:", f); bad += 1; continue
        if 'class="pbh"' not in s: print("no header:", f); bad += 1
    print("check:", "ALL have the header" if not bad else "%d without" % bad); sys.exit(1 if bad else 0)

for g in sys.argv[1:] or ["check"]:
    {"lib": lib, "shelves": shelves, "home": home, "tools": tools, "sheets": sheets, "learn": learn, "check": check}[g]()
