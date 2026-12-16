#!/usr/bin/env python3
"""Piece analysis (15 Dec 2026; revised 16 Dec 2026 nightly, Director's note 15 Dec 23:29, her first principle 23:29:
cut the reader's time to understanding; humour only the catalyst): ONE generator for all piece pages. Writes
analysis/<slug>.html, HELD: robots noindex, nofollow; no sitemap line; no link from an open page.
New in the revision: (1) the whole score on the page, from a public-domain scan (scores.py: systems, bar lines,
numbered signs), with bar numbers, the parts of the plan and every sign the page explains numbered; whatever the text
or the audio names lights on the score; (2) every term and name a dictionary card (terms.py), with sound;
(3) one Listen button, the parts below it, the caption only while playing; (4) the calm template
(claude/decision-chapter-template-2026-12-15.md): one heading per section, two box styles, extras folded.
Usage: make_pages.py <engrave out dir or -> <site analysis/ dir>"""
import sys, os, json, html, re, shutil
EXD, SITE = sys.argv[1:3]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pieces import PIECES, LIGHTS
from terms import T
from scores import SCORES, sec_positions
E = html.escape

def mark(s):
    """[key|text] -> a term button; {a-b|text} -> a bars button. Unknown keys stop the build."""
    def tm(m):
        k, txt = m.group(1), m.group(2)
        if k not in T: raise SystemExit(f'unknown term {k}')
        return f'<button type="button" class="tm" data-t="{k}">{txt}</button>'
    s = re.sub(r'\[([a-z0-9]+)\|([^\]]+)\]', tm, s)
    s = re.sub(r'\{([0-9]+(?:-[0-9]+)?)\|([^}]+)\}', lambda m: f'<button type="button" class="bm" data-b="{m.group(1)}">{m.group(2)}</button>', s)
    s = re.sub(r'\((<button type="button" class="bm"[^>]*>[^<]*</button>)\)', r'<span style="white-space:nowrap">(\1)</span>', s)
    return s

