"""The one map of the long pages (model_page.py, debussy_page.py): a block for each part, in the order you HEAR, the blocks wrap on a phone.
The same classes as the short pages' map (lib.py), so the lights and the small bar work the same way. MODEL.md section 9."""
import html, os, re
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
nocom = lambda s: re.sub(r'/\*.*?\*/', '', s, flags=re.S)                 # no work notes in the page source
rd = lambda f: nocom(open(os.path.join(HERE, f)).read())
def blocks(parts, pieces, keys, moms):
    """All numbers in heard beats. parts: (a, z, letter, class, name); pieces: (a, z, i, title, first bar, id); keys: (a, z, short name, colour); moms: (x, label, title)."""
    assert parts[0][0] == 0 and all(p[1] == q[0] for p, q in zip(parts, parts[1:])), 'the parts must follow each other'
    assert pieces[0][0] == 0 and pieces[-1][1] == parts[-1][1] and all(p[1] == q[0] for p, q in zip(pieces, pieces[1:])), 'the pieces must follow each other'
    M = mini = ''
    for a, z, s, c, t in parts:
        n = z - a; g = lambda x, y: f'grid-column:{max(a, x) - a + 1}/{min(z, y) - a + 1}'
        inn = lambda R: [r for r in R if r[0] < z and r[1] > a]
        ps = inn(pieces); wide = max(86, min(320, 58 * len(ps)))
        M += f'<div class="mp" style="flex:{n} 1 {wide}px"><div class="mg" style="grid-template-columns:repeat({n},1fr)"><button type="button" class="ws {c}" data-s="{a}" data-e="{z}" data-n="{E(s)}: {E(t)}" style="{g(a, z)}" aria-label="Play {E(s)}: {E(t)}"><b>{E(s)}</b> {E(t)}</button>'
        M += ''.join(f'<button type="button" class="wp" data-p="{i}" data-go="{pid}" data-s="{x}" data-e="{y}" style="{g(x, y)}" aria-label="Play piece {i + 1}: {E(tt)}">{i + 1}</button>' for x, y, i, tt, b, pid in ps)
        for x, y, nm, col in inn(keys):
            w = (min(z, y) - max(a, x)) / n * wide
            M += f'<div class="wk" data-s="{max(a, x)}" data-e="{min(z, y)}" style="{g(x, y)};background:{col}" title="{E(nm)}">{E(nm) if w > 6.4 * len(nm) + 6 else "&nbsp;"}</div>'
        ms = [m for m in moms if a <= m[0] < z]
        for k, (x, lb, tt) in enumerate(ms):
            y = ms[k + 1][0] if k + 1 < len(ms) else z
            if k + 1 == len(ms) and (z - x) / n * wide < 7 * len(lb):   # a moment at the end of a part: its word ends there
                x0 = a if k == 0 else (ms[k - 1][0] + x) // 2; M += f'<div class="wm r" style="{g(x0, z)}" title="{E(tt)}">{E(lb)}</div>'
            else:
                if k + 2 == len(ms) and (z - ms[-1][0]) / n * wide < 7 * len(ms[-1][1]): y = (x + ms[-1][0]) // 2
                M += f'<div class="wm" style="{g(x, y)}" title="{E(tt)}">{E(lb)}</div>'
        M += ''.join(f'<div class="wb" style="{g(x, y)};grid-row:5">{b}</div>' for x, y, i, tt, b, pid in ps) + '</div></div>'
        mini += f'<i data-s="{a}" data-e="{z}" style="flex:{n}"></i>'
    return M, mini
NOWBAR = lambda mini, cls='': f'<div id="nowbar"{cls} hidden><div class="mini">{mini}</div><p id="nowT"></p><button type="button" id="nowX">■ Stop</button></div><a id="upMap" href="#map" hidden>↑ Map</a>'
# the small score window: under the map (with the link to the piece's own section), under the Play at the end, and on the practice page
FW = lambda link='': '<div class="fw" hidden><div class="fwh"><p class="fwT" aria-live="polite"></p><button type="button" class="fwX">■ Stop</button></div><div><div class="exs"></div></div>' + (f'<a class="fwl" href="#{link}">Read about this piece ↓</a>' if link else '') + '</div>'
TEMPO = '<div class="tempo"></div><p class="lg">Set your own speed, or tap the beat. It changes every “Slow” button on this page; “Listen” stays at speed. The mark on the slider is “At speed”.</p>'
CSS = rd('topmap.css') + rd('beat.css')
JS = rd('beat.js') + rd('tempo.js') + rd('whole.js')
