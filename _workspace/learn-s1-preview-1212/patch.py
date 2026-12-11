#!/usr/bin/env python3
# Learn S1 preview, her 12 Dec 00:35-00:58 (claude/idea-queue.md "Now": D24, D25, "Print it" as pictures). Run from the repo root:
#   python3 _workspace/learn-s1-preview-1212/patch.py
# learn/s1-preview.html (held, noindex, not linked):
#   1. D24: one small grey line "By Clara Sohyun Park" under the title (plain text; links to about.html only once About is open).
#   2. "Print it": the two text cards become picture cards like the Single pages shelf (thumbnail of the chapter's own
#      Handbook and Workbook page from learn/print, title and "PDF" under it, the whole card the link; lazy-loaded).
#   3. D25: the "What works" block leaves Learn; one line in its place: "How I teach this: read the note ›" to the held post.
# printables/scales-seven-white-keys.html (held post) and its generator: the label above the title becomes
#   "Lesson notes · Clara Sohyun Park" (D25; shown in capitals by the page's CSS). "Try it yourself" waits for S1 to open.
# The generator (learn-gen-1203.py) is NOT changed: the same three changes go into it for every built chapter after her look.
import subprocess, os
def edit(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:80], s.count(old))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
# thumbnails, the shelf's size (606 x 858)
os.makedirs('learn/print/img', exist_ok=True)
for k in ('hb-s1', 'wb-s1'):
    subprocess.run(['pdftoppm', '-jpeg', '-jpegopt', 'quality=82', '-singlefile', '-scale-to-x', '606', '-scale-to-y', '858',
                    'learn/print/%s.pdf' % k, 'learn/print/img/%s' % k], check=True)
P = 'learn/s1-preview.html'
s0 = open(P, encoding='utf-8').read()
a, b = s0.index('<section class="ww">'), s0.index('</section>', s0.index('<section class="ww">')) + len('</section>')
WW = s0[a:b]
CSS_WW = s0[s0.index('<style>.ww{'):s0.index('</style>', s0.index('<style>.ww{')) + len('</style>')]
CSS_NEW = ('<style>.by{font-size:13px;font-weight:600;color:var(--soft);margin:-4px 0 14px}'
           '.prt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;max-width:440px}'
           '.prt a{display:block;padding:0;border:0;border-radius:0;background:none;text-decoration:none;color:inherit}'
           '.prt .pg{display:block;background:#fff;border:1px solid #d9d5c7;box-shadow:0 2px 3px rgba(38,41,107,.08),0 6px 14px rgba(38,41,107,.10);transition:transform .2s}'
           '.prt .pg img{display:block;width:100%;height:auto}.prt a:hover .pg{transform:translateY(-6px) rotate(-.6deg)}'
           '.prt b{display:block;margin-top:10px;font-family:PF;font-size:17px;line-height:1.25}'
           '.prt span.c{display:block;margin-top:2px;font-size:13px;line-height:1.4;color:var(--soft)}'
           '.howi{margin:30px 0 0;font-size:17px;font-weight:600}.howi a{color:var(--coral);text-decoration:none}.howi a:hover{text-decoration:underline}</style>')
PRT_OLD = ('<div class="prt"><a href="print/hb-s1.pdf" target="_blank" rel="noopener"><b>Read it</b><span>Handbook page · PDF</span></a>'
           '<a href="print/wb-s1.pdf" target="_blank" rel="noopener"><b>Write it</b><span>Workbook page · PDF</span></a></div>')
PRT_NEW = ('<div class="prt"><a href="print/hb-s1.pdf" target="_blank" rel="noopener"><span class="pg"><img src="print/img/hb-s1.jpg" alt="The Handbook page for this chapter" loading="lazy" width="606" height="858"></span><b>Read it</b><span class="c">Handbook page · PDF</span></a>'
           '<a href="print/wb-s1.pdf" target="_blank" rel="noopener"><span class="pg"><img src="print/img/wb-s1.jpg" alt="The Workbook page for this chapter" loading="lazy" width="606" height="858"></span><b>Write it</b><span class="c">Workbook page · PDF</span></a></div>')
edit(P, [
    ('<!-- held preview of S1 as an open chapter (11 Dec); learn/s1.html stays the locked card -->',
     '<!-- held preview of S1 as an open chapter (11 Dec; 12 Dec: name line D24, "What works" out D25, Print it as pictures); learn/s1.html stays the locked card -->'),
    (CSS_WW, CSS_NEW),
    ('<h1>Major scales: the same steps in every key</h1></div></div>',
     '<h1>Major scales: the same steps in every key</h1><p class="by">By Clara Sohyun Park</p></div></div>'),
    (PRT_OLD, PRT_NEW),
    (WW, '<p class="howi"><a href="../printables/scales-seven-white-keys.html">How I teach this: read the note ›</a></p>'),
])
for f in ('printables/scales-seven-white-keys.html', '_workspace/scales-pieces/make-no3-page.py'):
    edit(f, [('Scales · how I teach them', 'Lesson notes · Clara Sohyun Park')])
print('ok')
