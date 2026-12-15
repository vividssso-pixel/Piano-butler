#!/usr/bin/env python3
"""Write audio-lines.md (F8) or audio-lines.md (Baroque 1) from a clips.json: every line with its time.
Usage: audio_lines.py <clips.json> <out.md> <title> <audio dir prefix>"""
import json, sys
C, OUT, TITLE, PRE = sys.argv[1:5]; c = json.load(open(C)); tot = sum(x['s'] for x in c)
W = {'B': 'Butler', 'P': 'Clara', 'piano': '(sound)'}
o = [f'# {TITLE}: the audio lines and their times', '', 'Times in seconds from the start of each clip. Rebuilt 15 Dec 2026 (the fun rewrite, Director\'s note 13:17; one voice per sentence).',
     f'Total: {tot} s (about {tot / 60:.1f} minutes).', '']
for i, x in enumerate(c):
    o += ['', f"## {i + 1}. {x['t']} ({x['s']} s, `{PRE}{x['f'].split('/')[-1].split('?')[0]}`, page {x['p']})", '', '| from | to | who | line | page area |', '|---|---|---|---|---|']
    for l in x['l']:
        cue = l.get('cue') or {}
        o.append(f"| {l['t0']:.2f} | {l['t1']:.2f} | {W.get(l['who'], l['who'])} | {l.get('text') or ''} | p. {cue.get('p', '')} {cue.get('r', '')} |")
open(OUT, 'w').write('\n'.join(o) + '\n'); print(OUT, tot)
