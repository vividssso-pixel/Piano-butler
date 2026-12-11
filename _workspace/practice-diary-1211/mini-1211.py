# Mini Practice Diary (A5), 11 Dec 2026 (board: Practice Diary line, item (a); her 11 Dec 00:31 changes; D22).
# Same as mini.py (practice-diary-mini-src-1201.tgz) with two page changes only:
#  p. 2 How it works: "Written by Clara Sohyun Park" once (D22), the copyright line "© 2026 Piano Butler" as in the live PDF.
#  p. 3 About me: taken from practice-diary-src-1211.html (no "My teacher", no "Lesson day and time"; dream pieces 4 -> 7 lines).
# The live mini PDFs carry later fixes the html source lacks (the © line of cf8e931), so only the changed pages
# are spliced into the live PDFs by splice-mini-1211.py; every other page stays byte for byte.
import re, json
src = open('/tmp/claude-0/diary/new.html').read()
CAM = open('/tmp/claude-0/eviz/cameo.svg').read()
cam = lambda w, extra='flex:none': CAM.replace('<svg ', f'<svg style="width:{w}px;height:auto;{extra}" ', 1)
W = json.load(open('weeks.json'))
head = src[:src.index('<section')]
secs = re.findall(r'<section[^>]*>.*?</section>', src, re.S)
get = lambda t: next(s for s in secs if f'>{t}</h1>' in s)
cover, howto, about, goals, pieces, scales = secs[0], get('How to use this diary'), get('About me'), get('My goals'), get('My pieces'), None
src11 = open('/tmp/claude-0/diary/new-1211.html').read()
about = next(x for x in re.findall(r'<section[^>]*>.*?</section>', src11, re.S) if '>About me</h1>' in x)
assert 'My teacher' not in about and 'Lesson day' not in about
wk = next(s for s in secs if 'This week</h1>' in s); dr = next(s for s in secs if 'Draw it</h1>' in s)
TOP = wk[:wk.index('<div class="body">')]
def zoom(s, z): return re.sub(r'<div style="zoom:[0-9.]+">', f'<div style="zoom:{z}">', s, count=1)
def page(body, z): return TOP + f'<div class="body"><div style="zoom:{z}">{body}</div></div><div class="foot"><span>0</span></div></section>'
CSS = '''<style>
@page{size:A5;margin:0} html{zoom:0.7045}
.bt{display:flex;gap:12px;align-items:center;margin:2px 0 10px}.bt q{font-family:PF,serif;font-style:italic;font-weight:700;color:#e4572e;font-size:18px;line-height:1.3;quotes:"\\201C" "\\201D"}
.bt .who{display:block;font-size:11px;color:#8a8cb0;letter-spacing:.1em;text-transform:uppercase;margin-top:3px}
.ms{display:flex;gap:10px;align-items:center;border:1.5px dashed #e4572e;border-radius:10px;padding:8px 12px;margin:0 0 12px;background:#fff7f3}
.ms b{color:#e4572e;font-size:11px;letter-spacing:.12em;text-transform:uppercase;white-space:nowrap}.ms span.t{font-size:15px;color:#26296b;line-height:1.3}
.kk{margin-top:14px}.kk .l{font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#8a8cb0;margin-bottom:6px}
.cert{border:3px double #26296b;border-radius:14px;padding:30px 30px;text-align:center}
.cert h1{font-size:40px;margin:10px 0 4px}.cert .ln{border-bottom:1px solid #9a9cc0;height:34px;width:76%;margin:0 auto 4px}
.cert .sm{font-size:12px;color:#8a8cb0;letter-spacing:.1em;text-transform:uppercase}
.cert .sig{font-family:PF,serif;font-style:italic;font-weight:700;font-size:26px;color:#26296b}
.sc td{padding-top:10px!important;padding-bottom:10px!important}
.steps{counter-reset:s;margin:6px 0 0;padding:0;list-style:none}.steps li{counter-increment:s;position:relative;padding:0 0 12px 40px;font-size:16px;line-height:1.45}
.steps li:before{content:counter(s);position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;background:#e4572e;color:#fff;font-weight:800;font-size:14px;display:flex;align-items:center;justify-content:center}
</style>'''
def keys12(cur, width=250):
    wk_ = [0, 2, 4, 5, 7, 9, 11]; bk = {1: 0, 3: 1, 6: 3, 8: 4, 10: 5}; Wd, H, BH, BW = 40, 104, 62, 26; g = ''
    for i, n in enumerate(wk_):
        on = n + 1 == cur
        g += f'<rect x="{i*Wd}" y="0" width="{Wd}" height="{H}" fill="#fff" stroke="#26296b" stroke-width="1.4"/><text x="{i*Wd+Wd/2}" y="{H-11}" text-anchor="middle" font-size="14" font-weight="700" fill="{"#e4572e" if on else "#9a9cc0"}" font-family="AH,sans-serif">{n+1}</text>'
        if on: g += f'<circle cx="{i*Wd+Wd/2}" cy="{H-16}" r="12" fill="none" stroke="#e4572e" stroke-width="2"/>'
    for n, i in bk.items():
        on = n + 1 == cur; x = (i + 1) * Wd - BW / 2
        g += f'<rect x="{x}" y="0" width="{BW}" height="{BH}" rx="2" fill="#fff" stroke="#26296b" stroke-width="1.4"/><text x="{x+BW/2}" y="{BH-11}" text-anchor="middle" font-size="13" font-weight="700" fill="{"#e4572e" if on else "#9a9cc0"}" font-family="AH,sans-serif">{n+1}</text>'
        if on: g += f'<circle cx="{x+BW/2}" cy="{BH-15}" r="11" fill="none" stroke="#e4572e" stroke-width="2"/>'
    return f'<svg viewBox="-2 -2 {7*Wd+4} {H+4}" style="width:{width}px;height:auto;display:block;margin:0 auto">{g}</svg>'
