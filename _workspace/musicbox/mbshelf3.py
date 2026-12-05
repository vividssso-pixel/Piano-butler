# The Music Box on the books shelf (her 4 Dec 13:53: 'the Music Box does not show here'): three books, a part each, one PDF per song.
# Writes shelfout/4 Music Box/*.pdf, shelfout/_thumbs/mbN-NN.jpg, shelfout/mb-fragment.html (the whole s-mb section) and shelf.json (Book 1, old format).
import json, os, subprocess, re, shutil, html
from pypdf import PdfReader
O = 'shelfout/'; shutil.rmtree(O, ignore_errors=True); os.makedirs(O + '4 Music Box'); os.makedirs(O + '_thumbs')
slug = lambda x: re.sub('-+', '-', ''.join(c if c.isascii() and c.isalnum() else '-' for c in __import__('unicodedata').normalize('NFKD', x.lower().replace('’', '').replace("'", '')).encode('ascii', 'ignore').decode())).strip('-')   # plain letters only, so links survive any disk
plain = lambda t: html.unescape(re.sub('<[^>]+>', '', t))
def short(t, n=150):
    t = plain(t); out = ''
    for s in re.split(r'(?<=[.!?])\s+', t):
        if out and len(out) + len(s) > n: break
        out += (' ' if out else '') + s
    return out
BOOKS = [(1, 'me', 17, 'Roots · Block chord', 'Fifteen songs in letters and beat boxes. Left hand: one key, then two keys together.'),
         (2, 'mf', 15, 'Waltz style · Broken chord', 'Every song on five lines, the letters still inside the notes at first. Left hand: the waltz and the broken chord.'),
         (3, 'mg', 12, 'Zigzag · Alberti bass', 'Plain notes, the bass staff, then a lead sheet. Left hand: Zigzag, Alberti bass, and your own choice.'),
         (4, 'mh', 11, 'Seventh chords · Pedal · Minor', 'A first draft: seventh chords, the wide left hand and the pedal, minor colours. Bach, Satie, Schubert, Schumann, Tchaikovsky.'),
         (5, 'mi', 6, 'Inversions, walking bass, fills, secondary dominants', 'Rebuilt as an accompaniment book: Unit 1 (inversions and a walking bass) is in; Units 2 and 3 come next.')]
btn = ''; panels = ''; cards1 = []
for n, p, cnt, pats, about in BOOKS:
    cards = ''; songs = 0
    for i in range(cnt):
        d = json.load(open(f'{p}{i}.json')); g = d['gig']; front = bool(g.get('front'))
        title = d['title']; lab = d.get('label', '')
        if front and i == 0: topic, desc = 'Start here', 'What is in the book, how to use it, and where the tunes come from.' if len(g['front']) > 1 else 'What is in the book.'
        elif front: topic, desc = 'The last page', 'Every left-hand pattern of this book on one page, to play again and tick.'
        else: topic, desc = lab + ((' · ' + g['today']) if g.get('today') else ''), short(g['job']); songs += 1
        f = f'4 Music Box/music-box-{n}-{i:02d}-{slug(title)}.pdf'; th = f'_thumbs/mb{n}-{i:02d}.jpg'
        shutil.copy(f'lesson-{p}{i}.pdf', O + f)
        subprocess.run(['pdftoppm', '-jpeg', '-jpegopt', 'quality=82', '-r', '60', '-f', '1', '-l', '1', '-singlefile', f'lesson-{p}{i}.pdf', O + th[:-4]], check=True)
        pg = len(PdfReader(f'lesson-{p}{i}.pdf').pages); meta = f'{pg} page' + ('s' if pg > 1 else '')
        e = html.escape
        cards += (f'<div class="card"><a class="sheet" href="{f}" target="_blank"><img src="{th}" alt="" loading="lazy"></a><div class="txt"><div class="topic">{e(topic)}</div><h3>{e(title)}</h3><p>{e(desc)}</p>\n'
                  f'<div class="foot"><span class="meta">{meta}</span><a class="btn" href="{f}" target="_blank">Open</a></div></div></div>')
        if n == 1: cards1.append([topic, title, desc, f, th, '', pg])
    btn += (f'<button type="button" class="book" data-book="mb{n}" aria-expanded="false"><span class="cv nwx"><span class="fr"><span class="se">The Piano Butler</span><span class="ki" style="color:#e4572e">Songbook</span>'
            f'<span class="ti">Music Box {n}</span><span class="dv" style="border-color:#26296b"></span><span class="bl">{pats}</span></span></span><span class="cap"><b>Music Box {n}</b><span>{songs} songs · tap to open</span></span></button>')
    panels += (f'<section class="panel" id="p-mb{n}" hidden><div class="ph"><h2>The Piano Butler · Music Box {n}</h2><a class="whole" href="Whole books (later)/music-box-{n}-draft.pdf" target="_blank">The whole draft as one PDF</a></div>'
               f'<p class="lead" style="margin:10px 0 0">{about}</p>\n<div class="grid">{cards}</div></section>')
