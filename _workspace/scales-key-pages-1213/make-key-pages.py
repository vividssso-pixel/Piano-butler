#!/usr/bin/env python3
"""One web page per key for the Scales book (her 13 Dec 19:14-19:15 "웹사이트 안에서 보이게", option A; Director's note 19:17).
TWO SAMPLES first (C major, D minor), held: robots noindex, nofollow; no sitemap entry; no link from any open page.

Every fingering is READ from the Scales book's own generator, never typed here:
  _workspace/book-v3/scbook.py        RH, LH, RHF, LHB (white-key majors), BLK (black-key majors)
  sc/book2.py  (scale-chord-src tgz)  MAJF (majors), minf (white-key harmonic minors), BMIN (black-key harmonic minors)
  sc/book3.py  (scale-chord-src tgz)  minf (white-key natural and melodic minors)
The book page for "Print this key" is found by searching the printed book (printables/pdf/scales.pdf) for the key's own
heading on its SCALES / CONTINUED pages, and cut from it unchanged (qpdf).

python3 make-key-pages.py <scbook.py> <book2.py> <book3.py> <clefs.json> <scales.pdf> <repo root> [slug ...]
  writes <root>/printables/scale-<slug>.html and <root>/printables/pdf/keys/scale-<slug>.pdf
  slugs: c-major d-minor (the samples). Black-key minors (natural, melodic) are not wired yet: book3.py's section 14 data
  (see README-key-pages.md) must be read in first; the script stops rather than guess."""
import ast, json, re, subprocess, sys, os, html

scb, b2, b3, clefs_f, pdf, root = sys.argv[1:7]
slugs = sys.argv[7:] or ['c-major', 'd-minor']

def grab(path, names, ns):
    src = open(path, encoding='utf-8').read(); t = ast.parse(src)
    for n in t.body:
        hit = False
        if isinstance(n, ast.Assign) and any(isinstance(g, ast.Name) and g.id in names for g in n.targets): hit = True
        if isinstance(n, ast.FunctionDef) and n.name in names: hit = True
        if isinstance(n, ast.For) and 'MAJF' in names and 'MAJF' in ast.get_source_segment(src, n): hit = True
        if hit: exec(ast.get_source_segment(src, n), ns)
    return ns

A = grab(scb, {'RH', 'LH', 'RHF', 'LHB', 'BLK'}, {})
B2 = grab(b2, {'MAJF', 'minf', 'BMIN', 'HMIN'}, dict(A))
B3 = grab(b3, {'minf', 'NAT', 'MEL', 'HMIN'}, dict(A))
MAJ = [0, 2, 4, 5, 7, 9, 11, 12]
FORMS = {'natural': B3['NAT'], 'harmonic': B2['HMIN'], 'melodic': B3['MEL']}

LET = 'CDEFGAB'; NAT_PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
ACC = {-2: '𝄫', -1: '♭', 0: '', 1: '♯', 2: '𝄪'}
def pc(name): return (NAT_PC[name[0]] + name[1:].count('♯') - name[1:].count('♭')) % 12
def spell(tonic, steps):
    li, t = LET.index(tonic[0]), pc(tonic); out = []
    for i, st in enumerate(steps):
        L = LET[(li + i) % 7]; d = ((t + st) - NAT_PC[L]) % 12; d = d - 12 if d > 6 else d
        out.append(L + ACC[d])
    return out
SIG = {'C': 0, 'G': 1, 'D': 2, 'A': 3, 'E': 4, 'B': 5, 'F♯': 6, 'C♯': 7, 'F': -1, 'B♭': -2, 'E♭': -3, 'A♭': -4, 'D♭': -5, 'G♭': -6, 'C♭': -7}
def rel_major(tonic): return spell(tonic, [0, 2, 3])[2]          # a minor third up, by letter (D -> F)
def rel_minor(tonic): return spell(tonic, MAJ)[5]             # the 6th note (C -> A)