pages = []
# 1 cover
pages.append(cover.replace('<div class="fct">Practice Diary</div>', '<div class="fct">My Practice Diary</div>')
             .replace(re.search(r'<p class="fcs">.*?</p>', cover, re.S).group(0), '<p class="fcs">Twelve weeks of practice, missions and drawing, with the Butler.</p><p class="fcs" style="margin-top:26px">This diary belongs to<br>____________________</p>'))
# 2 how it works
pages.append(page('<div class="kick">Before you start</div><h1>How it works</h1>'
    f'<div class="bt">{cam(64)}<div><q>Good day. I shall be your practice companion for the next twelve weeks.</q><span class="who">the Butler</span></div></div>'
    '<ol class="steps"><li>On the left page, write what to practise. Tick a box each day you play it.</li>'
    '<li>Do the Butler’s mission. Then draw the mouth on the little face: how did today feel?</li>'
    '<li>On the right page, draw what you learned: notes, a rhythm, a chord.</li>'
    '<li>Week done? Colour that week’s key on the My goals page. Twelve keys make an octave, and an octave earns the certificate at the back.</li></ol>'
    '<p style="font-size:14px;color:#6d6f9c;margin-top:4px">No dates to keep up with: start any week, skip a week, carry on.</p>'
    '<p style="font-size:14px;margin:18px 0 0"><b>Written by Clara Sohyun Park</b></p>'
    '<p style="font-size:11px;color:#8a8cb0;margin-top:6px">© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.</p>', 1.25))
# 3-4 about, goals
g2 = zoom(goals, 1.2)
g2 = re.sub(r'(<div class="tbox"></div>)(<div class="tbox"></div>)(<div class="tbox"></div>)(<div class="tbox"></div>)', r'\1\2', g2)
g2 = g2.replace('</div></div><div class="foot">', '<div class="kk" style="margin-top:22px"><div class="l">My twelve weeks · colour a key for every week you finish</div>' + keys12(0, 420) + '</div></div></div><div class="foot">', 1)
pages += [zoom(about, 1.25), g2]
# 5-6 scales split
def scale_page(which):
    s = zoom(scales, 1.2).replace('<table class="ht tight"','<table class="ht tight sc"').replace('width:58%;border-bottom','width:30px;border-bottom')
    m = re.search(r'(<tbody>)(.*?)(</tbody>)', s, re.S); b = m.group(2); i = b.find('Minor scales')
    j = b.rfind('<tr>', 0, i)
    b = b[:j] if which == 'major' else b[j:]
    s = s[:m.start(2)] + b + s[m.end(2):]
    t = 'Major scales' if which == 'major' else 'Minor scales'
    s = s.replace('<h1>Scales</h1>', f'<h1>{t}</h1>')
    if which == 'major': s = s.replace(' For a minor scale, circle the form you are learning.', '')
    else: s = s.replace('Tick each step when it is steady three times in a row, and write the speed you reach. For a minor scale, circle the form you are learning.', 'Circle the form you are learning, tick each step when it is steady three times in a row, and write the speed.')
    return s
