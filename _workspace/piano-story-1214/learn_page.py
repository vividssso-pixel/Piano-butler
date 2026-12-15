#!/usr/bin/env python3
"""learn/f8-preview.html: a held preview of the new chapter F8, The piano's story, made from learn/s1-preview.html's own
head, header and script (the Learn generator's inputs are not in the repo, so its output is reused as the template).
noindex, nofollow; no link from any page; no sitemap line. Usage: learn_page.py <learn dir>"""
import sys, re, hashlib
D = sys.argv[1]; H = hashlib.md5(open(f'{D}/../books/read/index-preview.html', 'rb').read()).hexdigest()[:8]   # 15 Dec: the frame's URL carries the Read & listen page's hash
s = open(f'{D}/s1-preview.html', encoding='utf-8').read()
head, rest = s.split('<body>', 1); script = rest[rest.index('<script>var CHK='):]
T = 'The piano’s story'; DESC = 'The piano’s story in five short episodes: from the harpsichord to today’s grand, with Bach, Mozart, Beethoven, Chopin and Debussy.'
head = head.replace('<!-- held preview of S1 as an open chapter (11 Dec; 12 Dec: name line D24, "What works" out D25, Print it as pictures); learn/s1.html stays the locked card -->',
                    '<!-- held preview of F8, a new chapter in five episodes (14 Dec 2026, Director\'s notes 13:57 and 14:39): not linked, not in the sitemap; no learn/f8.html card yet -->')
head = head.replace('<link rel="canonical" href="https://thepianobutler.com/learn/s1.html">', '')
head = re.sub(r'<title>.*?</title>', f'<title>{T} | Piano Butler</title>', head)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + DESC, head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + DESC, head)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + T + ' | Piano Butler', head)
assert 'noindex, nofollow' in head and 'S1' not in head and 'Major scales' not in head, 'template changed'
hdr = rest[:rest.index('<main>')]
main = ('<main><div class="hd"><a class="mini" href="index.html" title="All lessons" style="--k:#26296b"><span class="ix"><b>8</b><i>&#9835;</i></span><span class="big">8</span></a>'
        '<div class="hdt"><div class="kick">Learn · Shape and style · 8 · The piano’s story</div><h1>The piano’s story</h1><p class="by">By Clara Sohyun Park</p></div></div>'
        '<div class="dlg"><p class="b"><span>The Butler</span>“Here is the piano’s story, Clara, in <b>five short episodes</b>: pluck, push, strike; the light Viennese piano; the piano grows; the singing piano; colours of sound.”</p>'
        '<p class="c"><span>Clara</span>“So the name says what it can do?”</p>'
        '<p class="b"><span>The Butler</span>“Exactly. And in each episode: the instrument, <b>one thing good to know</b> for how you play today, and <b>a composer</b>.”</p></div>'
        '<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Listen to the chapter</h2><p style="margin:0 0 10px;color:var(--soft);font-size:15px">The Butler and Clara, five episodes, about eleven minutes in all. Press play.</p>'
        '<iframe id="rl" src="../books/read/index-preview.html?embed=1&amp;v=' + H + '#F8" title="Read and listen: The piano’s story" style="width:100%;height:900px;border:1px solid var(--line);border-radius:14px;background:#fff"></iframe>'
        '<p class="note">For parents: no need to read music. Your child can listen and try this alone, five minutes a day.</p><p class="next"><a href="index.html">All lessons</a></p></main>')
out = head + '<body>' + hdr + main + script.replace("var CHK='S1'", "var CHK='F8'")
open(f'{D}/f8-preview.html', 'w', encoding='utf-8').write(out); print('wrote', len(out))