CSS = r'''
@font-face{font-family:PF;src:url(../learn/pf.woff2) format('woff2');font-weight:700}
:root{--navy:#26296b;--coral:#e4572e;--bg:#fbfaf6;--line:#e2e1ec;--soft:#5f6190;--tint:#fff4ef}
*{box-sizing:border-box;min-width:0}html{-webkit-text-size-adjust:100%;scroll-padding-top:16px}
body{margin:0;background:var(--bg);color:var(--navy);font:17px/1.6 Inter,system-ui,sans-serif;overflow-x:clip}
header{display:flex;align-items:center;gap:22px;padding:14px 24px;border-bottom:1px solid var(--line);background:#fff;flex-wrap:wrap}
.logo{font-family:PF;font-weight:700;font-size:20px;display:flex;align-items:center;gap:8px;text-decoration:none;color:inherit}
nav{display:flex;gap:18px;font-size:15px;font-weight:600;flex-wrap:wrap}nav a{color:var(--navy);text-decoration:none}
main{max-width:740px;margin:0 auto;padding:28px 20px 60px}
.kick{color:var(--coral);font-size:13px;font-weight:700}
h1{font-family:PF;font-size:36px;line-height:1.15;margin:4px 0 4px}
.by{font-size:15px;font-weight:600;color:var(--soft);margin:0 0 12px}
.lead{font-size:19px;margin:0 0 18px}
h2{font-family:PF;font-size:25px;line-height:1.2;margin:44px 0 10px}
p{margin:0 0 12px}a{color:var(--navy)}
/* the two box styles */
.box{background:#fff;border:1.5px solid var(--navy);border-radius:14px;padding:16px 18px;margin:12px 0}
.bar{border-left:4px solid var(--coral);background:var(--tint);border-radius:0 12px 12px 0;padding:12px 16px;margin:12px 0}
.bar .lb{display:block;font-size:12px;font-weight:700;color:var(--coral);margin-bottom:2px}
/* inline buttons: a term or bars */
.tm,.bm{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;text-decoration:underline;text-decoration-thickness:1.5px;text-underline-offset:3px}
.tm{text-decoration-style:dotted;text-decoration-color:var(--coral)}
.bm{text-decoration-color:var(--navy);font-weight:600;white-space:nowrap}
.tm:focus-visible,.bm:focus-visible,button:focus-visible,summary:focus-visible,a:focus-visible{outline:3px solid var(--coral);outline-offset:2px;border-radius:4px}
/* listen */
.big{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;min-height:58px;border:0;border-radius:14px;background:var(--coral);color:#fff;font:700 20px Inter,system-ui,sans-serif;cursor:pointer}
.big[aria-pressed=true]{background:var(--navy)}
.parts{list-style:none;margin:10px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px 14px;font-size:14.5px}
.parts button{font:inherit;color:var(--soft);background:none;border:0;padding:6px 0;cursor:pointer;min-height:32px}
.parts button[aria-current=true]{color:var(--coral);font-weight:700}
.cap{margin-top:12px;display:none}.cap.on{display:block}
.cap .who{font-size:12px;font-weight:700;color:var(--soft)}.cap .txt{font-size:17px;line-height:1.45;min-height:50px}
.cap.c .txt{font-family:PF;font-style:italic;color:var(--coral)}
.prog{height:4px;background:var(--line);border-radius:2px;margin-top:8px;overflow:hidden}.prog i{display:block;height:100%;width:0;background:var(--coral)}
.listen p.sm{font-size:14.5px;color:var(--soft);margin:8px 0 0}
/* the score */
.scr{position:relative;background:#fff;border:1.5px solid var(--navy);border-radius:14px;overflow:hidden;margin:10px 0}
.scr .sx{overflow-x:auto;-webkit-overflow-scrolling:touch}
.scr svg.pg{display:block;width:100%;height:auto}
@media(max-width:620px){.scr svg.pg{width:760px;max-width:none}}
.pg .bn{font:600 15px Inter,system-ui,sans-serif;fill:var(--navy);paint-order:stroke;stroke:#fff;stroke-width:4px;opacity:.8}
.pg .sec{font:700 17px Inter,system-ui,sans-serif;fill:#fff}.pg .secr{fill:var(--coral)}.pg .secl{stroke:var(--coral);stroke-width:2.5}
.pg .br{fill:var(--coral);opacity:0;pointer-events:none}.pg .br.lit{opacity:.16}
.pg .sp rect{fill:#fff;fill-opacity:0;pointer-events:all;stroke:var(--coral);stroke-width:2;stroke-opacity:.55}.pg .sp.lit rect{stroke-opacity:1;stroke-width:3.5}
.pg .sp circle{fill:var(--coral)}.pg .sp text{font:700 15px Inter,system-ui,sans-serif;fill:#fff}
.pg .sp{cursor:pointer}
.pgl{font-size:12.5px;color:var(--soft);padding:6px 12px;border-top:1px solid var(--line)}
.more{display:block;width:100%;border:0;border-top:1px solid var(--line);background:#fff;color:var(--navy);font:700 15px Inter,system-ui,sans-serif;padding:12px;cursor:pointer;min-height:44px}
.dl{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:15px;font-weight:600;margin:8px 0 0}
.how{font-size:15px;color:var(--soft)}.how .sw{display:none}@media(max-width:620px){.how .sw{display:inline}}
/* peeks (score crops) */
.pk{margin-top:10px;display:grid;gap:6px}.pk svg{display:block;width:100%;height:auto;background:#fff;border:1px solid var(--line);border-radius:10px}
.pk .br{fill:var(--coral);opacity:.17}.pk .sp rect{fill:none;stroke:var(--coral);stroke-width:4}.pk .sp circle{fill:var(--coral)}.pk .sp text{font:700 17px Inter,system-ui,sans-serif;fill:#fff}
.pk .bn{font:600 17px Inter,system-ui,sans-serif;fill:var(--navy);paint-order:stroke;stroke:#fff;stroke-width:4px}
/* lists */
.lst{margin:0;padding:0;list-style:none}.lst li{padding:10px 0;border-bottom:1px solid var(--line)}.lst li:last-child{border-bottom:0}.lst b{display:block}
.strip{display:flex;gap:3px;margin:16px 0 4px}
.strip div{position:relative;border-radius:8px;background:#fff;border:1.5px solid var(--navy);padding:6px 6px 5px}
.strip div b{display:block;font:700 16px PF}.strip div i{display:block;font-style:normal;font-size:11.5px;line-height:1.25;color:var(--soft)}
.strip div small{position:absolute;top:-17px;left:2px;font-size:11px;font-weight:700;color:var(--coral)}
.strip div.ak{border-color:var(--coral)}
.rep{font-size:13px;color:var(--soft);margin:2px 0 10px}
table{border-collapse:collapse;width:100%;font-size:15.5px;line-height:1.45}
th,td{text-align:left;vertical-align:top;padding:9px 8px;border-bottom:1px solid var(--line)}th{font-size:12.5px;color:var(--soft);font-weight:700}
td.bars{white-space:nowrap}td.sec{font-weight:700;min-width:88px}
@media(max-width:520px){.plan td.sec{display:none}.plan th:nth-child(2){display:none}.plan td .s2{display:block;font-weight:700}}
.plan td .s2{display:none}
details{margin:10px 0}summary{cursor:pointer;font-weight:700;padding:10px 0;min-height:44px;list-style:none}summary::-webkit-details-marker{display:none}
summary:before{content:'+';display:inline-block;width:22px;color:var(--coral);font-weight:800}details[open]>summary:before{content:'−'}
.ex{margin:12px 0}.ex .sc{overflow-x:auto}.ex img{width:100%;height:auto;display:block}.ex.narrow img{max-width:440px}
@media(max-width:600px){.ex img{width:600px;max-width:none}.ex.narrow img{width:420px}}
.ex figcaption{font-size:15px;line-height:1.45;margin-top:8px;display:flex;gap:10px;align-items:flex-start}
.play{flex:none;border:0;background:var(--coral);color:#fff;font:700 14px Inter,system-ui,sans-serif;border-radius:999px;padding:9px 15px;cursor:pointer;min-height:40px}
.play[aria-pressed=true]{background:var(--navy)}
.mp svg{width:100%;height:auto;display:block}.mp p{font-size:14px;color:var(--soft);margin:6px 2px 0}
/* term chips */
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.chip{display:flex;align-items:center;gap:8px;border:1.5px solid var(--navy);background:#fff;border-radius:999px;padding:6px 14px 6px 6px;font:600 15px Inter,system-ui,sans-serif;color:var(--navy);cursor:pointer;min-height:40px}
.chip .n{display:inline-block;min-width:26px;height:26px;border-radius:13px;background:var(--coral);color:#fff;font:700 13px/26px Inter,system-ui,sans-serif;text-align:center}
.chip.nn{padding-left:14px;border-color:var(--line)}
.qs details{border-bottom:1px solid var(--line)}.qs ul{margin:0 0 12px;padding-left:22px;font-size:16px}
.rel{display:block;text-decoration:none;color:inherit}.rel b{display:block}.rel span{font-size:14.5px;color:var(--soft)}
.note{font-size:13.5px;color:var(--soft);border-top:1px solid var(--line);padding-top:14px;margin-top:34px}
/* the card sheet */
.sh{position:fixed;inset:0;z-index:20;display:none;background:rgba(20,22,60,.38)}
.sh.on{display:block}
.sh .pn{position:absolute;left:0;right:0;bottom:0;max-height:86vh;overflow:auto;background:#fff;border-radius:18px 18px 0 0;padding:18px 20px 26px;box-shadow:0 -6px 30px rgba(20,22,60,.25)}
@media(min-width:760px){.sh .pn{left:50%;right:auto;bottom:auto;top:50%;transform:translate(-50%,-50%);width:560px;border-radius:18px;max-height:84vh}}
.sh h3{font-family:PF;font-size:24px;line-height:1.2;margin:0 40px 2px 0}
.sh .ot{font-size:14.5px;color:var(--soft);margin:0 0 8px}
.sh .wh{font-size:17.5px;margin:0 0 10px}
.sh dl{margin:0 0 6px;font-size:15.5px}.sh dt{font-weight:700;font-size:13px;color:var(--soft)}.sh dd{margin:0 0 8px}
.sh .snd{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
.sh .snd .play{white-space:normal;text-align:left;line-height:1.3;background:#fff;color:var(--navy);border:1.5px solid var(--navy)}.sh .snd .play[aria-pressed=true]{background:var(--navy);color:#fff}
.sh .src{font-size:12.5px;color:var(--soft);margin-top:10px}
.sh .x{position:absolute;top:10px;right:10px;width:44px;height:44px;border:0;background:none;font-size:26px;color:var(--navy);cursor:pointer}
.sh .nt{font-size:13px;color:var(--soft)}
@media(max-width:520px){h1{font-size:29px}main{padding:22px 16px 50px}header{padding:12px 16px;gap:12px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
@media print{header,.listen,.sh,.more,.play{display:none}body{background:#fff}.scr .rest{display:block!important}}
'''
LOGO = '<svg viewBox="0 0 40 24" width="34" height="20" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'