import sys; sys.path.insert(0, '/tmp/claude-0/cof'); import cof
k1, k2 = cof.keys_pages()
pages += [page(cof.dial_body(), 1.25), page(k1, 1.22), page(k2, 1.22)]   # her 1 Dec: the Scale finder wheel to colour; house keys with their topics   # her 1 Dec: scales as the circle of fifths; house keys
# 7 my pieces
# My pieces dropped (her 1 Dec layout: two house-key pages); 'Pieces I would love to play' stays on About me
# 8-31 twelve spreads
for n in range(1, 13):
    w = W[n - 1]; s = zoom(wk, 1.3)
    band = (f'<div class="bt">{cam(58)}<div><q>{w["line"]}</q><span class="who">the Butler</span></div></div>'
            f'<div class="ms"><span class="fbox"></span><b>Mission</b><span class="t">{w["mission"]}</span></div>')
    s = s.replace('<h1 style="margin-top:2px">This week</h1>', '<h1 style="margin-top:2px">This week</h1>' + band)
    s = s.replace('<div class="kick">My week</div>', f'<div class="kick">Week {n} of 12</div>')
    s = re.sub(r'<span class="dt">.*?</span>', '', s, count=1)
    rows = list(re.finditer(r'<tr><td style="border-right:1px solid #e2ddd0">.*?</tr>', s, re.S))
    for m in reversed(rows[7:]): s = s[:m.start()] + s[m.end():]
    s = re.sub(r'<div><b>Notes</b>(?:<span class="fl"></span>)+</div>', '<div><b>Notes</b>' + '<span class="fl"></span>' * 4 + '</div>', s)
    pages.append(s)
    d = zoom(dr, 1.3).replace('<div class="kick">My week</div>', f'<div class="kick">Week {n} of 12</div>')
    sv = list(re.finditer(r'<svg viewBox="0 0 644 [^"]*" style="width:100%;height:auto;display:block;margin:0 0 16px">.*?</svg>', d, re.S))
    for m in reversed(sv[2:]): d = d[:m.start()] + d[m.end():]
    # her 1 Dec: staff, keyboard, staff, keyboard
    sv = list(re.finditer(r'<svg viewBox="0 0 644 [^"]*" style="width:100%;height:auto;display:block;margin:0 0 16px">.*?</svg>', d, re.S))
    kbm = re.search(r'<div style="height:14px"></div>(<svg viewBox="-2 -2 .*?</svg>)', d, re.S)
    kb = kbm.group(1).replace('width:100%', 'width:82%').replace('display:block;margin:0 auto', 'display:block;margin:0 auto 26px')
    d = d[:kbm.start()] + d[kbm.end():]
    st = sv[1].group(0); d = d[:sv[1].start()] + '' + d[sv[1].end():]
    d = d.replace(sv[0].group(0), sv[0].group(0) + kb + st + kb, 1)
    d = d.replace('Notes, a rhythm, a chord, fingering: draw what you learned, your own way.', 'Draw what you learned this week, your own way.')
    pages.append(d)
# 32 certificate
pages.append(page('<div class="cert">' + cam(120, 'display:block;margin:0 auto') +
    '<div class="sm" style="margin-top:10px">The Piano Butler presents</div><h1>Twelve Weeks of Practice</h1>'
    '<p style="font-size:15px;margin:6px 0 20px;line-height:1.5">to the pianist named below, who practised, drew, frowned, smiled and kept going for twelve whole weeks.</p>'
    '<div class="ln"></div><div class="sm">Name</div><div style="height:14px"></div><div class="ln" style="width:44%"></div><div class="sm">Date</div>'
    '<div style="height:24px"></div><div class="sig">The Butler</div><div class="sm">Butler to the pianist</div>'
    '<p style="font-size:13px;color:#6d6f9c;margin-top:16px">All twelve keys coloured? Then the whole octave is yours.</p></div>', 1.3))
html = head.replace('</head>', CSS + '</head>') + '<body>' + ''.join(pages) + '</body></html>'
html = html.replace('@page { size: A4; margin: 0 }', '')
c = [0]
html = re.sub(r'<div class="foot"><span>\d*</span>', lambda m: (c.__setitem__(0, c[0] + 1), f'<div class="foot"><span>{c[0]+1}</span>')[1], html)
open('mini.html', 'w').write(html); print('pages', len(pages))
# booklet: A4 landscape, two A5 pages side by side, in saddle-stitch order (print double-sided, flip on short edge, fold)
sec = re.findall(r'<section[^>]*>.*?</section>', html, re.S); N = len(sec); assert N % 4 == 0
order = []
for i in range(N // 2):
    a, b = (N - 1 - i, i) if i % 2 == 0 else (i, N - 1 - i)
    order.append((a, b))
BCSS = '<style>@page{size:A4 landscape;margin:0} html{zoom:1} .sheet{width:1123px;height:794px;display:flex;page-break-after:always;overflow:hidden} .sheet .pg{zoom:0.7069;margin:0;page-break-after:auto;flex:none}</style>'
bh = html[:html.index('<body>')].replace('@page{size:A5;margin:0} html{zoom:0.7045}', '') + BCSS + '<body>' + ''.join(f'<div class="sheet">{sec[a]}{sec[b]}</div>' for a, b in order) + '</body></html>'
open('booklet.html', 'w').write(bh); print('sheets', len(order) // 2, order[:4])
# her 2 Dec: she liked seeing the booklet two pages at a time; a reading-order spread view (cover alone, then 2-3, 4-5 ... 30-31, back alone)
blank = '<section class="pg" style="background:#f3f2ee"></section>'
pairs = [(None, 0)] + [(i, i + 1) for i in range(1, N - 1, 2)] + [(N - 1, None)]
sp = lambda i: blank if i is None else sec[i]
vh = bh.split('<body>')[0] + '<body>' + ''.join(f'<div class="sheet">{sp(a)}{sp(b)}</div>' for a, b in pairs) + '</body></html>'
open('spreads.html', 'w').write(vh); print('spreads', len(pairs))
