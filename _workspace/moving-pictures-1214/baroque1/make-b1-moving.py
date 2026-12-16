#!/usr/bin/env python3
"""Writes learn/styles-baroque-1-moving-preview.html (HELD) from b1-moving.src.html.
Usage: python3 make-b1-moving.py <repo root>
Everything it plays and says is Baroque 1's version B, as the held page learn/styles-baroque-1-preview.html carries it
(6f5495b): the clips, their lines and times are read from that page (nothing written there); the piano notes' onset
times from _workspace/period-styles/clips-b.json (checked equal to the page's line times); the two engraved bars from
learn/styles/baroque-1/bar1.svg and bar5.svg (LilyPond, 6f5495b); the ornament signs from bars/feta-ornaments.json;
the treble clef from ../treble.txt (Noto Music, as H1). The scenes and their times are in the src file."""
import json, os, re, sys
root = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
page = open(os.path.join(root, 'learn/styles-baroque-1-preview.html'), encoding='utf-8').read()
i = page.index('"B":[{"t":"The riddle"') + 4
B, _ = json.JSONDecoder().raw_decode(page[i:])
J = json.load(open(os.path.join(root, '_workspace/period-styles/clips-b.json'), encoding='utf-8'))
assert len(B) == len(J) == 11
clips, notes = [], []
for c, j in zip(B, J):
    assert [(l['t0'], l['t1']) for l in c['l']] == [(l['t0'], l['t1']) for l in j['l']], c['t']
    clips.append({'t': c['t'], 'f': c['f'].split('/')[-1], 's': c['s'],
                  'l': [{k: l[k] for k in ('t0', 't1', 'who', 'text') if k in l} for l in c['l']]})
    notes.append({str(n): l.get('notes') or [] for n, l in enumerate(j['l']) if l['who'] == 'piano'})
def bar(fn, sign):
    s = open(os.path.join(root, 'learn/styles/baroque-1', fn), encoding='utf-8').read()
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    body = s[s.index('</style>') + 8: s.rindex('</svg>')].strip()
    heads = []
    for m in re.finditer(r'<g transform="translate\(([-\d.]+), ([-\d.]+)\)">\s*<path transform="scale\(0\.0040, -0\.0040\)" d="M220 135c11 0 106', body):
        heads.append([float(m.group(1)), float(m.group(2))])
    rh = sorted([h for h in heads if h[1] < 11], key=lambda h: h[0])
    sg = re.search(r'<g transform="translate\(([-\d.]+), ([-\d.]+)\)">\s*<path[^>]*d="' + re.escape(sign), body)
    assert sg, fn
    gstart = sg.start(); gend = body.index('</g>', gstart) + 4
    plain = (body[:gstart] + body[gend:]).replace('#e4572e', '#26296b')
    marked = body.replace('#e4572e', '#26296b')
    return {'vb': vb, 'plain': re.sub(r'\s+', ' ', plain), 'marked': re.sub(r'\s+', ' ', marked), 'rh': rh,
            'sign': [float(sg.group(1)), float(sg.group(2))]}
b1 = bar('bar1.svg', 'M215 45c4 5'); b5 = bar('bar5.svg', 'M19 -147')
assert len(b1['rh']) == 11 and len(b5['rh']) == 12, (len(b1['rh']), len(b5['rh']))
gl = json.load(open(os.path.join(root, '_workspace/period-styles/bars/feta-ornaments.json'), encoding='utf-8'))
treble = open(os.path.join(here, '..', 'treble.txt')).read().strip()
src = open(os.path.join(here, 'b1-moving.src.html'), encoding='utf-8').read()
out = (src.replace('{{CLIPS}}', json.dumps(clips, ensure_ascii=False, separators=(',', ':')))
          .replace('{{NOTES}}', json.dumps(notes, separators=(',', ':')))
          .replace('{{BARS}}', json.dumps({'b1': b1, 'b5': b5}, separators=(',', ':')))
          .replace('{{GLYPHS}}', json.dumps({k: v['d'] for k, v in gl.items()}, separators=(',', ':')))
          .replace('{{TREBLE}}', treble))
assert '{{' not in out
open(os.path.join(root, 'learn/styles-baroque-1-moving-preview.html'), 'w', encoding='utf-8').write(out)
print('learn/styles-baroque-1-moving-preview.html', len(out.encode()), 'bytes')
