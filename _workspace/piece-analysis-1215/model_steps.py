#!/usr/bin/env python3
"""ONE PHRASE, ONE SCREEN (Director, 23 Dec 2026; her 20:07 "음악분석 연습기능은 너가 맡아줘", 20:11 "응" to a sample of two phrases).
A SAMPLE for her to judge on a phone, nothing more: the Rondo's first two phrases and the join between them, each on one
screen with the same score on top and four steps: Listen, Know, Play, Check. The analysis sentence stands in Know; Check
records the reader (kept in the page's memory only, never sent) and asks three things to listen for.
It is the practice page (model_practice.build()) with its own shell on top: the same engine, notes, tiles and switches.
Writes analysis/<slug>-steps.html, HELD (noindex, nofollow; not linked; not in the sitemap).
Usage: model_steps.py <site dir>            (builds the practice page in memory first)
       model_steps.py --from <practice.html> <out.html>   (the same change on a page that is already built)"""
import sys, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'mozart-rondo-sonata-c-major-k545'
# The words. Taken from the analysis page's own, checked sentences (model_mozart.PIECES p1, p2 and KNOW 'At the piano') and
# from the notes and the 1878 score's marks (p1: mf at the upbeat, p from bar 2; p2: f from its first chords; its run starts
# on A5, the top note of the phrase, and ends on C5). 'end' is the score beat where "Hear the ending" starts (p1: bar 3;
# p2: bar 7). A fresh reviewer read them against the notes on 23 Dec. DRAFT: hers to change.
STEPS = {
 'order': ['p1', 'j1', 'p2'],
 'items': {
  'p1': {'listen': 'Short chords, then a smooth run.',
         'know': ['This phrase stops on G.', 'It sounds like a question.'],
         'name': ['an', 'imperfect cadence', 'A comma, not a full stop.'], 'end': 5,
         'check': ['Are the chords short and light?', 'Is the run smooth and even?', 'Is the run quieter than the chords?']},
  'j1': {'listen': 'The end of the question, straight into the answer.',
         'check': ['Did the beat keep going across the join?']},
  'p2': {'listen': 'It starts the same. This time the run starts high.',
         'know': ['Phrase 1 asked. This one answers.', 'It lands on C, and sounds finished.'],
         'name': ['a', 'perfect cadence', 'A full stop.'], 'end': 13,
         'check': ['Are the loud chords short?', 'Is the run even, all the way to C?', 'Did the beat stay steady to the last note?']},
 }}
ANCHOR = "open((location.hash||'').slice(1)||D.order[0],true);"
API = "window.PBP={open:open,start:start,stop:stop,st:st,TP:TP,TG:TG,D:D,item:function(){return item}};"
nocom = lambda s: re.sub(r'/\*.*?\*/', '', s, flags=re.S)
rd = lambda f: nocom(open(os.path.join(HERE, 'steps', f)).read())

def transform(h):
    assert h.count(ANCHOR) == 1, 'practice.js has changed: the last line of the engine was not found'
    for k in STEPS['order']: assert f'"id":"{k}"' in h, k
    h = h.replace(ANCHOR, API + ANCHOR)
    h = re.sub(r'<header\b.*?</header>', '', h, count=1, flags=re.S)
    h = re.sub(r'<link rel="stylesheet" href="\.\./lib/pb-header\.css[^>]*>', '', h)
    h = re.sub(r'<title>.*?</title>', '<title>Mozart’s Rondo, K. 545: one phrase at a time (sample) | Piano Butler</title>', h, count=1, flags=re.S)
    h = h.replace(f'/analysis/{SLUG}-practice.html">', f'/analysis/{SLUG}-steps.html">', 1)
    assert 'noindex, nofollow' in h
    h = h.replace('<body data-piece=', '<body class="steps" data-piece=', 1)
    h = h.replace('</head>', '<style>' + rd('steps.css') + '</style></head>', 1)
    data = json.dumps(STEPS, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    h = h.replace('</body>', f'<script type="application/json" id="steps">{data}</script><script>{rd("steps.js")}</script></body>', 1)
    return h

if __name__ == '__main__':
    if sys.argv[1] == '--from':
        out = sys.argv[3]; h = transform(open(sys.argv[2]).read())
    else:
        sys.path.insert(0, HERE); import model_practice as PR
        import site_header                      # the practice page as it is published (its old header rules gone), then the shell
        out = f'{PR.SITE}/analysis/{SLUG}-steps.html'; h = transform(site_header.finish(PR.build()))
    open(out, 'w').write(h); print('wrote', out, len(h), 'bytes')
