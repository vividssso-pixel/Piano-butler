#!/usr/bin/env python3
"""Small fixes on the open site (her 27 Dec 2026, 18:24 and 18:29 "여기서 하는 게 어때"). From the repo root:
    python3 _workspace/site-small-1227/patch.py [lists] [share] [404]      (no word: all three; a second run changes nothing)
lists  the 35 repertoire lists + the home search: no empty "Advertisement" space, the board's name in the ABRSM and Trinity
       titles, Listen and Score say which Bach (lib/pb-list.js), the page's own grade in view on phones
share  every page in sitemap.xml without a share picture gets one (run it again after a generator rebuilds a page)
404    404.html in the site's look"""
import glob, html, io, re, sys
rd = lambda f: io.open(f, encoding='utf8', newline='').read()
def wr(f, s, old):
    if s != old: io.open(f, 'w', encoding='utf8', newline='').write(s); print('changed', f)
WHO = "(window.pbWho || (x => x.split(',')[0].trim()))"
AD = """  // her 27 Dec 2026: no label and no blank space until Google has really filled the ad
  host.style.cssText = "max-width:900px;margin:0 auto;padding:0 16px;height:0;overflow:hidden";
  var show = function () { if (ins.getAttribute("data-ad-status") === "filled") { host.style.height = "auto"; host.style.margin = "36px auto 24px"; } };
  if (window.MutationObserver) new MutationObserver(show).observe(ins, { attributes: true, attributeFilter: ["data-ad-status"] });
"""
def names(s):
    s = re.sub(r"composer\.split\(','\)\[0\](?:\.trim\(\))?(?= \+ ' ' \+ title)", lambda m: WHO + "(composer)", s)
    s = re.sub(r"""(?<![\w.])c\.split\((['"]),\1\)\[0\](?= \+ (['"]) \2 \+ t\b)""", lambda m: WHO + "(c)", s)
    s = re.sub(r"p\.c\.replace\(/,\.\*/, \"\"\)\.trim\(\)(?= \+ \" \" \+ p\.t)", lambda m: WHO + "(p.c)", s)
    s = re.sub(r"p\.c\.split\(','\)\[0\]\.trim\(\)(?= \+ ' ' \+ p\.t)", lambda m: WHO + "(p.c)", s)
    s = re.sub(r"(function sheetUrl\(composer, title\) \{\s*const surname = )composer\.split\(','\)\[0\]\.trim\(\)", lambda m: m.group(1) + WHO + "(composer)", s)
    s = s.replace("encodeURIComponent(surname + ' ' + title + ' piano')", "encodeURIComponent(" + WHO + "(composer) + ' ' + title + ' piano')")
    return s
def lists():
    L = [f for f in sorted(glob.glob('*/piano-repertoire*.html') + glob.glob('*/*/piano-repertoire*.html')) if 'preview' not in f]
    assert len(L) == 35, len(L)
    for f in L + ['index.html', 'home-preview.html']:
        o = s = rd(f); home = 'home' in f or f == 'index.html'
        if 'lib/pb-list.js' not in s:
            assert s.count('</head>') == 1, f
            s = s.replace('</head>', '<script src="/lib/pb-list.js?v=1227"></script>\n</head>')
        s = names(s); assert WHO in s, f
        if not home:
            a = '  host.appendChild(label); host.appendChild(ins);'
            if 'data-ad-status' not in s: assert s.count(a) == 1, f; s = s.replace(a, AD + a)
            b = 'ABRSM' if f.startswith('ABRSM') else 'Trinity' if f.startswith('Trinity') else ''
            if b and 'Diploma' not in f:
                s = re.sub(r'(<h1 (?:className|style)=[^\n]*?>)Piano (Grade \d|Initial(?: Grade)?)</h1>', lambda m: m.group(1) + b + ' ' + ('Initial Grade' if 'Initial' in m.group(2) else m.group(2)) + '</h1>', s)
                assert re.search(r'>%s (Grade \d|Initial Grade)</h1>' % b, s), f
        wr(f, s, o)
def share():
    for u in re.findall(r'<loc>https://thepianobutler\.com/(.*?)</loc>', rd('sitemap.xml')):
        f = u or 'index.html'; o = s = rd(f); head = s[:s.index('</head>')]
        t = re.search(r'<title>(.*?)</title>', head, re.S); d = re.search(r'<meta name="description" content="(.*?)"', head, re.S)
        esc = lambda x: html.escape(html.unescape(x.strip()), quote=True); add = []
        def tag(k, v):
            if 'property="og:%s"' % k not in head: add.append('<meta property="og:%s" content="%s">' % (k, v))
        tag('type', 'website'); tag('site_name', 'Piano Butler'); tag('url', 'https://thepianobutler.com/' + u)
        tag('title', esc(t.group(1)))
        if d: tag('description', esc(d.group(1)))
        tag('image', 'https://thepianobutler.com/og-image.png')
        if 'twitter:card' not in head: add.append('<meta name="twitter:card" content="summary_large_image">')
        if 'property="og:image"' in head: continue          # it has its own picture: left alone
        wr(f, s.replace('</head>', '\n'.join(add) + '\n</head>', 1), o)
def p404():
    p = rd('practise.html'); s = rd('404.html')
    for k, rx in (('@ICON@', r'<link rel="icon"[^>]*>'), ('@HEADER@', r'<header class="pbh">.*?</header>\n?')):
        if k in s: s = s.replace(k, re.sub(r' (class="on"|aria-current="page")', '', re.search(rx, p, re.S).group(0)))
    if '@GA@' in s:
        s = s.replace('@GA@', re.search(r'<script async src="https://www\.googletagmanager\.com.*?</script>\s*<script>.*?</script>', p, re.S).group(0))
    wr('404.html', s, rd('404.html'))
W = sys.argv[1:] or ['lists', 'share', '404']
if 'lists' in W: lists()
if 'share' in W: share()
if '404' in W: p404()
