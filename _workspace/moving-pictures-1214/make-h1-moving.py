#!/usr/bin/env python3
"""Writes learn/h1-moving-preview.html (held sample) from h1-moving.src.html.
Usage: make-h1-moving.py <repo root> <read-and-listen chapters json>  (the json: books/read/index.html's chapter data, read by read-chapters.py)
The clips, their lines and times come from the Read & listen chapter H1 unchanged; the treble clef is Noto Music's outline
(_workspace/reference-sheets-1214/glyph_paths.json)."""
import json, os, sys
root, chj = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'h1-moving.src.html'), encoding='utf-8').read()
gp = json.load(open(os.path.join(root, '_workspace/reference-sheets-1214/glyph_paths.json'), encoding='utf-8')) if os.path.exists(os.path.join(root, '_workspace/reference-sheets-1214/glyph_paths.json')) else None
treble = gp['treble']['d'] if gp else open(os.path.join(here, 'treble.txt')).read().strip()
h1 = [c for c in json.load(open(chj, encoding='utf-8')) if c['k'] == 'H1'][0]
clips = [{'t': c['t'], 'f': c['f'].split('/')[-1], 's': c['s'],
          'l': [{k: l[k] for k in ('t0', 't1', 'who', 'text') if k in l} for l in c['l']]} for c in h1['clips']]
assert len(clips) == 5
out = src.replace('{{TREBLE}}', treble).replace('{{CLIPS}}', json.dumps(clips, ensure_ascii=False, separators=(',', ':')))
assert '{{' not in out
open(os.path.join(root, 'learn/h1-moving-preview.html'), 'w', encoding='utf-8').write(out)
print('learn/h1-moving-preview.html', len(out.encode()), 'bytes')