def hands_svg():
    W, n = 660, 22; kw = W / n; keys = ''.join(f'<rect x="{i*kw:.1f}" y="60" width="{kw-1:.1f}" height="70" rx="3" fill="#fff" stroke="#26296b" stroke-width="1"/>' for i in range(n))
    blk = ''.join(f'<rect x="{(i+1)*kw-kw*0.3:.1f}" y="60" width="{kw*0.6:.1f}" height="42" rx="2" fill="#26296b"/>' for i in range(n-1) if i % 7 not in (2, 6))
    return (f'<svg viewBox="0 0 {W} 150" role="img" aria-label="The left hand plays a low note, then crosses over the right hand to play a chord on top, while the right hand keeps running in the middle">'
            f'{keys}{blk}<text x="4" y="146" font-size="12" fill="#5f6190" font-family="Inter,system-ui,sans-serif">low</text><text x="{W-4}" y="146" text-anchor="end" font-size="12" fill="#5f6190" font-family="Inter,system-ui,sans-serif">high</text>'
            '<path id="arc" d="" fill="none" stroke="#e4572e" stroke-width="2" stroke-dasharray="5 5"/>'
            '<g id="rh"><circle r="13" fill="#e4572e"/><text y="5" text-anchor="middle" font-size="13" font-weight="700" fill="#fff" font-family="Inter,system-ui,sans-serif">R</text></g>'
            '<g id="lh"><circle r="13" fill="#26296b"/><text y="5" text-anchor="middle" font-size="13" font-weight="700" fill="#fff" font-family="Inter,system-ui,sans-serif">L</text></g></svg>')