# a fourth door (her 4 Dec 17:16: 'let me see everything here'): the songs resting outside Book 1, and the older whole drafts
cards = ''; k = 0
while os.path.exists(f'ms{k + 1}.json'):
    k += 1; d = json.load(open(f'ms{k}.json')); g = d['gig']; title = d['title']
    f = f'4 Music Box/music-box-resting-{k:02d}-{slug(title)}.pdf'; th = f'_thumbs/mbr-{k:02d}.jpg'
    shutil.copy(f'lesson-ms{k}.pdf', O + f)
    subprocess.run(['pdftoppm', '-jpeg', '-jpegopt', 'quality=82', '-r', '60', '-f', '1', '-l', '1', '-singlefile', f'lesson-ms{k}.pdf', O + th[:-4]], check=True)
    pg = len(PdfReader(f'lesson-ms{k}.pdf').pages); e = html.escape
    cards += (f'<div class="card"><a class="sheet" href="{f}" target="_blank"><img src="{th}" alt="" loading="lazy"></a><div class="txt"><div class="topic">Resting · was in Music Box 1</div><h3>{e(title)}</h3><p>{e(short(g["job"]))}</p>\n'
              f'<div class="foot"><span class="meta">{pg} page{"s" if pg > 1 else ""}</span><a class="btn" href="{f}" target="_blank">Open</a></div></div></div>')
btn += ('<button type="button" class="book" data-book="mbr" aria-expanded="false"><span class="cv nwx"><span class="fr"><span class="se">The Piano Butler</span><span class="ki" style="color:#e4572e">Songbook</span>'
        '<span class="ti">Resting</span><span class="dv" style="border-color:#26296b"></span><span class="bl">Songs taken out of Book 1 · older drafts</span></span></span>'
        f'<span class="cap"><b>Resting songs, older drafts</b><span>{k} songs · tap to open</span></span></button>')
panels += ('<section class="panel" id="p-mbr" hidden><div class="ph"><h2>Music Box · resting songs and older drafts</h2><span class="whole">Nothing here is deleted</span></div>'
           '<p class="lead" style="margin:10px 0 0">These songs were in Music Box 1 before it was cut to fifteen. Any of them can come back, or move to a later book.</p>'
           '<div class="nwl"><a href="Whole books (later)/music-box-1-old-order-draft.pdf" target="_blank">Music Box 1 · the first order (whole draft)</a>'
           '<a href="Whole books (later)/music-box-2-old-order-draft.pdf" target="_blank">Music Box 2 · the first order (whole draft)</a>'
           '<a href="Whole books (later)/music-box-5-first-draft.pdf" target="_blank">Music Box 5 · the first draft: six complete pieces (Air, Entertainer, Brahms waltz, two Chopin preludes, Für Elise)</a>'
           '<a href="Whole books (later)/music-box-3-old-plan-draft.pdf" target="_blank">Music Box 3 · the first plan, folk songs (whole draft)</a></div>'
           f'\n<div class="grid">{cards}</div></section>')
frag = ('<section class="series" id="s-mb" hidden><div class="ph"><h2>The Music Box</h2><span class="whole">Books 1 to 4, and the start of 5 · tap one to see its songs</span></div>'
        '<p class="lead" style="margin:10px 0 0">Famous tunes with a left hand that grows: from one key a bar to choosing your own accompaniment. Drafts; Book 5 is being rebuilt as an accompaniment book, Book 6 comes next.</p>'
        f'<div class="shelf">{btn}</div>{panels}</section>')
open(O + 'mb-fragment.html', 'w').write(frag)
json.dump({'book': ['mbS', 'mb', 'Songs', 'The Piano Butler', 'Songbook', 'Music Box 1', 'Both hands in beat boxes, one song a page', 'Whole books (later)/music-box-1-draft.pdf'], 'cards': cards1},
          open(O + '4 Music Box/shelf.json', 'w'), ensure_ascii=False, indent=1)
print(len(os.listdir(O + '4 Music Box')) - 1, 'pdfs', len(os.listdir(O + '_thumbs')), 'thumbs', len(frag), 'chars')
