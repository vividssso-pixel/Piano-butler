#!/usr/bin/env python3
"""Moving pictures inventory and plan (14 Dec 2026, Director's note 15:13).
Reads, from the repo: learn/*.html (the picture at each chapter page's top), books/read/index.html (Read & listen: the
pop-ups timed to its lines), books/read/lesson.html (the picture lesson: a stage picture on every line), books/pictures
and books/read/pops (frame counts: a moving picture has more than one frame).
Writes inventory.json, inventory.md and plan.md next to this script. Nothing else is changed.
Usage: python3 make-inventory.py <repo root>"""
import glob, json, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, *a)


def chapters(path):
    s = open(path, encoding='utf-8').read()
    out = []
    for m in re.finditer(r'\{"k": "[A-Z0-9]+", "part"', s):
        i = j = m.start(); d = 0; ins = esc = False
        while True:
            c = s[j]
            if ins:
                if esc: esc = False
                elif c == '\\': esc = True
                elif c == '"': ins = False
            else:
                if c == '"': ins = True
                elif c == '{': d += 1
                elif c == '}':
                    d -= 1
                    if d == 0: break
            j += 1
        out.append(json.loads(s[i:j + 1]))
    return out


def frames(path):
    if not os.path.exists(path): return 0
    b = open(path, 'rb').read()
    return b.count(b'ANMF') if b'ANIM' in b else 1


def src(lens):
    return lens['src'].split('?')[0] if lens and 'src' in lens else None


RL = chapters(P('books/read/index.html'))
LS = {c['k']: c for c in chapters(P('books/read/lesson.html'))}
pics = {os.path.basename(p): frames(p) for p in glob.glob(P('books/pictures/*.webp'))}

# Learn pages: the picture at the top (the first .media image), or none
learn = {}
for f in sorted(glob.glob(P('learn/*.html'))):
    b = os.path.basename(f)
    if b in ('index.html',) or b.endswith('-preview.html') and b not in ('f8-preview.html',):
        continue
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<img class="media" src="([^"]+)"', s)
    k = b.replace('-preview', '').replace('.html', '').upper()
    top = m.group(1) if m else None
    tf = 0
    if top:
        tf = frames(P('learn', top)) if top.endswith('.webp') else 0
    learn[k] = {'page': 'learn/' + b, 'top': top, 'top_frames': tf,
                'open': 'books/read/index-preview.html' in s and not m}

inv = []
for c in RL:
    k = c['k']
    clips = c.get('clips', [])
    rl_pops, ls_stage = [], []
    lines = 0
    for ci, cl in enumerate(clips):
        for li, l in enumerate(cl.get('l', [])):
            lines += 1
            s1 = src(l.get('lens'))
            if s1:
                rl_pops.append({'clip': ci, 'line': li, 'src': s1, 'frames': frames(P('books/read', s1))})
    for ci, cl in enumerate(LS.get(k, {}).get('clips', [])):
        for li, l in enumerate(cl.get('l', [])):
            s2 = src(l.get('lens'))
            if s2:
                ls_stage.append({'clip': ci, 'line': li, 'src': s2, 'frames': frames(P('books/read', s2))})
    lp = learn.get(k)
    inv.append({
        'k': k, 'part': c.get('part'), 'title': c.get('t'), 'clips': len(clips), 'seconds': sum(x.get('s', 0) for x in clips),
        'lines': lines,
        'learn_page': lp['page'] if lp else None, 'learn_top': lp['top'] if lp else None,
        'learn_top_moving': bool(lp and lp['top_frames'] > 1), 'learn_open': bool(lp and lp['open']),
        'rl_pops_moving': sorted({p['src'] for p in rl_pops if p['frames'] > 1}),
        'rl_pops_still': sorted({p['src'] for p in rl_pops if p['frames'] == 1}),
        'rl_lines_with_pop': len({(p['clip'], p['line']) for p in rl_pops}),
        'lesson_stages_moving': sorted({p['src'] for p in ls_stage if p['frames'] > 1}),
        'lesson_stages_still': sorted({p['src'] for p in ls_stage if p['frames'] == 1}),
        'clip_titles': [x.get('t') for x in clips],
        'clip_stage': [sorted({p['src'] for p in ls_stage if p['clip'] == i and p['frames'] > 1}) for i in range(len(clips))],
    })
json.dump({'chapters': inv, 'pictures': pics}, open(os.path.join(HERE, 'inventory.json'), 'w'), indent=1, ensure_ascii=False)