def threefour_svg():
    # Bar 9 (Bote & Bock [1880] p. 128, checked on the scan, 16 Dec): each half-bar cut into twelve small steps. The right hand's
    # triplets: first half REST, C, A-flat (the rest is drawn as an empty dashed circle on step 1); second half G, F, B on 1, 5, 9.
    # The left hand's quavers: F C F A-flat | C A-flat F C on 1, 4, 7, 10 of each half.
    W = 660; x0, step, gap = 52, 24.5, 14
    def cx(i): return x0 + i * step + (gap if i >= 12 else 0) + (step - 3) / 2
    cells = ''.join(f'<rect class="cell" data-i="{i}" x="{cx(i)-(step-3)/2:.1f}" y="22" width="{step-3}" height="88" rx="4" fill="#fbfaf6" stroke="#e2e1ec"/>' for i in range(24))
    rh = '<circle class="rr" data-i="0" cx="%.1f" cy="45" r="10" fill="none" stroke="#e4572e" stroke-width="2" stroke-dasharray="3 3"/>' % cx(0)
    rh += ''.join(f'<circle class="rn" data-i="{i}" cx="{cx(i):.1f}" cy="45" r="10" fill="#fff" stroke="#e4572e" stroke-width="2.5"/>' for i in (4, 8, 12, 16, 20))
    lh = ''.join(f'<circle class="ln" data-i="{i}" cx="{cx(i):.1f}" cy="88" r="10" fill="#fff" stroke="#26296b" stroke-width="2.5"/>' for i in (0, 3, 6, 9, 12, 15, 18, 21))
    f = 'font-family="Inter,system-ui,sans-serif"'
    lab = (f'<text x="6" y="50" font-size="14" font-weight="700" fill="#e4572e" {f}>R 3</text>'
           f'<text x="6" y="93" font-size="14" font-weight="700" fill="#26296b" {f}>L 4</text>'
           f'<text x="{cx(0)-9:.1f}" y="14" font-size="12" fill="#5f6190" {f}>first half: R rests on step 1</text>'
           f'<text x="{cx(12)-9:.1f}" y="14" font-size="12" fill="#5f6190" {f}>second half: both on step 1</text>')
    return (f'<svg viewBox="0 0 {W} 125" role="img" aria-label="Bar 9 in two halves, each cut into twelve small steps. First half: the right hand rests on step 1 and plays on steps 5 and 9; the left hand plays on 1, 4, 7 and 10. Second half: the right hand plays on 1, 5 and 9; the left hand on 1, 4, 7 and 10.">{cells}{rh}{lh}{lab}</svg>')

