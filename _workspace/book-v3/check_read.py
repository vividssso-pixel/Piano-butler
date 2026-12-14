#!/usr/bin/env python3
"""Read & listen QA check (nightly run, 3 Dec 2026). Read-only: changes nothing.

Run from the repo root:  python3 _workspace/book-v3/check_read.py [--orphans]
Checks books/read/index.html against the files beside it:
  - every page image, pop-up and recording it names exists
  - every clip's captions fit inside its recording (none past the end; no long silent tail)
  - lines in time order; no empty lines; highlight marks inside their line; word spans cover the text end to end
  - every cue page belongs to the chapter; the clip opens on its first cue's page (no flick, see e9cd557)
  - index-preview.html (the Learn preview's copy) carries the same chapter and clip data
  - every page or pop-up mark sits on something on the picture it is drawn on, inside that picture (needs PIL)
  - within one mark no two rectangles overlap (a box painted twice)
  - caption text: straight apostrophes or quotes, double spaces, missing end stops, 'bench' (the books say 'stool')
--orphans also lists recordings in books/read/audio that no page uses (report only; deleting is Sohyun's call).
Exit code 1 if any problem is found. Needs ffprobe.
"""
import json, os, re, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'books', 'read')
os.chdir(ROOT)
src = open('index.html', encoding='utf-8').read()
i = src.index('const CH = ') + len('const CH = ')
CH, _ = json.JSONDecoder().raw_decode(src[i:])
probs = []
def bad(msg): probs.append(msg)

# 1. every asset named in the page exists
refs = sorted(set(m.split('?')[0] for m in re.findall(r'(?:pops|pages|stories|audio)/[A-Za-z0-9_./-]+\.(?:webp|mp4|mp3|png|jpg)', src)))
for r in refs:
    if not os.path.exists(r): bad(f'missing file: {r}')
for c in CH:
    for p in c.get('pages', []):
        if not os.path.exists(f'pages/p{p:03d}.webp'): bad(f'{c["k"]}: missing page image p{p:03d}.webp')

# 2. clips against their recordings
_d = {}
def dur(f):
    if f not in _d:
        out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
        _d[f] = float(out) if out else float('nan')
    return _d[f]
nclips = 0
for c in CH:
    pages = c.get('pages', [])
    for k in c.get('clips', []):
        nclips += 1
        tag = f'{c["k"]} "{k["t"]}"'
        f = k['f'].split('?')[0]
        L = k.get('l', [])
        if not os.path.exists(f) or not L: continue
        D = dur(f)
        if L[-1]['t1'] > D + 0.3: bad(f'{tag}: last caption ends at {L[-1]["t1"]:.2f}s but the recording is {D:.2f}s')
        if D - L[-1]['t1'] > 4: bad(f'{tag}: {D - L[-1]["t1"]:.1f}s of recording after the last caption')
        for a, b in zip(L, L[1:]):
            if b['t0'] < a['t0'] - 0.01: bad(f'{tag}: line at {b["t0"]}s comes before the one at {a["t0"]}s')
        cps = []
        for l in L:
            t = l.get('text', '')
            lt = f'{tag} at {l["t0"]}s'
            if l['t1'] <= l['t0']: bad(f'{lt}: line has no length')
            for m in l.get('mk', []):
                if m['t'] < l['t0'] - 0.5 or m['t'] > l['t1'] + 0.5: bad(f'{lt}: highlight at {m["t"]}s is outside its line')
            sps = l.get('sp') or []
            for sp in sps:
                if len(sp) >= 3 and (sp[2] > len(t) or sp[1] > sp[2]): bad(f'{lt}: word span {sp} outside the text')
            if sps and (sps[0][1] != 0 or any(b[1] != a[2] for a, b in zip(sps, sps[1:])) or sps[-1][2] != len(t)):
                bad(f'{lt}: word spans leave a gap (the highlight starts late or stops short)')
            for m in l.get('mk', []):   # a mark with no rectangle stops the player's follow code (E7 'Many more', found 4 Dec)
                if not m.get('r') or any(not (isinstance(q, list) and len(q) == 4) for q in m['r']): bad(f'{lt}: a mark has no rectangle')
            cue = l.get('cue')
            if isinstance(cue, dict) and cue.get('p') is not None:
                if cue['p'] not in pages: bad(f'{lt}: cue page {cue["p"]} is not in the chapter ({pages})')
                cps.append(cue['p'])
            if "'" in t or '"' in t: bad(f'{lt}: straight apostrophe or quote: {t[:70]}')
            if '  ' in t: bad(f'{lt}: double space')
            if t and t[-1] not in '.!?…:”’)': bad(f'{lt}: no end stop: …{t[-40:]}')
            if re.search(r'\bbench\b', t, re.I): bad(f'{lt}: says "bench" (the books say "stool")')
        if cps and k.get('p') is not None and k['p'] != cps[0]:
            bad(f'{tag}: opens on p. {k["p"]} but its first line shows p. {cps[0]} (the page flicks)')

# 2b. the Learn preview's copy (index-preview.html) must carry the same chapters and clips (added 4 Dec)
if os.path.exists('index-preview.html'):
    ps = open('index-preview.html', encoding='utf-8').read(); pi = ps.index('const CH = ') + len('const CH = ')
    PCH, _ = json.JSONDecoder().raw_decode(ps[pi:]); pd = {c['k']: c for c in PCH}
    for c in CH:
        if pd.get(c['k']) != c: bad(f'{c["k"]}: index-preview.html differs from index.html (copy the chapter data across)')
    for k in pd:
        if k not in {c['k'] for c in CH}: bad(f'{k}: only in index-preview.html')

