"""Which notes the 1878 edition spells with a flat (16 Dec practice page): body.ly read bar by bar, per hand.
notes.json comes from MIDI and has no spelling; the practice page names black keys as sharps unless listed here."""
import re, json, sys
src = open(__file__.replace('spell.py', 'body.ly')).read()
PC = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
def parse(block, hand):
    out = []; bar = None
    for ln in block.split('\n'):
        m = re.match(r'\s*%\s*(\d+)(b?)', ln)
        if m: bar = int(m.group(1)); cont = bool(m.group(2)); first = True; continue
        if bar is None or not ln.strip(): continue
        segs = ln.split('|')
        for k, sg in enumerate(segs):
            b = bar + k - (1 if cont else 0) if not cont else bar + k
            for t in re.findall(r"(?<![a-z\\])([a-g])(es|is)(?=[',\s>~(\)\d\-_^.]|$)", sg):
                if t[1] == 'es': out.append([b, (PC[t[0]] - 1) % 12, t[0].upper() + '♭'])
        bar = bar + len(segs) - 1
    return out
rh = src[src.index('rh = {'):src.index('lh = {')]; lh = src[src.index('lh = {'):]
F = sorted({tuple(x) for x in parse(rh, 0) + parse(lh, 1)})
print(json.dumps(F, ensure_ascii=False))