# inventory.md
L = ['# Moving pictures: inventory (read from the files, 14 Dec 2026)', '',
     'Source: `make-inventory.py` on the repo (learn/*.html, books/read/index.html = Read & listen, books/read/lesson.html = the picture lesson, frame counts of every .webp). "Moving" = more than one frame.', '',
     f'- books/pictures: {len(pics)} pictures, {sum(1 for v in pics.values() if v > 1)} moving.',
     f'- Learn chapter pages read: {len(learn)} (73 chapter pages + learn/f8-preview.html); with a MOVING picture at the top: {sum(1 for v in learn.values() if v["top_frames"] > 1)}; a Handbook page picture (still): {sum(1 for v in learn.values() if v["top"] and v["top_frames"] <= 1)}; no picture at the top (open chapters show the Read & listen player; F8 preview): {sum(1 for v in learn.values() if not v["top"])}.',
     f'- Read & listen chapters: {len(inv)}; pop-ups timed to the audio in {sum(1 for c in inv if c["rl_pops_moving"] or c["rl_pops_still"])} chapters ({sum(len(c["rl_pops_moving"]) for c in inv)} moving pictures, {sum(len(c["rl_pops_still"]) for c in inv)} still).',
     f'- The picture lesson (books/read/lesson.html, held): a stage picture on the lines of {sum(1 for c in inv if c["lesson_stages_moving"])} chapters, {sum(len(c["lesson_stages_moving"]) for c in inv)} moving stage pictures in all.', '',
     '| Ch | Title | Learn top picture | Read & listen pop-ups (moving / still) | Picture lesson stages (moving) | Clips, s |',
     '|---|---|---|---|---|---|']
for c in inv:
    top = '—' if not c['learn_page'] else ('none (player only)' if c['learn_open'] else ('none' if not c['learn_top'] else ('MOVING ' if c['learn_top_moving'] else 'still ') + os.path.basename(c['learn_top'])))
    L.append(f"| {c['k']} | {c['title']} | {top} | {len(c['rl_pops_moving'])} / {len(c['rl_pops_still'])} | {len(c['lesson_stages_moving'])} | {c['clips']}, {c['seconds']} |")
open(os.path.join(HERE, 'inventory.md'), 'w').write('\n'.join(L) + '\n')

# plan.md: one moment per clip (one idea each); reuse = the picture lesson's moving stage on that clip, else make
L = ['# Moving pictures: plan per chapter (draft, 14 Dec 2026)', '',
     'One moment per Read & listen clip (each clip is one idea: an explanation, an example, a try-it). "Reuse" names the moving stage picture the held picture lesson (books/read/lesson.html) already shows on that clip; "make" means no moving picture exists for that clip yet and one is drawn in the H1 sample\'s way (a scene in the page, timed to the words, about 0.3-0.5 h each with checks). Size: S = up to 3 to make, M = 4-6, L = 7 or more. Part openers (O1-O10), W, GD, GL are left out: no idea to show.',
     'The H1 sample (learn/h1-moving-preview.html) shows the target: 11 scenes over 5 clips, several per explaining clip, every pause respected (no answer before it is said).', '',
     '| Ch | Title | Clips | Reuse (moving stage) | Make | Size |', '|---|---|---|---|---|---|']
tot_make = tot_reuse = 0; sizes = {'S': 0, 'M': 0, 'L': 0}
for c in inv:
    if c['k'] in ('W', 'GD', 'GL') or c['k'].startswith('O') or not c['clips']:
        continue
    reuse, make = [], []
    for i, t in enumerate(c['clip_titles']):
        (reuse if c['clip_stage'][i] else make).append(f"{i + 1} {t}")
    if c['k'] == 'H1':
        make = ['done in the sample (11 scenes)']; reuse = []
    tot_make += len(make) if c['k'] != 'H1' else 0; tot_reuse += len(reuse)
    n = len(make) if c['k'] != 'H1' else 0
    sz = '—' if c['k'] == 'H1' else ('S' if n <= 3 else 'M' if n <= 6 else 'L')
    if sz in sizes: sizes[sz] += 1
    L.append(f"| {c['k']} | {c['title']} | {c['clips']} | {'; '.join(reuse) or '—'} | {'; '.join(make) or '—'} | {sz} |")
L += ['', f'Totals: {tot_reuse} clips can reuse a moving stage picture as it is; {tot_make} clips need a new moving scene. Chapters by size: S {sizes["S"]}, M {sizes["M"]}, L {sizes["L"]}.',
      f'Size of the whole job (an estimate from the H1 sample: 11 scenes for 5 clips, about 2 scenes per clip; one run of about 2 h made and checked them): {tot_make} clips x 2 = about {tot_make * 2} new scenes, about {round(tot_make * 2 * 2 / 11)} hours of runs, one chapter per run = {sum(sizes.values())} runs. Reusing a moving stage on a page is generator work, no drawing.']
open(os.path.join(HERE, 'plan.md'), 'w').write('\n'.join(L) + '\n')
print('chapters', len(inv), 'learn pages', len(learn), 'make', tot_make, 'reuse', tot_reuse, sizes)
