#!/usr/bin/env python3
"""Read & listen QA check (nightly run, 3 Dec 2026). Read-only: changes nothing.

Run from the repo root:  python3 _workspace/book-v3/check_read.py [--orphans]
Checks books/read/index.html against the files beside it:
  - every page image, pop-up and recording it names exists
  - every clip's captions fit inside its recording (none past the end; no long silent tail)
  - lines in time order; no empty lines; highlight marks inside their line; word spans cover the text end to end
  - every cue page belongs to the chapter; the clip opens on its first cue's page (no flick, see e9cd557)
  - index-preview.html (the Learn preview's copy) carries the same chapter and clip data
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