# ---------------- drawing ----------------
N, C, MUT, LINE = '#26296b', '#e4572e', '#6d6f9c', '#9a9cc0'
def keyboard(tonic, steps, fingers, label):
    """One octave, as the book draws it: the scale's keys marked with the finger numbers, thumbs ringed, letters under."""
    t = pc(tonic); li = LET.index(tonic[0])
    if '♯' in tonic or '♭' in tonic: pass
    start = NAT_PC[tonic[0]] if tonic[1:] != '♯' else NAT_PC[tonic[0]]   # the white key under or at the tonic
    whites = []; L = li; abs_ = NAT_PC[tonic[0]] - (1 if tonic.endswith('♭') and False else 0)
    # white keys from the tonic's letter for 8 letters (one octave), plus one when the top note sits on a black key above
    a = NAT_PC[tonic[0]]
    if tonic.endswith('♭'): a = NAT_PC[tonic[0]] - 0
    for i in range(9):
        Lx = LET[(li + i) % 7]; base = NAT_PC[Lx] + 12 * ((li + i) // 7)
        whites.append((Lx, base))
    top = t + steps[-1] + (12 if t < NAT_PC[tonic[0]] else 0)
    lo = NAT_PC[tonic[0]] if t >= NAT_PC[tonic[0]] - 0 else NAT_PC[tonic[0]]
    absn = [(NAT_PC[tonic[0]] + ((t - NAT_PC[tonic[0]]) % 12 if (t - NAT_PC[tonic[0]]) % 12 < 6 else (t - NAT_PC[tonic[0]]) % 12 - 12)) + s for s in steps]
    nw = 8 if max(absn) <= whites[7][1] else 9
    whites = whites[:nw]
    W, H, BW, BH = 34, 118, 21, 72
    blacks = []
    for i, (Lx, b) in enumerate(whites[:-1]):
        if Lx not in 'EB': blacks.append((i, b + 1))
    if whites[0][0] not in 'CF':   # a black key just left of the first white key (for a scale that starts on it)
        pass
    names = spell(tonic, steps)
    pos = {}
    for (Lx, b), x in zip(whites, range(nw)): pos[b] = ('w', x * W + W / 2)
    for i, b in blacks: pos[b] = ('b', (i + 1) * W)
    svg = [f'<svg class="kb" data-base="{absn[0]}" viewBox="-2 -24 {nw * W + 4} {H + 52}" role="img" aria-label="{html.escape(label)}">']
    for x, (Lx, b) in enumerate(whites): svg.append(f'<rect class="w" data-a="{b}" x="{x * W}" y="0" width="{W}" height="{H}" rx="3" fill="#fff" stroke="{N}" stroke-width="1.3"/>')
    for i, b in blacks: svg.append(f'<rect class="b" data-a="{b}" x="{(i + 1) * W - BW / 2}" y="0" width="{BW}" height="{BH}" rx="2" fill="{N}"/>')
    for k, (a_, f, nm) in enumerate(zip(absn, fingers, names)):
        kind, x = pos[a_]
        y = BH - 15 if kind == 'b' else H - 34
        ring = f == 1
        fill = '#fff' if kind == 'b' else N
        ink = N if kind == 'b' else '#fff'
        svg.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{fill}" style="pointer-events:none"/>')
        if ring: svg.append(f'<circle cx="{x}" cy="{y}" r="14.5" fill="none" stroke="{fill if kind == "b" else N}" stroke-width="1.6"/>')
        svg.append(f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-size="15" font-weight="800" fill="{ink}">{f}</text>')
        svg.append(f'<text x="{x}" y="{-8 if kind == "b" else H + 20}" text-anchor="middle" font-size="13" font-weight="700" fill="{N}">{nm}</text>')
    svg.append('</svg>')
    return ''.join(svg)

CL = json.load(open(clefs_f))
def accidental(kind, x, y, s):
    if kind == '♯':
        return (f'<path d="M{x - .22 * s:.1f} {y - 1.25 * s:.1f}V{y + 1.35 * s:.1f}M{x + .22 * s:.1f} {y - 1.4 * s:.1f}V{y + 1.2 * s:.1f}" stroke="{N}" stroke-width="{.13 * s:.2f}"/>'
                f'<path d="M{x - .55 * s:.1f} {y - .25 * s:.1f}L{x + .55 * s:.1f} {y - .6 * s:.1f}M{x - .55 * s:.1f} {y + .55 * s:.1f}L{x + .55 * s:.1f} {y + .2 * s:.1f}" stroke="{N}" stroke-width="{.32 * s:.2f}"/>')
    return (f'<path d="M{x - .3 * s:.1f} {y - 1.9 * s:.1f}V{y + .5 * s:.1f}" stroke="{N}" stroke-width="{.13 * s:.2f}"/>'
            f'<path d="M{x - .3 * s:.1f} {y + .5 * s:.1f}C{x + .55 * s:.1f} {y + .05 * s:.1f} {x + .6 * s:.1f} {y - .75 * s:.1f} {x - .3 * s:.1f} {y - .2 * s:.1f}" fill="none" stroke="{N}" stroke-width="{.22 * s:.2f}"/>')
# staff steps from the bottom line (0 = bottom line, 1 = first space ...)
TS = {'♯': [8, 5, 9, 6, 3, 7, 4], '♭': [4, 7, 3, 6, 2, 5, 1]}
BS = {'♯': [6, 3, 7, 4, 1, 5, 2], '♭': [2, 5, 1, 4, 0, 3, -1]}
SHARPS, FLATS = 'FCGDAEB', 'BEADGCF'
def keysig(n, label):
    s = 11; x0, wid = 6, 200
    yt, yb = 18, 18 + 4 * s + 4.5 * s     # top line of each staff
    acc = '♯' if n > 0 else '♭'; k = abs(n)
    parts = [f'<svg class="ks" viewBox="0 0 {wid} {yb + 4 * s + 22}" role="img" aria-label="{html.escape(label)}">']
    for y0 in (yt, yb):
        for i in range(5): parts.append(f'<line x1="{x0}" y1="{y0 + i * s}" x2="{wid - 4}" y2="{y0 + i * s}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<line x1="{x0}" y1="{yt}" x2="{x0}" y2="{yb + 4 * s}" stroke="{N}" stroke-width="1.6"/>')
    parts.append(f'<path d="{CL["treble"]}" transform="translate({x0 + 8} {yt + 3 * s}) scale({.004 * s:.4f} -{.004 * s:.4f})" fill="{N}"/>')
    parts.append(f'<path d="{CL["bass"]}" transform="translate({x0 + 8} {yb + s}) scale({.004 * s:.4f} -{.004 * s:.4f})" fill="{N}"/>')
    for i in range(k):
        x = x0 + 52 + i * 1.15 * s
        parts.append(accidental(acc, x, yt + 4 * s - TS[acc][i] * s / 2, s))
        parts.append(accidental(acc, x, yb + 4 * s - BS[acc][i] * s / 2, s))
    parts.append('</svg>')
    return ''.join(parts)

def letters(names, steps):
    """The notes on ONE line (her 13 Dec 22:18): eight equal cells; each T / S mark sits small above the gap after its note."""
    out = []
    for i, nm in enumerate(names):
        mk = ''
        if i < len(names) - 1:
            d = steps[i + 1] - steps[i]
            w = 'S' if d == 1 else 'T' if d == 2 else 'T+S'
            mk = f'<span class="st{" s" if d == 1 else " a" if d == 3 else ""}" title="{ {1: "semitone", 2: "tone", 3: "tone and a semitone"}[d] }">{w}</span>'
        out.append(f'<span class="n">{nm}{mk}</span>')
    return '<div class="row">' + ''.join(out) + '</div>'

# ---------------- the book page ----------------
def book_pages(heading):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    hits = []
    for p in range(1, n + 1):
        t = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-layout', pdf, '-'], capture_output=True, text=True).stdout
        if not re.search(r'\d+ · (SCALES|CONTINUED)', t): continue
        if re.search(r'(?m)^\s*' + re.escape(heading) + r'\s*$', t):
            fol = re.findall(r'(?m)^\s*(\d+)\s*$', t)          # the page number printed at the foot of that page
            if not fol: sys.exit(f'no printed page number on PDF page {p}')
            hits.append((p, int(fol[-1])))
    return hits

# ---------------- the page ----------------
def slug_of(tonic, mode): return (tonic.replace('♯', '-sharp').replace('♭', '-flat') + '-' + mode).lower()
SAMPLES = {'c-major', 'd-minor'}
def link_or_text(name, mode):
    sl = slug_of(name, mode)
    return f'<a href="scale-{sl}.html">{name} {mode}</a>' if sl in SAMPLES else f'{name} {mode}'

def page(tonic, mode):
    sl = slug_of(tonic, mode); title_key = f'{tonic} {"Major" if mode == "major" else "Minor"} Scale'
    if mode == 'major':
        rh, lh = B2['MAJF'][tonic]
        forms = [('major', MAJ, rh, lh, None)]
        sig = SIG[tonic]; rel = rel_minor(tonic); rel_html = link_or_text(rel, 'minor'); rel_word = 'Relative minor'
        headings = [f'{tonic} major']
    else:
        if len(tonic) > 1:
            sys.exit('black-key minors: read book3.py section 14 first (see README-key-pages.md)')
        rN, lN = B3['minf'](tonic); rH, lH = B2['minf'](tonic)
        forms = [('natural', FORMS['natural'], rN, lN, None), ('harmonic', FORMS['harmonic'], rH, lH, None),
                 ('melodic', FORMS['melodic'], rN, lN, 'Going up as drawn; coming down, play the natural minor.')]
        rel = rel_major(tonic); sig = SIG[rel]; rel_html = link_or_text(rel, 'major'); rel_word = 'Relative major'
        headings = [f'{tonic} minor natural', f'{tonic} minor harmonic', f'{tonic} minor up as drawn · on the way down, 7 and 6 move to the dashed rings']
    pages = []; folios = []
    for h_ in headings:
        hp = book_pages(h_)
        if not hp: sys.exit('book page not found for ' + h_)
        pages.append(hp[0][0]); folios.append(hp[0][1])
    os.makedirs(os.path.join(root, 'printables/pdf/keys'), exist_ok=True)
    kpdf = f'printables/pdf/keys/scale-{sl}.pdf'
    subprocess.run(['qpdf', pdf, '--pages', pdf, ','.join(map(str, pages)), '--', os.path.join(root, kpdf)], check=True)
    sigtxt = 'no sharps or flats' if sig == 0 else f'{abs(sig)} {"sharp" if sig > 0 else "flat"}{"s" if abs(sig) > 1 else ""}: ' + ' '.join((SHARPS if sig > 0 else FLATS)[i] + ('♯' if sig > 0 else '♭') for i in range(abs(sig)))
    mword = 'major' if mode == 'major' else 'minor'
    desc = (f'The {tonic} {mword} scale on the piano: its notes, key signature and fingering for the right hand and the left hand, '
            f'on a keyboard picture{"" if mode == "major" else ", in the natural, harmonic and melodic forms"}. Hear it, play along and print it.')
    lead = (f'The notes, key signature and fingering of {tonic} major.' if mode == 'major'
            else f'{tonic} minor in its three forms, natural, harmonic and melodic: the notes, key signature and fingering.')
    # notes: one line each (her 22:18)
    notes_html = ''
    for name, steps, rh, lh, note in forms:
        names = spell(tonic, steps)
        lab = '' if mode == 'major' else f'<h3>{name.capitalize()} minor{" (going up)" if name == "melodic" else ""}</h3>'
        notes_html += f'<div class="form">{lab}{letters(names, steps)}'
        if name == 'melodic':
            notes_html += '<p class="down">Coming down: ' + ' '.join(spell(tonic, FORMS['natural'])[::-1]) + '</p>'
        elif mode == 'major':
            notes_html += '<p class="down">Coming down: ' + ' '.join(names[::-1]) + '</p>'
        notes_html += '</div>'
    # fingering, right hand first (as the book and the fingering chart), with the buttons that play it on the page
    t_rh = 60 + pc(tonic)                     # the right hand from the tonic above middle C; the left hand an octave lower
    fing = ''
    for name, steps, rh, lh, note in forms:
        names = spell(tonic, steps)
        cap = f'{tonic} {mword}' + ('' if mode == 'major' else f', {name}')
        down = (FORMS['natural'] if name == 'melodic' else steps)[::-1]
        fing += (f'<div class="form" data-key="{sl}" data-form="{name}" data-t="{t_rh}" data-up="{",".join(map(str, steps))}" data-down="{",".join(map(str, down))}">'
                 + ('' if mode == 'major' else f'<h3>{name.capitalize()} minor</h3>')
                 + '<div class="hear"><button type="button" class="play" data-what="up">▶ Up and down</button>'
                   '<button type="button" class="play" data-what="both">▶ Hands together</button></div>')
        fing += ('<div class="hands"><figure class="rh"><figcaption>Right hand</figcaption>' + keyboard(tonic, steps, rh, cap + ', right hand fingering')
                 + '</figure><figure class="lh"><figcaption>Left hand</figcaption>' + keyboard(tonic, steps, lh, cap + ', left hand fingering') + '</figure></div>')
        both = '<table class="both"><tr><th scope="row">Note</th>' + ''.join(f'<td>{n}</td>' for n in names) + '</tr>'
        both += '<tr><th scope="row">Right hand</th>' + ''.join(f'<td>{f}</td>' for f in rh) + '</tr>'
        both += '<tr><th scope="row">Left hand</th>' + ''.join(f'<td>{f}</td>' for f in lh) + '</tr></table>'
        fing += f'<div class="bothwrap"><p class="bl">Both hands together</p>{both}</div>'
        if note: fing += f'<p class="small">{note}</p>'
        fing += '</div>'
    same = '<p class="small">The fingers are the same in all three forms.</p>' if mode == 'minor' and len({(tuple(f[2]), tuple(f[3])) for f in forms}) == 1 else ''
    key_q = tonic.replace('♯', '%23').replace('♭', 'b')
    sf = f'../drills.html?tool=scale-finder&amp;site=1&amp;key={key_q}' + ('&amp;mode=minor' if mode == 'minor' else '') + f'&amp;from=key-{sl}'
    n_pp = len(pages)
    # ONE page number: the number printed on the book's page (read from the PDF page that carries the key's heading)
    if n_pp == 1: pp_txt = f'Page {folios[0]} of the Scales book.'
    else: pp_txt = 'Pages ' + ', '.join(map(str, folios[:-1])) + f' and {folios[-1]} of the Scales book, one for each form.'
    book_n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    canon = f'https://thepianobutler.com/printables/scale-{sl}.html'
    tt = f'{title_key}: Piano Notes and Fingering | Piano Butler'
    ld = json.dumps({"@context": "https://schema.org", "@type": "LearningResource", "name": title_key, "description": desc,
                     "learningResourceType": "Reference", "isAccessibleForFree": True, "inLanguage": "en", "url": canon,
                     "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com"}}, ensure_ascii=False)
    return sl, kpdf, pages, folios, f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="color-scheme" content="light only">
<meta name="robots" content="noindex, nofollow">
<title>{html.escape(tt)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="article"><meta property="og:url" content="{canon}"><meta property="og:title" content="{html.escape(title_key)}: notes and fingering"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:site_name" content="Piano Butler">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:wght@700;800;900&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head>
<body><div class="wrap">
<div class="crumb"><a href="../index.html">Piano Butler</a> › <a href="../printables.html">Books &amp; Sheets</a> › <a href="scales.html">Scales</a> › {tonic} {mword}</div>
<h1>{title_key}</h1>
<p class="lead">{lead}</p>
<section aria-labelledby="h-notes"><div class="facts"><div>
<h2 id="h-notes">The notes</h2>
{notes_html}
<p class="small"><b style="color:var(--coral)">S</b> semitone · T tone{"" if mode == "major" else " · T+S tone and a semitone"}</p>
</div><div>
<div class="ksbox">{keysig(sig, f"Key signature of {tonic} {mword}: {sigtxt}")}<p>Key signature: {sigtxt}</p></div>
<dl class="dl" style="margin-top:14px"><dt>Tonic</dt><dd>{tonic}</dd><dt>{rel_word}</dt><dd>{rel_html}</dd></dl>
</div></div></section>
<section aria-labelledby="h-fing"><h2 id="h-fing">Fingering</h2>
<p class="small" style="margin:0 0 12px">1 = thumb. Press ▶ to hear it; the keys light as they play.</p>
{fing}{same}
<p class="sf"><a href="{sf}" data-ev="scale_finder_open">Open the Scale finder on {tonic} {mword} →</a></p>
</section>
<section aria-labelledby="h-print"><h2 id="h-print">Print it</h2>
<div class="btns"><a class="btn2" href="pdf/keys/scale-{sl}.pdf" data-pb-item="scale-{sl}" data-ev="scale_print" target="_blank" rel="noopener">Print this key ↓ <small>{n_pp} A4 page{"s" if n_pp > 1 else ""}</small></a>
<a class="btn2" href="pdf/scales.pdf" data-pb-item="scales" data-ev="scale_pdf" target="_blank" rel="noopener">The whole Scales book ↓ <small>{book_n} pages</small></a></div>
<p class="small">{pp_txt}</p>
</section>
<div class="note">© 2026 Piano Butler. Made for everyone learning the piano, by a practising piano teacher. Free for personal practice and teaching; please share a link to the page rather than the files. Piano Butler is independent and is not affiliated with AMEB, ABRSM or Trinity College London.</div>
</div>
<script>{PLAY_JS}</script>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
'''

CSS = """
:root{--paper:#fffefa;--navy:#26296b;--navy-soft:#4a4d86;--muted:#6d6f9c;--line:#cfcfe2;--coral:#e4572e}
*{box-sizing:border-box} body{margin:0;background:#fff;color:var(--navy);font-family:Inter,-apple-system,'Segoe UI',sans-serif;line-height:1.55}
a{color:inherit} a:focus-visible,button:focus-visible{outline:2px solid var(--coral);outline-offset:3px;border-radius:6px}
.wrap{max-width:980px;margin:0 auto;padding:24px 20px 64px}
.crumb{font-size:13px;color:var(--muted)} .crumb a{text-decoration:none} .crumb a:hover{color:var(--navy)}
h1,h2{font-family:'Playfair Display',Georgia,serif;margin:0} h1{font-size:clamp(34px,6vw,52px);font-weight:900;line-height:1.05;margin:14px 0 10px}
h2{font-size:26px;font-weight:900;margin:0 0 12px} h3{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:0 0 6px}
.lead{font-size:18px;color:var(--navy-soft);margin:0 0 20px}
section{margin-top:34px;border-top:1.5px solid var(--navy);padding-top:16px}
.facts{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:24px;align-items:start}
.dl{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:0} .dl dt{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);padding-top:4px} .dl dd{margin:0;font-weight:700}
.form{margin:0 0 22px}
.row{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));max-width:440px;padding-top:21px}
.row .n{position:relative;text-align:center;font-family:'Playfair Display',Georgia,serif;font-weight:800;font-size:24px;line-height:1.15;white-space:nowrap}
.row .st{position:absolute;top:-20px;right:0;transform:translateX(50%);font-family:Inter,sans-serif;font-size:10.5px;font-weight:800;color:var(--muted);border:1.2px solid var(--line);border-radius:99px;padding:0 5px;line-height:15px;background:#fff;z-index:1}
.row .st.s{color:var(--coral);border-color:var(--coral)} .row .st.a{color:var(--navy);padding:0 3px}
.down{margin:6px 0 0;color:var(--navy-soft);font-size:15px;white-space:nowrap}
.ksbox{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:10px 12px} .ks{display:block;width:100%;max-width:240px;height:auto} .ksbox p{margin:4px 0 0;font-size:14px;font-weight:700}
.hear{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}
.play{font:inherit;font-weight:800;font-size:14px;color:var(--navy);background:#fff;border:1.6px solid var(--navy);border-radius:999px;padding:8px 15px;cursor:pointer;min-height:40px}
.play:hover{background:#f1f0f7} .play.on{background:var(--navy);color:#fff}
.hands{display:grid;grid-template-columns:1fr 1fr;gap:18px} figure{margin:0;background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:10px 10px 6px} figcaption{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:700;margin-bottom:6px}
.kb{display:block;width:100%;height:auto;font-family:Inter,sans-serif} .kb rect.w.lit{fill:#f8c7b6} .kb rect.b.lit{fill:var(--coral)}
.bothwrap{margin-top:10px;overflow-x:auto} .bl{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:700;margin:0 0 4px}
.both{border-collapse:collapse;font-size:15px} .both th{text-align:left;font-weight:600;color:var(--muted);font-size:12px;padding:3px 10px 3px 0;white-space:nowrap} .both td{text-align:center;min-width:30px;padding:3px 2px;font-weight:800;border-bottom:1px solid #eeedf5} .both tr:first-child td{font-family:'Playfair Display',Georgia,serif}
.small{font-size:13px;color:var(--muted);margin:8px 0 0}
.sf{margin:4px 0 0;font-size:14px} .sf a{color:var(--navy-soft);text-decoration:underline;text-underline-offset:3px}
.btn2{display:inline-flex;align-items:center;gap:6px;text-decoration:none;font-weight:800;font-size:15px;border-radius:999px;padding:11px 18px;border:1.6px solid var(--navy)} .btn2:hover{background:#f1f0f7} .btn2 small{font-weight:600;color:var(--muted);font-size:13px}
.btns{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.note{margin-top:44px;padding-top:16px;border-top:1px solid var(--line);font-size:13px;color:var(--muted)}
@media(max-width:760px){.facts,.hands{grid-template-columns:1fr}}
@media(max-width:420px){.wrap{padding-left:16px;padding-right:16px} .row .n{font-size:20px} .row .st{font-size:9.5px;padding:0 4px;line-height:14px;top:-19px} .row .st.a{padding:0 2px}}
"""

# The page's own player (no drills change): the site's piano samples (audio/piano, the same files the Scale finder uses),
# fetched only when a button is first pressed; one note every 0.5 s; the key being played lit on the page's keyboards.
PLAY_JS = r"""(function(){
var FILES=[];[2,3,4,5,6].forEach(function(o){[['C',0],['Ds',3],['Fs',6],['A',9]].forEach(function(x){FILES.push({n:x[0]+o,m:(o+1)*12+x[1]});});});
var STEP=0.5,LEN=0.46,ctx=null,out=null,bufs={},nodes=[],run=null;
function near(m){var b=FILES[0];FILES.forEach(function(f){if(Math.abs(f.m-m)<Math.abs(b.m-m))b=f;});return b;}
function onset(b){var d=b.getChannelData(0),sr=b.sampleRate,w=Math.round(sr*.02),h=Math.round(sr*.002),lim=Math.min(d.length,Math.round(sr*1.2)),env=[],i,j,e,mx=0;
for(i=0;i+w<=lim;i+=h){e=0;for(j=i;j<i+w;j+=2)e+=d[j]*d[j];e=Math.sqrt(e/(w/2));env.push(e);if(e>mx)mx=e;}
if(!mx)return 0;for(i=0;i<env.length;i++)if(env[i]>=mx*.05)break;return i<=0?0:(i*h+w/2)/sr;}
function load(ms){var need={};ms.forEach(function(m){var f=near(m);need[f.n]=f;});
return Promise.all(Object.keys(need).map(function(n){if(bufs[n])return bufs[n];
return bufs[n]=fetch('../audio/piano/'+n+'.mp3').then(function(r){return r.ok?r.arrayBuffer():Promise.reject();})
.then(function(ab){return new Promise(function(res,rej){ctx.decodeAudioData(ab,res,rej);});})
.then(function(b){return {b:b,on:onset(b),m:need[n].m};}).catch(function(){return null;});}));}
function note(m,t){var g=ctx.createGain();g.connect(out);g.gain.setValueAtTime(.55,t);g.gain.setValueAtTime(.55,t+LEN);g.gain.exponentialRampToValueAtTime(.0008,t+LEN+.25);
var f=near(m),p=bufs[f.n],s=null;
return Promise.resolve(p).then(function(x){if(!run)return;if(x){s=ctx.createBufferSource();s.buffer=x.b;s.playbackRate.value=Math.pow(2,(m-x.m)/12);s.connect(g);s.start(t,x.on);s.stop(t+LEN+.3);nodes.push(s);}
else{s=ctx.createOscillator();s.type='triangle';s.frequency.value=440*Math.pow(2,(m-69)/12);s.connect(g);s.start(t);s.stop(t+LEN+.3);nodes.push(s);}});}
function unlight(){Array.prototype.forEach.call(document.querySelectorAll('.kb rect.lit'),function(r){r.classList.remove('lit');});}
function stop(){if(!run)return;var b=run.btn;nodes.forEach(function(n){try{n.stop();}catch(e){}});nodes=[];cancelAnimationFrame(run.raf);run=null;unlight();
b.classList.remove('on');b.textContent=b.getAttribute('data-label');}
function play(btn){var form=btn.closest('.form'),both=btn.getAttribute('data-what')==='both',t0=+form.getAttribute('data-t');
var up=form.getAttribute('data-up').split(',').map(Number),down=form.getAttribute('data-down').split(',').map(Number),seq=up.concat(down.slice(1));
var kbs=[[form.querySelector('.rh .kb'),0]];if(both)kbs.push([form.querySelector('.lh .kb'),-12]);
var ms=[];seq.forEach(function(o){kbs.forEach(function(k){ms.push(t0+k[1]+o);});});
if(!ctx){var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;ctx=new AC();
try{out=ctx.createDynamicsCompressor();out.threshold.value=-9;out.knee.value=6;out.ratio.value=20;out.attack.value=.002;out.release.value=.2;var g=ctx.createGain();g.gain.value=.86;out.connect(g);g.connect(ctx.destination);}catch(e){out=ctx.destination;}}
if(ctx.state==='suspended')ctx.resume();
run={btn:btn,raf:0};var me=run;btn.classList.add('on');btn.textContent='■ Stop';
load(ms).then(function(){if(run!==me)return;var start=ctx.currentTime+.12;
seq.forEach(function(o,i){kbs.forEach(function(k){note(t0+k[1]+o,start+i*STEP);});});
var last=-1;(function tick(){if(run!==me)return;var i=Math.floor((ctx.currentTime-start)/STEP);
if(i!==last){unlight();last=i;if(i>=seq.length){stop();return;}
if(i>=0)kbs.forEach(function(k){var base=+k[0].getAttribute('data-base'),r=k[0].querySelector('rect[data-a="'+(base+seq[i])+'"]');if(r)r.classList.add('lit');});}
me.raf=requestAnimationFrame(tick);})();});}
Array.prototype.forEach.call(document.querySelectorAll('.play'),function(b){b.setAttribute('data-label',b.textContent);
b.addEventListener('click',function(){var same=run&&run.btn===b;stop();if(!same){play(b);ev('scale_play',{form:b.closest('.form').getAttribute('data-form'),hands:b.getAttribute('data-what')==='both'?'together':'right'});}});});
var KEY=(document.querySelector('.form[data-key]')||{getAttribute:function(){return '';}}).getAttribute('data-key'),HELD=/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||'');
function ev(n,p){p=p||{};p.key=KEY;if(HELD)p.held=true;try{if(typeof window.gtag==='function')window.gtag('event',n,p);}catch(e){}}
Array.prototype.forEach.call(document.querySelectorAll('a[data-ev]'),function(a){a.addEventListener('click',function(){ev(a.getAttribute('data-ev'));});});
})();"""

for s in slugs:
    tonic, mode = s.split('-')[0].upper(), s.split('-')[-1]
    sl, kpdf, pages, folios, h = page(tonic, mode)
    out = os.path.join(root, f'printables/scale-{sl}.html')
    open(out, 'w', encoding='utf-8').write(h)
    print(out, 'PDF pages', pages, 'printed page numbers', folios, kpdf)
