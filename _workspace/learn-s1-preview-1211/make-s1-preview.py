#!/usr/bin/env python3
# Learn S1 "Major scales" as a held preview of an open chapter page (Director's note 22:16, job 5; claude/what-works-2026-12-11.md).
# learn/s1.html (the locked card) and the generator's public output stay as they are. Run from the repo root:
#   python3 _workspace/learn-s1-preview-1211/make-s1-preview.py
# -> learn/s1-preview.html (noindex, not linked), learn/print/hb-s1.pdf (Handbook p. 75), learn/print/wb-s1.pdf (Workbook p. 73).
# Same form as the 25 built chapters (learn/p9.html is the template): the opening dialogue (here the chapter's own first lines from the
# Read & listen script, word for word), the reader with audio (index-preview.html#S1), the drill over the page (the chapter's own next
# step in Read & listen: scales, "Build the scale", level 3), the print links; plus the new last part "What works" (from No. 3, e2b03b3).
import json, re, subprocess, os
R = '.'
s = open('learn/p9.html', encoding='utf-8').read()
rl = open('books/read/index.html', encoding='utf-8').read()
CH, _ = json.JSONDecoder().raw_decode(rl[rl.index('const CH = ') + 11:])
S1 = [c for c in CH if c.get('k') == 'S1'][0]
assert S1['pages'] == [75] and S1['nx']['wb'][1] == 'p. 73' and S1['nx']['dr'][0] == ['scales', 'Build the scale', 3]
L = S1['clips'][0]['l']
lines = [l for l in L if l.get('who') in ('B', 'P')]
B1, P1, B2 = lines[0]['text'], lines[1]['text'], lines[2]['text']
assert B1.startswith('A scale climbs') and P1.startswith('It sounds like') and B2.startswith('And every major scale')
# print PDFs: the page whose printed number is n
def npages(pdf): return int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
def num(pdf, i):
    lay = [l.strip() for l in subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', pdf, '-'], capture_output=True, text=True).stdout.splitlines() if l.strip()]
    return int(lay[-1]) if lay and lay[-1].isdigit() else None
for kind, book, page in (('hb', 'Claude outputs/Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf', 75),
                         ('wb', 'Claude outputs/Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf', 73)):
    idx = [i for i in range(1, npages(book) + 1) if num(book, i) == page]
    assert idx, (kind, page)
    out = 'learn/print/%s-s1.pdf' % kind
    subprocess.run(['qpdf', '--empty', '--pages', book, str(idx[0]), '--', out], check=True)
    assert npages(out) == 1 and num(out, 1) == page, out
    print(out, 'from', book.split('/')[-1], 'physical', idx[0], 'printed', page)
def one(old, new, n=1):
    global s
    assert s.count(old) == n, (old[:70], s.count(old)); s = s.replace(old, new)
HL = 'Major scales: the same steps in every key'
DESC = 'Every major scale takes the same steps: tone, tone, semitone, tone, tone, tone, semitone. Listen, then build the scale.'
one('<meta name="robots" content="noindex, nofollow"><!-- held: her check first (4 Dec) -->', '<meta name="robots" content="noindex, nofollow"><!-- held preview of S1 as an open chapter (11 Dec); learn/s1.html stays the locked card -->')
one('<link rel="canonical" href="https://thepianobutler.com/learn/p9.html">', '<link rel="canonical" href="https://thepianobutler.com/learn/s1.html">')
s = s.replace('Count the gap between two notes | Piano Butler', HL + ' | Piano Butler')
s = s.replace('Count the notes, not the gaps. C to E is a third: count both ends.', DESC)
main0 = s[s.index('<main>'):s.index('</main>') + 7]
def bold(t, phrase): assert phrase in t; return t.replace(phrase, '<b>%s</b>' % phrase, 1)
dlg = ('<div class="dlg"><p class="b"><span>The Butler</span>“%s”</p><p class="c"><span>Clara</span>“%s”</p><p class="b"><span>The Butler</span>“%s”</p></div>'
       % (bold(B1, 'A scale climbs from a home note, the key note,'), P1, bold(B2, 'tone, tone, semitone, tone, tone, tone, semitone')))
IMG = '../printables/img/sheets/scales-seven-white-keys-'
ww = ('<section class="ww"><h2 style="font-family:PF;font-size:24px;margin:34px 0 2px">What works</h2>'
      '<p class="ww-by">From my lessons · Clara Sohyun Park</p><p class="ww-big">The way that sticks.</p>'
      '<p class="key">Most students learn scales one at a time. Then they forget them.</p>'
      '<p>So I start everyone from one rule you can see on the keyboard, played in all twelve keys. Because it is easier to remember, my students start to enjoy scales.</p>'
      '<p class="key">Fingers first, then C major.</p><p>One piece of information at a time: the fingers come first, then the keys.</p>'
      '<ol class="do"><li>Right hand alone: C major up and down.</li><li>Left hand alone: the same.</li><li>Slow and even, without stopping.</li></ol>'
      '<figure><img src="%sc-right.jpg" alt="C major, right hand, on the piano keyboard: fingers 1 2 3 1 2 3 4 5, the thumb on C and F" width="698" height="336" loading="lazy"><figcaption>C major, right hand. The thumb tucks under onto F.</figcaption></figure>'
      '<figure><img src="%sc-left.jpg" alt="C major, left hand, on the piano keyboard: fingers 5 4 3 2 1 3 2 1, the thumb on G and C" width="696" height="336" loading="lazy"><figcaption>C major, left hand. Coming down: 1 2 3, then 1 2 3 4 5.</figcaption></figure>'
      '<aside class="say"><p class="say-h">What I see most</p><p class="key">Left hand, coming down.</p><p>Students often play 1 2 3 4 and then 1 2 3. It is 1 2 3, then 1 2 3 4 5: the same numbers as the right hand going up.</p><p>When I see it, I say the numbers again, and the student plays it again.</p></aside>'
      '<p class="key">Then we look at the keys.</p><p>In the right hand, the thumb plays notes 1 and 4: both white keys. That pattern takes you to the next key.</p>'
      '<figure><img src="%sd-right.jpg" alt="D major, right hand, on the piano keyboard: the thumb on D and G, finger 3 on F sharp, finger 4 on C sharp" width="698" height="338" loading="lazy"><figcaption>D major, right hand: the thumb on D and G, both white.</figcaption></figure>'
      '<p>The thumb always looks for a white key. Only F major in the right hand and B major in the left hand change.</p></section>') % (IMG, IMG, IMG)
WWCSS = ('<style>.ww{color:#26296b}.ww p{font-size:18px;line-height:1.6;margin:0 0 14px}.ww .ww-by{font-size:13px;font-weight:700;letter-spacing:.06em;color:var(--soft);margin:0 0 6px}'
         '.ww .ww-big{font-family:PF;font-size:30px;line-height:1.15;font-weight:900;margin:0 0 18px}.ww .key{font-weight:800;margin-bottom:6px}.ww ol.do{font-size:18px;line-height:1.6;margin:0 0 16px;padding-left:24px}'
         '.ww figure{margin:6px 0 18px}.ww figure img{width:100%;height:auto;display:block;border:1px solid var(--line);border-radius:8px;background:#fff}.ww figcaption{font-size:14px;color:var(--soft);margin-top:6px}'
         '.ww .say{background:#fdf1ec;border-radius:12px;padding:14px 18px;margin:4px 0 20px}.ww .say-h{font-size:12px!important;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c0431f;margin:0 0 6px!important}</style>')
main = ('<main><div class="hd"><a class="mini" href="index.html" title="All lessons" style="--k:#26296b"><span class="ix"><b>1</b><i>&#9835;</i></span><span class="big">1</span></a>'
        '<div class="hdt"><div class="kick">Learn · Scales and keys · 1 · Major scales</div><h1>%s</h1></div></div>' % HL + dlg +
        '<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Listen to the chapter</h2><p style="margin:0 0 10px;color:var(--soft);font-size:15px">The Butler and Clara, a few minutes. Press play.</p>'
        '<iframe id="rl" src="../books/read/index-preview.html?embed=1#S1" title="Read and listen: Major scales" style="width:100%;height:900px;border:1px solid var(--line);border-radius:14px;background:#fff"></iframe>'
        '<h2 id="chk" style="font-family:PF;font-size:24px;margin:28px 0 6px">✓ Check it</h2><p style="margin:0 0 10px;color:var(--soft);font-size:15px">Ten quick questions. Right here, no new page.</p>'
        '<iframe id="dr" src="../drills.html?drill=scales&tab=drill&level=3" title="Check it" loading="lazy" style="width:100%;height:620px;border:1px solid var(--line);border-radius:14px;background:#fbfaf6"></iframe>'
        '<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Print it</h2><p style="margin:0 0 10px;color:var(--soft);font-size:15px">For the piano lid, the fridge or the car. Pencils welcome. Crayons, if you must.</p>'
        '<div class="prt"><a href="print/hb-s1.pdf" target="_blank" rel="noopener"><b>Read it</b><span>Handbook page · PDF</span></a><a href="print/wb-s1.pdf" target="_blank" rel="noopener"><b>Write it</b><span>Workbook page · PDF</span></a></div>'
        + ww +
        '<p class="note">For parents: no need to read music. Your child can listen and try this alone, five minutes a day.</p><p class="next"><a href="index.html">All lessons</a></p></main>')
s = s.replace(main0, main)
one("var CHK='P9';", "var CHK='S1';")
one('</head>', WWCSS + '</head>')
assert 'p9' not in s.lower().replace('learn/p9', ''), [m.start() for m in re.finditer('p9', s.lower())][:5]
open('learn/s1-preview.html', 'w', encoding='utf-8').write(s)
print('learn/s1-preview.html', len(s))