MOVING = {
 'hands': ('The crossing hands, bars 9-13', hands_svg, 'The pattern, not the notes: the right hand keeps running in the middle; the left hand plays a low note, then crosses over it for a chord on top.'),
 'threefour': ('Three against four in bar 9', threefour_svg, 'Each half of bar 9 cut into twelve small steps. The left hand plays on steps 1, 4, 7 and 10. The right hand plays on 5 and 9 in the first half: it starts with a rest (the dashed circle). In the second half it plays on 1, 5 and 9, so the hands meet only on that step 1.'),
}

JS = open(os.path.join(HERE, 'page.js')).read()

def strip_html(p):
    out = []
    for start, n, lab, sub in p['strip']:
        ak = ' class="ak"' if lab == 'A' else ''
        out.append(f'<div{ak} style="flex:{n} 1 0"><small>{E(start)}</small><b>{E(lab)}</b><i>{E(sub)}</i></div>')
    rep = 'Numbers are bar numbers. ' + ' '.join(f'Bars {a+1}-{b} are played twice.' for a, b in p['strip_repeats'])
    return f'<div class="strip" aria-label="The plan, part by part">{"".join(out)}</div><p class="rep">{rep.strip()}</p>'

def score_data(p, S, pages_meta):
    nums = {k: i + 1 for i, k in enumerate(p['nums'])}
    spots = []
    for k, pg, box in S['spots']:
        if k not in nums: raise SystemExit(f'{p["slug"]}: spot {k} has no number')
        spots.append({'k': k, 'n': nums[k], 'p': pg, 'b': list(box)})
    secs = sec_positions(p, S)
    return {'pages': pages_meta, 'sys': [{'p': s['page'], 'y0': s['y0'], 'y1': s['y1'], 'xs': s['xs'], 'bars': s['bars']} for s in S['systems']],
            'spots': spots, 'secs': secs}

