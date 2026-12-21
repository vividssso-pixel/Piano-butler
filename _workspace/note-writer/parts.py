# Cut the rebuilt Note Writer Book 1 into its shelf parts (letters) and make thumbnails.
# python3 parts.py <letters.pdf> <outdir>   (page layout from nw1.py: cover + how-to, ten weeks of 5, two holiday weeks of 3, certificate + answers)
import sys, json, pymupdf
from PIL import Image
src, out = sys.argv[1:3]
D = pymupdf.open(src); n = len(D)
parts = [('00', 'Start here', 'Cover, how to use this book and my progress', 1, 2)]
p = 3
titles = ['Treble clef: C, D, E', 'Treble clef: F and G', 'Treble clef: C to G', 'Bass clef: C, B, A', 'Bass clef: G and F', 'Bass clef: F to C',
          'Both staves round middle C', 'Both staves: write them', 'Both staves: 2nds and 3rds', 'Both staves: all nine notes']
for w in range(1, 11): parts.append((f'{w:02d}', f'Week {w}', titles[w - 1], p, p + 4)); p += 5
for h in (1, 2): parts.append((f'{10 + h:02d}', f'Holiday week {h}', 'Light review, no new notes', p, p + 2)); p += 3
parts.append(('13', 'The end', 'Certificate and answers', p, n))
assert parts[-1][3] <= n
meta = []
for k, lab, t, a, b in parts:
    o = pymupdf.open(); o.insert_pdf(D, from_page=a - 1, to_page=b - 1)
    o.set_metadata({'title': f'Note Writer Book 1 · {lab} | Piano Butler', 'author': 'Piano Butler'})
    fn = f'nw-b1-{k}.pdf'; o.save(f'{out}/{fn}', garbage=3, deflate=True)
    pix = D[a - 1].get_pixmap(dpi=60); im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    im.thumbnail((360, 510)); im.save(f'{out}/nwb1-{k}.jpg', quality=85)
    meta.append(dict(k=k, lab=lab, t=t, a=a, b=b, fn=fn, n=b - a + 1))
json.dump(meta, open(f'{out}/parts.json', 'w'), indent=1); print(len(meta), 'parts', n, 'pages')
