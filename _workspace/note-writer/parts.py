# Cut the rebuilt Note Writer Book 1 into its shelf parts (letters) and make thumbnails.
# python3 parts.py <letters.pdf> <outdir> [book number, default 1]   (page layout from nw1.py: cover + how-to, ten weeks of 5, two review weeks of 3, certificate + answers)
import sys, json, pymupdf
from PIL import Image
src, out = sys.argv[1:3]; bk = int(sys.argv[3]) if len(sys.argv) > 3 else 1
D = pymupdf.open(src); n = len(D)
parts = [('00', 'Start here', 'Cover, how to use this book and my progress', 1, 2)]
p = 3
titles = ['Treble clef: C, D, E', 'Treble clef: F and G', 'Treble clef: C to G', 'Bass clef: C, B, A', 'Bass clef: G and F', 'Bass clef: F to C',
          'Both staves round middle C', 'Both staves: write them', 'Both staves: 2nds and 3rds', 'Both staves: all nine notes']
if bk == 3:
    titles = ['Sharps: F♯ and C♯', 'Flats: B♭ and E♭', 'Naturals', 'Bass clef: F♯ and B♭', 'Tones and semitones', 'G major: one sharp',
              'F major: one flat', 'Bass clef in G major', 'Bass clef in F major', 'Signs on both staves']
if bk == 4:
    titles = ['Above the treble staff: A, B, C', 'Below the bass staff: E, D, C', 'Below the treble staff: B and A', 'Above the bass staff: D and E',
              'Treble clef, high and low', 'Bass clef, low and high', 'G major, with ledger lines', 'F major, with ledger lines',
              'Treble clef: every ledger line', 'Bass clef: every ledger line']
if bk == 5:
    titles = ['D major: F♯ and C♯', 'D major in the bass clef', 'A major: three sharps', 'A major in the bass clef', 'B♭ major: B♭ and E♭',
              'B♭ major in the bass clef', 'E♭ major: three flats', 'E♭ major in the bass clef', 'A major, treble clef', 'B♭ major, bass clef']
if bk == 6:
    titles = ['E major: four sharps', 'E major in the bass clef', 'B major: five sharps', 'B major in the bass clef', 'A♭ major: four flats',
              'A♭ major in the bass clef', 'D♭ major: five flats', 'D♭ major in the bass clef', 'F♯ major, treble clef', 'F♯ major, bass clef']
if bk == 7:
    titles = ['A minor: the relative minor of C major', 'A minor in the bass clef', 'E minor: one sharp', 'D minor: one flat', 'B minor: two sharps',
              'G minor: two flats', 'C minor: three flats', 'E minor in the bass clef', 'D minor in the treble clef', 'C minor in the bass clef']
if bk == 8:
    titles = ['F♯ minor: three sharps', 'F minor: four flats', 'C♯ minor: four sharps', 'B♭ minor: five flats', 'G♯ minor: five sharps',
              'E♭ minor: six flats', 'The melodic minor: A minor', 'The melodic minor: G minor', 'The melodic minor: E minor', 'The melodic minor: D minor']
if bk == 2:
    titles = ['Treble clef: A, B, C', 'Treble clef: D and E', 'Treble clef: F and G', 'Bass clef: E, D, C', 'Bass clef: B, A, G', 'Bass clef: F, every line and space',
              'Both staves: notes you always know', 'Both staves: write them', 'Both staves: 2nds to 5ths', 'Both staves: every line and space']
for w in range(1, 11): parts.append((f'{w:02d}', f'Week {w}', titles[w - 1], p, p + 4)); p += 5
for h in (1, 2): parts.append((f'{10 + h:02d}', f'Review week {h}', 'Light review, no new notes', p, p + 2)); p += 3
parts.append(('13', 'The end', 'Certificate and answers', p, n))
assert parts[-1][3] <= n
meta = []
for k, lab, t, a, b in parts:
    o = pymupdf.open(); o.insert_pdf(D, from_page=a - 1, to_page=b - 1)
    o.set_metadata({'title': f'Note Writer Book {bk} · {lab} | Piano Butler', 'author': 'Piano Butler'})
    fn = f'nw-b{bk}-{k}.pdf'; o.save(f'{out}/{fn}', garbage=3, deflate=True)
    pix = D[a - 1].get_pixmap(dpi=60); im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    im.thumbnail((360, 510)); im.save(f'{out}/nwb{bk}-{k}.jpg', quality=85)
    meta.append(dict(k=k, lab=lab, t=t, a=a, b=b, fn=fn, n=b - a + 1))
json.dump(meta, open(f'{out}/parts.json', 'w'), indent=1); print(len(meta), 'parts', n, 'pages')
