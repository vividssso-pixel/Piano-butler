#!/usr/bin/env python3
"""ONE PHRASE, ONE SCREEN (Director, 23 Dec 2026; her 20:07 "음악분석 연습기능은 너가 맡아줘", 20:11 "응" to a sample of two phrases;
21:00 "1+2 조인되는걸 굳이 따로해?", 21:01 "해줘봐" to three steps and no join screen).
A SAMPLE for her to judge on a phone, nothing more: the Rondo's first two phrases, each on one screen with the same score
on top and three steps: Listen (with the one thing to know and "Hear it" for the ending), Play, Check. There is no screen
for a join: from the second phrase on, Play can start one phrase earlier ("1 + 2 together"). A phrase that was heard
before opens in Play. Check records the reader (kept in the page's memory only, never sent) and asks three things.
It is the practice page (model_practice.build()) with its own shell on top: the same engine, notes, tiles and switches.
Writes analysis/<slug>-steps.html, HELD (noindex, nofollow; not linked; not in the sitemap), and the tiles of the pairs.
Usage: model_steps.py <site dir>                              (builds the practice page in memory first)
       model_steps.py --restyle <built steps.html> <out.html> (the same page with steps.css, steps.js and the words put in again)"""
import sys, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'mozart-rondo-sonata-c-major-k545'
# The words. Taken from the analysis page's own, checked sentences (model_mozart.PIECES p1, p2 and KNOW 'At the piano') and
# from the notes and the 1878 score's marks (p1: mf at the upbeat, p from bar 2; p2: f from its first chords; its run starts
# on A5, the top note of the phrase, and ends on C5). 'end' is the score beat where "Hear it" starts (p1: bar 3; p2: bar 7).
# 'pair': the item that holds this phrase with the one before it. A fresh reviewer read the words against the notes on
# 23 Dec. DRAFT: hers to change.
STEPS = {
 'order': ['p1', 'p2'],
 'items': {
  'p1': {'listen': 'Short chords, then a smooth run.',
         'know': 'It stops on G, as if asking.',
         'name': ['an', 'imperfect cadence', 'a comma, not a full stop'], 'end': 5,
         'check': ['Are the chords short and light?', 'Is the run smooth and even?', 'Is the run quieter than the chords?']},
  'p2': {'listen': 'It starts the same. This time the run starts high.',
         'know': 'Phrase 1 asked. This one answers: it lands on C.',
         'name': ['a', 'perfect cadence', 'a full stop'], 'end': 13,
         'pair': 'p1p2', 'pairWord': '1 + 2 together',
         'check': ['Are the loud chords short?', 'Is the run even, all the way to C?', 'Did the beat stay steady to the last note?']},
 }}
PAIRS = [('p1p2', 'p1', 'p2')]     # (id, from the start of this phrase, to the end of this one)
ANCHOR = "open((location.hash||'').slice(1)||D.order[0],true);"
API = "window.PBP={open:open,start:start,stop:stop,st:st,TP:TP,TG:TG,D:D,item:function(){return item}};"
nocom = lambda s: re.sub(r'/\*.*?\*/', '', s, flags=re.S)
rd = lambda f: nocom(open(os.path.join(HERE, 'steps', f)).read())
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
DATA = re.compile(r'(<script type="application/json" id="data">)(.*?)(</script>)', re.S)
def shell():
    return ('<style id="stepsCss">' + rd('steps.css') + '</style>',
            f'<script type="application/json" id="steps">{J(STEPS)}</script><script id="stepsJs">{rd("steps.js")}</script>')

def transform(h, pairs):
    assert h.count(ANCHOR) == 1, 'practice.js has changed: the last line of the engine was not found'
    m = DATA.search(h); d = json.loads(m.group(2)); ids = {x['id'] for x in d['items']}
    for k in STEPS['order']: assert k in ids, k
    d['items'] += pairs                                   # played from Play only: not in the order, not on the route
    for k in STEPS['items'].values(): assert k.get('pair', pairs[0]['id']) in {p['id'] for p in pairs}
    h = h[:m.start(2)] + J(d) + h[m.end(2):]
    h = h.replace(ANCHOR, API + ANCHOR)
    h = re.sub(r'<header\b.*?</header>', '', h, count=1, flags=re.S)
    h = re.sub(r'<link rel="stylesheet" href="\.\./lib/pb-header\.css[^>]*>', '', h)
    h = re.sub(r'<title>.*?</title>', '<title>Mozart’s Rondo, K. 545: one phrase at a time (sample) | Piano Butler</title>', h, count=1, flags=re.S)
    h = h.replace(f'/analysis/{SLUG}-practice.html">', f'/analysis/{SLUG}-steps.html">', 1)
    assert 'noindex, nofollow' in h
    h = h.replace('<body data-piece=', '<body class="steps" data-piece=', 1)
    css, js = shell()
    return h.replace('</head>', css + '</head>', 1).replace('</body>', js + '</body>', 1)

def restyle(h):
    css, js = shell()
    h, a = re.subn(r'<style id="stepsCss">.*?</style>', lambda m: css, h, count=1, flags=re.S)
    h, b = re.subn(r'<script type="application/json" id="steps">.*?</script><script id="stepsJs">.*?</script>', lambda m: js, h, count=1, flags=re.S)
    assert a == 1 and b == 1, 'not a built steps page'
    return h

if __name__ == '__main__':
    if sys.argv[1] == '--restyle':
        out = sys.argv[3]; h = restyle(open(sys.argv[2]).read())
    else:
        sys.path.insert(0, HERE); import model_practice as PR, site_header
        MP, M = PR.MP, PR.M; PH = {p['id']: p for p in M.PHRASES}; N = {p['id']: i + 1 for i, p in enumerate(M.PHRASES)}
        pairs = [{'id': pid, 'kind': 'pair', 'n': N[b], 'from': a, 'to': b, 'piece': PH[a]['piece'], 'sec': PR.SECOF[PH[a]['piece']],
                  't': f'Phrases {N[a]} + {N[b]}', 'bars': PR.bar_label(PH[a]['s'], PH[b]['e']), 's': PH[a]['s'], 'e': PH[b]['e'], 'note': '',
                  'rows': MP.rows_for('ph-' + pid, PH[a]['s'], PH[b]['e'])} for pid, a, b in PAIRS]
        # the practice page as it is published (its old header rules gone), then the pairs and the shell
        out = f'{PR.SITE}/analysis/{SLUG}-steps.html'; h = transform(site_header.finish(PR.build()), pairs)
    open(out, 'w').write(h); print('wrote', out, len(h), 'bytes')
