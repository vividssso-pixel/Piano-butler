#!/usr/bin/env python3
"""Engrave a Clair de lune .ly (ours) one system per page and log, from LilyPond itself, the x of every bar line and
every note column (tools/logx.ly: after-line-breaking callbacks, system-relative staff spaces), then turn them into
pixels on the PNGs.  Usage: engrave.py <in.ly> <outdir>
Writes <outdir>/sys-N.png (one system each, cropped to its ink), <outdir>/systems.json:
 [{png, w, h, bars:[bar numbers], bx:[x of each bar's left line ... and the last right line], cols:[[beat, xl, xr], ...],
   x0: x where the system's first bar's notes may begin (after clef/key/time)}]
Beats are dotted crotchets (3 per 9/8 bar, bar 1 = beat 0)."""
import sys, os, re, json, subprocess, shutil
try:
    import lilypond; LP = lilypond.executable()
except ImportError:
    LP = shutil.which('lilypond')          # a Mac with LilyPond installed
from PIL import Image
src, out = sys.argv[1:3]
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(out, exist_ok=True)
DPI = 406; STAFF = 20; LM = 20; LW = 150           # 2x of 203 dpi; staff size 20 pt; margins in mm
t = open(src).read()
_m = re.search(r'set-global-staff-size\s+([0-9.]+)', t)
if _m: STAFF = float(_m.group(1))   # the file's own staff size (part A's Fromont-breaks file uses 18)
MM = DPI / 25.4; SS = STAFF / 4 * 25.4 / 72.27        # px per mm; mm per staff space
lines = t.split('\n'); k = max(i for i, l in enumerate(lines[:12]) if l.startswith(('\\version', '\\include')))
lines.insert(k + 1, f'\\include "{HERE}/logx.ly"\n\\layout {{ \\context {{ \\Score barNumberVisibility = #all-bar-numbers-visible \\override BarNumber.break-visibility = ##(#f #t #t) \\override BarNumber.self-alignment-X = #LEFT \\override BarNumber.font-size = #-1 }} }}')
t = '\n'.join(lines)
t = re.sub(r'\\midi\s*\{', r'\\midi { ', t)
t += (f'\n\\paper {{ #(set-paper-size "a4") line-width = {LW}\\mm left-margin = {LM}\\mm indent = 0\\mm systems-per-page = 1 '
      'ragged-bottom = ##t ragged-last = ##f ragged-last-bottom = ##t print-page-number = ##f tagline = ##f '
      'oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f bookTitleMarkup = ##f scoreTitleMarkup = ##f '
      'top-margin = 8\\mm }\n'
      )
w = os.path.join(out, '_ly'); shutil.rmtree(w, ignore_errors=True); os.makedirs(w)
open(f'{w}/e.ly', 'w').write(t)
r = subprocess.run([LP, '-dno-point-and-click', f'-dresolution={DPI}', '--png', '-o', 'e', 'e.ly'], cwd=w, capture_output=True, text=True)
if r.returncode: print(r.stderr[-3000:]); sys.exit(1)
warn = [l for l in r.stderr.split('\n') if 'warning' in l]
print('lilypond warnings:', len(warn)); [print(' ', x) for x in warn[:10]]
rows = [l.split() for l in open(f'{w}/POS.txt')]
sids = sorted({float(x[1]) for x in rows})
pages = sorted([f for f in os.listdir(w) if f.endswith('.png')], key=lambda f: int(re.search(r'(\d+)\.png$', f).group(1)) if re.search(r'page(\d+)', f) else 0)
assert len(pages) == len(sids), (len(pages), len(sids))
BAR = 9 / 8; BEAT = 3 / 8
systems = []; SPELL = set()
for n, sid in enumerate(sids):
    R = [x for x in rows if float(x[1]) == sid]
    bars = sorted({(float(x[2]), float(x[4]), float(x[5])) for x in R if x[0] == 'BAR'})
    notes = [(float(x[2]), float(x[3]), float(x[4]), float(x[5])) for x in R if x[0] == 'NOTE']
    for x in R:
        if x[0] == 'NOTE' and len(x) >= 9 and float(x[3]) == 0: SPELL.add((round(float(x[2]) / BEAT, 4), int(x[6]), int(x[7]), float(x[8])))
    pre = [float(x[5]) for x in R if x[0] in ('CLEF', 'KEY', 'TIME') and float(x[2]) == sid]
    im = Image.open(f'{w}/{pages[n]}').convert('L')
    # where the system's x = 0 is on the page: the left end of its staff lines (the file's own margins may differ from
    # ours), found on the darkest row (a staff line): the first column of its longest dark run
    pxl = im.load(); Wd = im.width
    rowsum = [(sum(1 for x in range(0, Wd, 3) if pxl[x, y] < 128), y) for y in range(im.height)]
    yl = max(rowsum)[1]; run = best = None; x = 0
    while x < Wd:
        if pxl[x, yl] < 128:
            x0 = x
            while x < Wd and pxl[x, yl] < 128: x += 1
            if best is None or x - x0 > best[1] - best[0]: best = (x0, x)
        x += 1
    OFF = best[0]
    def px(ss, OFF=OFF): return OFF + ss * SS * MM
    ink = im.point(lambda v: 255 if v < 160 else 0).getbbox()
    y0, y1 = max(0, ink[1] - 24), min(im.height, ink[3] + 24)
    # the bar lines: the system's first bar starts at the left edge of the staff (x of left margin)
    bx = [px(0)] + [px(a) for m, a, b in bars]
    bnum = [int(round(sid / BAR)) + 1 + i for i in range(len(bx) - 1)]
    cols = {}
    for m, g, a, b in notes:
        k = round(m / BEAT + (g / BEAT if g else 0), 4)
        c = cols.setdefault(round(m / BEAT, 4), [m / BEAT, 1e9, -1e9, False])
        c[1] = min(c[1], px(a)); c[2] = max(c[2], px(b)); c[3] = c[3] or g < 0
    crop = im.crop((0, y0, im.width, y1))
    fn = f'sys-{n + 1}.png'; crop.save(os.path.join(out, fn))
    systems.append({'png': fn, 'w': crop.width, 'h': crop.height, 'bars': bnum, 'bx': [round(x, 1) for x in bx],
                    'x0': round(px(max(pre)) + 6, 1) if pre else round(px(0), 1),
                    'cols': sorted([[round(c[0], 4), round(c[1], 1), round(c[2], 1)] for c in cols.values()])})
json.dump(systems, open(os.path.join(out, 'systems.json'), 'w'), indent=0)
json.dump(sorted(SPELL), open(os.path.join(out, 'spell.json'), 'w'))
print(len(systems), 'systems;', 'bars per system:', [len(s['bars']) for s in systems])