SRCN = [('WH', 'Piano Butler sheet “Words for how to play”'), ('SG', 'Piano Butler sheet “Signs”'), ('OR', 'Piano Butler sheet “Ornaments”'),
        ('KP', 'Piano Butler sheet “Kinds of pieces”'), ('FT', 'Piano Butler sheet “Form and texture”'), ('RW', 'Piano Butler sheet “Rhythm words”'),
        ('PE', 'Piano Butler sheet “The periods of music”'), ('EXP', 'Bach’s own table of ornaments, 1720'),
        ('BGA', 'the 1890 Bach-Gesellschaft score'), ('AMA', 'the 1878 Mozarts Werke score'), ('BB', 'the 1880 Bote & Bock score')]
def src_words(s):
    for a, b in SRCN: s = re.sub(r'\b' + a + r'\b', b, s)
    # no internal row code on a page (16 Dec): codes of SOURCES.md rows are dropped from the card's source line
    s = re.sub(r'\b[BMCP][0-9]+b? \(([^)]*)\)', r'\1', s)   # a row code with its source named: keep the name
    s = re.sub(r'(?:[;,]\s*)?\b[BMCP][0-9]+b?\b', '', s)
    s = s.replace('F8 SOURCES 1.2', 'Piano Butler sheet “The piano’s story”').replace('; period-styles SOURCES row 1', '').replace('; period-styles SOURCES 1', '')
    return s.strip(' ;,')

def card_data(p):
    keys = list(dict.fromkeys(p['nums'] + p['names'] + re.findall(r'\[([a-z0-9]+)\|', json.dumps(p, ensure_ascii=False))))
    out = {}
    for k in keys:
        c = dict(T[k]); c['k'] = k; c['src'] = src_words(c['src'])
        if k in p['nums']: c['n'] = p['nums'].index(k) + 1
        if k in p.get('peek', {}): c['peek'] = p['peek'][k]
        out[k] = c
    return out

