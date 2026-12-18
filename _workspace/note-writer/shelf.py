# Split each Note Writer book into its weeks (PDF + thumbnail) and write the shelf's Note Writer section.
import json, subprocess, html, os, sys, importlib
import pypdf
sys.argv = ['x']
import books, keys, minors
OUT = 'shelf'; os.makedirs(f'{OUT}/nw', exist_ok=True); os.makedirs(f'{OUT}/thumbs', exist_ok=True)
SUB = {1: 'Middle C', 2: 'The whole staff', 3: 'Ledger lines', 4: 'Sharps and flats', 5: 'D and B\u266D major', 6: 'A and E\u266D major', 7: 'E and A\u266D major', 8: 'B and D\u266D major', 9: 'All twelve keys', 10: 'A and E minor', 11: 'D and B minor', 12: 'G and F♯ minor', 13: 'C and C♯ minor', 14: 'F and G♯ minor', 15: 'B♭ and E♭ minor'}
def week_titles(n):
    if n == 1:
        import book
        return [(w['title'], w['tune'][0]) for w in book.WEEKS]
    return [(w['title'], w['tune'][0]) for w in books.BOOKS[n]['weeks']]
def plain(t):
    return t.replace('{', '').replace('}', '')
sections = []
for n in range(1, 16):
    src = f'Note Writer Book {n} (letters).pdf'; r = pypdf.PdfReader(src)
    wt = week_titles(n)
    parts = [('00', 'Start here', 'Cover, how to use this book and my progress', '', 1, 2)]; p = 3
    for i, (t, tune) in enumerate(wt): parts.append((f'{i + 1:02d}', f'Week {i + 1}', plain(t), tune, p, p + 5)); p += 6
    parts.append(('10', 'Week 10', 'Check-up and certificate', 'All the tunes again, my speed checks', p, p + 3)); p += 4
    parts.append(('11', 'Answers', 'For the teacher or a grown-up', '', p, len(r.pages)))
    cards = ''
    for k, lab, t, tune, a, b in parts:
        w = pypdf.PdfWriter(); [w.add_page(r.pages[i]) for i in range(a - 1, b)]
        fn = f'note-writer-{n}-{k}-{lab.lower().replace(" ", "-")}.pdf'; w.write(f'{OUT}/nw/{fn}')
        subprocess.run(['pdftoppm', '-r', '52', '-f', str(a), '-l', str(a), '-singlefile', '-jpeg', '-jpegopt', 'quality=85', src, f'{OUT}/thumbs/nw{n}-{k}'], check=True)
        href = '6 Note Writer/' + fn
        cards += (f'<div class="card"><a class="sheet" href="{href}" target="_blank"><img src="_thumbs/nw{n}-{k}.jpg" alt="" loading="lazy"></a><div class="txt"><div class="topic">{lab}</div><h3>{html.escape(t)}</h3>'
                  f'<p>{html.escape(tune)}</p>\n<div class="foot"><span class="meta">{b - a + 1} pages · pp. {a}–{b}</span><a class="btn" href="{href}" target="_blank">Open</a></div></div></div>')
    for nm in ('letters', 'Do Re Mi'):
        subprocess.run(['cp', f'Note Writer Book {n} ({nm}).pdf', f'{OUT}/nw/Note Writer Book {n} (whole, {nm}).pdf'], check=True)
    sections.append((n, cards))
btns = ''.join(f'<button type="button" class="book" data-book="nw{n}" aria-expanded="false"><span class="cv nwx"><span class="fr"><span class="se">The Piano Butler</span>'
               f'<span class="ki" style="color:#e4572e">Note Writer</span><span class="ti">Book {n}</span><span class="dv" style="border-color:#26296b"></span><span class="bl">{SUB[n]} · Term {n}</span></span></span>'
               f'<span class="cap"><b>Book {n} · {SUB[n]}</b><span>10 weeks · tap to open</span></span></button>' for n in range(1, 16))
panels = ''.join(f'<section class="panel" id="p-nw{n}" hidden><div class="ph"><h2>Note Writer · Book {n} · {SUB[n]}</h2>'
                 f'<a class="whole" href="6 Note Writer/Note Writer Book {n} (whole, letters).pdf" target="_blank">The whole book as one PDF</a></div>'
                 f'<div class="nwl"><a href="6 Note Writer/Note Writer Book {n} (whole, letters).pdf" target="_blank">Book {n} · letter names (C D E)</a><a href="6 Note Writer/Note Writer Book {n} (whole, Do Re Mi).pdf" target="_blank">Book {n} · Do Re Mi</a></div>'
                 f'<div class="grid">{cards}</div></section>' for n, cards in sections)
sec = ('<section class="series" id="s-nw" hidden><div class="ph"><h2>The Note Writer</h2><span class="whole">15 books, one a term · tap one to see its weeks</span></div>'
       '<p class="lead" style="margin:10px 0 0">Homework for the six days between lessons: one page a day, the range a little wider every week. Each book: ten weeks of six pages, a check-up, a certificate and the answers.</p>'
       f'<div class="shelf">{btns}</div>{panels}</section>\n')
open(f'{OUT}/nw-section.html', 'w').write(sec)
print('ok', len(sec))
