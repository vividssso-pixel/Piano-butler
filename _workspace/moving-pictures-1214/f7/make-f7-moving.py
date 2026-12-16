#!/usr/bin/env python3
"""Writes learn/f7-moving-preview.html (HELD) from f7-moving.src.html.
Usage: python3 make-f7-moving.py <repo root>
The clips, their lines and times are the Read & listen chapter F7's own, read from books/read/index.html (nothing written
there); the ornament sign from _workspace/period-styles/bars/feta-ornaments.json; the treble clef from ../treble.txt."""
import json, os, sys
root = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(root, 'books/read/index.html'), encoding='utf-8').read()
ch, _ = json.JSONDecoder().raw_decode(s[s.index('{"k": "F7"'):])
assert len(ch['clips']) == 5
clips = [{'t': c['t'], 'f': c['f'].split('/')[-1], 's': c['s'],
          'l': [{k: l[k] for k in ('t0', 't1', 'who', 'text') if k in l} for l in c['l']]} for c in ch['clips']]
gl = json.load(open(os.path.join(root, '_workspace/period-styles/bars/feta-ornaments.json'), encoding='utf-8'))
treble = open(os.path.join(here, '..', 'treble.txt')).read().strip()
src = open(os.path.join(here, 'f7-moving.src.html'), encoding='utf-8').read()
out = (src.replace('{{CLIPS}}', json.dumps(clips, ensure_ascii=False, separators=(',', ':'))).replace('{{NOTES}}', '{}')
          .replace('{{BARS}}', '{}').replace('{{GLYPHS}}', json.dumps({k: v['d'] for k, v in gl.items()}, separators=(',', ':')))
          .replace('{{TREBLE}}', treble))
assert '{{' not in out
open(os.path.join(root, 'learn/f7-moving-preview.html'), 'w', encoding='utf-8').write(out)
print('learn/f7-moving-preview.html', len(out.encode()), 'bytes')