def page(p, clips, pages_meta):
    slug = p['slug']; S = SCORES[slug]
    held = '<meta name="robots" content="noindex, nofollow">'
    secs = sum(c['s'] for c in clips)
    mins = max(1, round(secs / 60))
    parts = ''.join(f'<li><button type="button" data-i="{i}">{i+1}. {E(c["t"])} · {c["s"]//60}:{c["s"]%60:02d}</button></li>' for i, c in enumerate(clips))
    lights = {f'{a}.{b}': v for (a, b), v in LIGHTS.get(slug, {}).items()}
    cj = json.dumps([{'f': c['f'], 't': c['t'], 'l': c['l']} for c in clips], ensure_ascii=False).replace('</', '<\\/')
    sd = json.dumps(score_data(p, S, pages_meta), ensure_ascii=False)
    cd = json.dumps(card_data(p), ensure_ascii=False).replace('</', '<\\/')
    story = ''.join((f'<div class="bar"><span class="lb">True story</span>{mark(t[1:])}</div>' if t.startswith('!') else f'<p>{mark(t)}</p>') for t in p['story'])
    feats = ''.join(f'<li><b>{E(a)}</b>{mark(b)}</li>' for a, b in p['style'])
    tips = ''.join(f'<li><b>{E(a)}</b>{mark(b)}</li>' for a, b in p['piano'])
    plan_rows = ''.join(f'<tr><td class="bars"><button type="button" class="bm" data-b="{E(b.replace("upbeat", "0"))}">{E(b)}</button></td><td class="sec">{E(s)}</td><td><span class="s2">{E(s)}</span>{mark(w)}</td></tr>' for b, s, w in p['plan'])
    exs = ''
    for k, cap, bars in p['examples']:
        narrow = ' narrow' if k.endswith('ex2') else ''
        exs += (f'<figure class="ex{narrow}" data-ex="{k}"><div class="sc"><img src="media/{slug}/{k}.svg" alt="Music example: {E(cap)}" loading="lazy"></div>'
                f'<figcaption><button class="play" type="button" data-id="{k}" data-src="media/{slug}/{k}.mp3" aria-pressed="false">▶ Listen</button>'
                f'<span class="cap2">{E(cap)} <button type="button" class="bm" data-b="{bars}">See it on the score</button></span></figcaption></figure>')
    mov = ''.join(f'<figure class="mp" id="mv-{m}" style="margin:12px 0"><b>{E(MOVING[m][0])}</b>{MOVING[m][1]()}<p>{E(MOVING[m][2])}</p></figure>' for m in p['moving'])
    chips = ''.join(f'<button type="button" class="chip" data-t="{k}"><span class="n">{i+1}</span>{E(T[k]["name"])}</button>' for i, k in enumerate(p['nums']))
    names = ''.join(f'<button type="button" class="chip nn" data-t="{k}">{E(T[k]["name"])}</button>' for k in p['names'])
    qs = ''.join(f'<details><summary>{E(q)}</summary><ul>{"".join("<li>"+mark(x)+"</li>" for x in a)}</ul></details>' for q, a in p['questions'])
    rel = ''
    if p['related']:
        h, t, s = p['related']; rel = f'<h2>Listen next</h2><a class="rel box" href="{h}"><b>{E(t)}</b><span>{E(s)}</span></a>'
    period_word = {'Baroque': 'the Baroque', 'Classical': 'the Classical period', 'Romantic': 'the Romantic period'}[p['period']]
    pkey = {'Baroque': 'baroque', 'Classical': 'classical', 'Romantic': 'romantic'}[p['period']]
    n_pages = len(pages_meta)
    first = f'<div class="sx"><svg class="pg" data-p="0" viewBox="0 0 {pages_meta[0]["w"]} {pages_meta[0]["h"]}" role="img" aria-label="Page {p["pages_print"].split("-")[0]} of the score"></svg></div>'
    rest = ''.join(f'<div class="sx"><svg class="pg" data-p="{i}" viewBox="0 0 {pages_meta[i]["w"]} {pages_meta[i]["h"]}" role="img" aria-label="The next page of the score"></svg></div>' for i in range(1, n_pages))
    imsl = p['imslp']
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8">{held}<!-- HELD: not linked, not in the sitemap. --><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(p['title'])} | Piano Butler</title>
<meta name="description" content="{E(p['desc'])}"><link rel="canonical" href="https://thepianobutler.com/analysis/{slug}.html">
<meta property="og:title" content="{E(p['title'])}"><meta property="og:description" content="{E(p['desc'])}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<style>{CSS}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{gtag('event',n,p||{{}})}}catch(e){{}}}}</script>
</head><body data-piece="{slug}" data-base="media/{slug}/">
<header><a class="logo" href="/">{LOGO}Piano Butler</a><nav><a href="/">Find pieces</a><a href="/learn/index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>
<main>
<div class="kick">Piece analysis · <button type="button" class="tm" data-t="{pkey}">{E(p['period'])}</button></div>
<h1>{E(p['h1'])}</h1><p class="by">{E(p['by'])} ({E(p['dates'])})</p>
<p class="lead">{mark(p['lead'])}</p>

