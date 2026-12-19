"""The royal clips and the cast strip on an analysis page (MODEL.md section 11). Used by onepage/lib.py when page.py gives royal=[dict(piece=, dir=, id=, strip=)]."""
import json, os, re, html, hashlib, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); E = html.escape
NAME = dict(Q='Queen', K='King', B='Butler', C='Clara', M='♪'); DOES = dict(Q='the right hand, the tune', K='the left hand, the bass', B='explains', C='asks')
HAND = dict(R='right hand', L='left hand', RL='both hands')
def face(k):                                               # the book's own pieces and the butler's oval portrait (drills.src.html VIC_QUEEN, VIC_KING, VIC_PAWN, VIC_CAMEO)
    s = json.load(open(HERE + '/cast.json'))[k]
    return s.replace('<svg ', '<svg aria-hidden="true" ', 1).replace('bk1', 'rycam') if k == 'B' else f'<svg viewBox="-24 -104 48 106" aria-hidden="true">{s}</svg>'
def make(SITE, slug, royal, label, spq):
    """-> {piece index: html}, data for D.royal"""
    box, data, who = {}, [], []
    for r in royal:
        c = next(x for x in json.load(open(os.path.join(r['dir'], 'clips.json'))) if x['id'] == r['id']); who += [l['who'] for l in c['lines'] if l['who'] != 'M' and l['who'] not in who]
    for k, r in enumerate(royal):
        c = next(x for x in json.load(open(os.path.join(r['dir'], 'clips.json'))) if x['id'] == r['id']); out = f'{SITE}/analysis/media/{slug}/royal'; os.makedirs(out, exist_ok=True)
        src = f"{r['dir']}/{r['id']}.mp3"; dst = f"{out}/{r['id']}.mp3"; v = hashlib.md5(open(src, 'rb').read()).hexdigest()[:8]
        if not os.path.exists(dst) or open(dst, 'rb').read() != open(src, 'rb').read(): shutil.copyfile(src, dst)
        li, notes = '', []
        for l in c['lines']:
            if l['who'] == 'M':
                b = sorted({n[1] for n in l['notes']}); nm = [label[x] or 'the start' for x in (b[0], b[-1])]
                t = (nm[0] if b[0] == 0 else f'bar {nm[0]}') + ('' if b[0] == b[-1] else f' to bar {nm[1]}' if b[0] == 0 else f'') + ', ' + HAND[l['hands']]
                if b[0] and b[0] != b[-1]: t = f'bars {nm[0]}-{nm[1]}, ' + HAND[l['hands']]
                for n in l['notes']: notes.append([n[0], round(min(n[0] + max(.1, (n[5] if len(n) > 5 else spq[n[2]]) - .02), l['t1']), 3), n[2]])
            else: t = l['text']
            li += f'<li class="{l["who"]}"><b>{NAME[l["who"]]}</b><span>{E(t, quote=False)}</span></li>'
        cast = '<div class="cast" aria-label="Who speaks">' + ''.join(f'<div>{face(w)}<span><b>{NAME[w]}</b>: {DOES[w]}</span></div>' for w in 'QKBC' if w in who) + '</div>' if k == 0 else ''
        box.setdefault(r['piece'], ''); box[r['piece']] += f'''{cast}<div class="ry" data-r="{k}"><div class="ryh"><button class="btn">▶ Listen ({round(c['sec'])} s)</button><b>{E(c['t'], quote=False)}</b></div><audio preload="none" src="media/{slug}/royal/{r['id']}.mp3?v={v}"></audio><ol class="ryw" tabindex="0" aria-label="The words of this scene">{li}</ol></div>'''
        data.append(dict(lines=[[l['t0'], l['t1']] for l in c['lines']], notes=notes, **({'strip': ['c-' + x for x in r['strip']]} if r.get('strip') else {})))
    return box, data
def css(): return re.sub(r'/\*.*?\*/', '', open(HERE + '/royal.css').read(), flags=re.S)
def js(): return re.sub(r'/\*.*?\*/', '', open(HERE + '/royal.js').read(), flags=re.S)