# 2c. page regions: each must be {"b": [x, y, w, h], ...}; a bare list breaks the player's follow code (T9, p. 54, found 4 Dec)
ri = src.index('const REG = ') + len('const REG = '); REG, _ = json.JSONDecoder().raw_decode(src[ri:])
for pg, d in REG.items():
    for r, v in d.items():
        if not (isinstance(v, dict) and isinstance(v.get('b'), list) and len(v['b']) == 4): bad(f'p. {pg} region "{r}": not in the {{"b": [x, y, w, h]}} shape')

# 3. orphans (report only)
orph = []
# 8. every page or pop-up mark sits on something (her 12 Dec 20:44-20:50: "하이라이트가 빈곳에 켜지는 듯")
# A mark is drawn on its pop-up picture when it names one (m.pop), otherwise on its book page (drawMarks in index.html).
# A word highlight ('hi') needs ink under it (at least 2% of its area darker than 160); a key, note or glow mark needs
# anything that is not plain paper (at least 2% darker than 235: pale keys and shaded bars count). Rectangles must also stay
# inside their picture. Needs PIL; skipped with a note if PIL is missing.
try:
    from PIL import Image
except ImportError:
    Image = None
    print('note: PIL not installed, mark placement not checked')
if Image:
    _im = {}
    def _pic(f):
        if f not in _im: _im[f] = Image.open(f).convert('L') if os.path.exists(f) else None
        return _im[f]
    def _share(im, r, thr):
        W, H = im.size; x, y, w, h = r
        box = (max(0, int(x * W)), max(0, int(y * H)), min(W, int((x + w) * W + .999)), min(H, int((y + h) * H + .999)))
        if box[2] <= box[0] or box[3] <= box[1]: return 0.0
        hist = im.crop(box).histogram(); return sum(hist[:thr]) / max(1, sum(hist))
    nmk = 0
    for c in CH:
        for ci, k in enumerate(c.get('clips') or []):
            for li, l in enumerate(k.get('l') or []):
                for mi, m in enumerate(l.get('mk') or []):
                    f = f'pops/{m["pop"]}.webp' if m.get('pop') else f'pages/p{m["p"]:03d}.webp' if m.get('p') else None
                    im = _pic(f) if f else None
                    if im is None: bad(f'{c["k"]} clip {ci + 1} line {li + 1} mark {mi + 1}: no picture to draw on ({f})'); continue
                    for ri, r in enumerate(m['r']):
                        nmk += 1; x, y, w, h = r
                        if m['k'] == 'nt': x, y, w, h = x - w * .55, y - h * .55, w * 2.1, h * 2.1
                        where = f'{c["k"]} clip {ci + 1} line {li + 1} mark {mi + 1} ({m["k"]}) rect {ri + 1} {[round(v, 4) for v in r]} on {f}'
                        if x < -0.01 or y < -0.01 or x + w > 1.01 or y + h > 1.01: bad(f'{where}: outside its picture')
                        elif _share(im, (x, y, w, h), 160 if m['k'] == 'hi' else 235) < 0.02: bad(f'{where}: on empty paper')

# 9. within one mark no two rectangles overlap (Director's note 15 Dec 01:01, her 01:00 "이렇게 하이라이트 겹치는건 뭐지": F8 marks held a
# whole-block rectangle AND the line rectangles inside it, so the block was painted twice). Touching edges are fine; an
# overlap is an intersection wider and taller than 0.002 of the picture.
def _ov(a, b):
    w = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]); h = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    return w > 0.002 and h > 0.002
for c in CH:
    for ci, k in enumerate(c.get('clips') or []):
        for li, l in enumerate(k.get('l') or []):
            for mi, m in enumerate(l.get('mk') or []):
                rs = m.get('r') or []
                for a in range(len(rs)):
                    for b in range(a + 1, len(rs)):
                        if _ov(rs[a], rs[b]): bad(f'{c["k"]} clip {ci + 1} line {li + 1} mark {mi + 1} ({m.get("k")}) page {m.get("p") or m.get("pop")}: rects {a + 1} and {b + 1} overlap {[round(v, 4) for v in rs[a]]} {[round(v, 4) for v in rs[b]]}')

if '--orphans' in sys.argv:
    used = set(refs)
    for name in ('index-preview.html', 'lesson.html', 'rhythm-lesson.html', 'demo-pictures.html'):
        if os.path.exists(name):
            used |= set(m.split('?')[0] for m in re.findall(r'audio/[A-Za-z0-9_./-]+\.mp3', open(name, encoding='utf-8').read()))
    for dp, _, fs in os.walk('audio'):
        for fn in fs:
            p = os.path.join(dp, fn)
            if fn.endswith('.mp3') and p not in used: orph.append(p)

print(f'{len(CH)} chapters, {nclips} clips, {len(_d)} recordings timed, {len(refs)} files named')
print('\n'.join(probs) if probs else 'No problems found.')
if orph:
    print(f'\n{len(orph)} recordings not used by index.html, lesson.html, rhythm-lesson.html or demo-pictures.html (not deleted):')
    print('\n'.join(sorted(orph)))
sys.exit(1 if probs else 0)