<section class="box listen" aria-label="Listen">
<button type="button" class="big" id="go" aria-pressed="false">▶ Listen ({secs//60}:{secs%60:02d})</button>
<p class="sm">The Butler and Clara talk you through the piece, in three short parts.</p>
<ol class="parts" id="parts">{parts}</ol>
<div class="cap" id="cap" aria-live="polite"><div class="who" id="who"></div><div class="txt" id="txt"></div><div class="pk" id="cpk"></div><div class="prog"><i></i></div></div>
</section>
<script type="application/json" id="clips">{cj}</script>

<h2 id="score">The score</h2>
<p class="how">From the {E(p['edition_short'])}, a public-domain scan. Small numbers are bar numbers; a circled number is a sign explained on this page: tap it.<span class="sw"> Swipe sideways to see the whole width.</span></p>
<div class="scr">{first}<div class="rest" hidden>{rest}</div>{f'<button type="button" class="more" id="more">Show the next {"page" if n_pages == 2 else f"{n_pages-1} pages"}</button>' if n_pages > 1 else ''}<div class="pgl">{E(p['edition'])}. IMSLP {imsl[0]}, {E(imsl[4])}.</div></div>
<div class="dl"><a href="media/{slug}/score-{slug}.pdf" data-dl="score">Download the score (PDF)</a><a href="media/{slug}/score-{slug}-notes.pdf" data-dl="notes">Download it with our numbers (PDF)</a></div>

<h2 id="who">Who, when and why</h2>
{story}

<h2 id="style">The period: <button type="button" class="tm" data-t="{pkey}">{E(period_word)}</button></h2>
<ul class="lst">{feats}</ul>

<h2 id="plan">The plan</h2>
<p>{mark(p['plan_intro'])}</p>
{strip_html(p)}
<table class="plan"><thead><tr><th>Bars</th><th>Part</th><th>What happens</th></tr></thead><tbody>{plan_rows}</tbody></table>
<details><summary>Hear it: {"examples" if len(p['examples']) > 1 else "an example"}{" and a moving picture" if p['moving'] else ""}</summary>{exs}{mov}</details>

<h2 id="piano">At the piano</h2>
<ul class="lst">{tips}</ul>

<h2 id="terms">Every term and sign</h2>
<p class="how">Tap a word for its card. A number matches a circle on the score; a few words show their bars instead.</p>
<div class="chips">{chips}</div>
<details><summary>Other signs on the score, names and words</summary><div class="chips">{names}</div></details>

<h2>Check yourself</h2>
<div class="qs">{qs}
<details><summary>Explain it in your own words</summary><p>Out loud, in about a minute, without reading:</p><ol><li>Who wrote it, when, where, and one true story about it.</li><li>The period, and two or three things you can hear that belong to it.</li><li>The plan: the parts and the bars where they begin.</li><li>How you play it, and why: touch, tempo, pedal, loud and soft, ornaments.</li><li>Every term and sign on your page, in plain words.</li></ol></details></div>
{rel}
<p class="note">The score: {E(p['edition'])}, from the scan {E(imsl[2])} at IMSLP ({E(imsl[3])}; copyright: {E(imsl[4])}), shown page by page; our numbers and bar numbers are drawn over it. Music examples engraved by Piano Butler from the same score. Facts are checked against the sources listed for this page; nothing is guessed.</p>
</main>
<div class="sh" id="sh" role="dialog" aria-modal="true" aria-labelledby="shh"><div class="pn"><button type="button" class="x" id="shx" aria-label="Close">×</button><div id="shc"></div></div></div>
<script type="application/json" id="score-data">{sd}</script>
<script type="application/json" id="cards">{cd}</script>
<script type="application/json" id="lights">{json.dumps(lights)}</script>
<script>{JS}</script>
</body></html>
'''

# Pages rebuilt to the model (MODEL.md) have their own generator; this one leaves them alone.
MODEL_PAGES = {'mozart-rondo-sonata-c-major-k545'}
if __name__ == '__main__':
    meta = json.load(open(os.path.join(HERE, 'pages-meta.json')))
    for p in PIECES:
        if p['slug'] in MODEL_PAGES: print(p['slug'], 'skipped: built by model_page.py (MODEL.md)'); continue
        d = f'{SITE}/media/{p["slug"]}'; os.makedirs(d, exist_ok=True)
        if EXD != '-':
            for k, _, _ in p['examples']: shutil.copy(f'{EXD}/{k}.svg', f'{d}/{k}.svg')
        clips = json.load(open(f'{d}/clips.json'))
        open(f'{SITE}/{p["slug"]}.html', 'w').write(page(p, clips, meta[p['slug']]))
        print(p['slug'], 'ok')
