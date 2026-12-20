#!/usr/bin/env python3
"""Hot Cross Buns: the beginner piece analysis page (HELD: noindex, nofollow, no link, no sitemap line).

claude/decision-beginner-analysis-2026-12-16.md: the Mozart model's frame (whole -> pieces -> whole; practice by
line) made for beginners: same / different by colour, the beat (ta, ti-ti, ta-a), steps on a staircase, finger
numbers on a keyboard, the five-finger position; practice one line at a time: say and clap -> fingers -> play
slowly -> three in a row, then a star; one line for parents. Our own engraving (engrave_hcb.py) and sound.

Usage: python3 make_hcb_page.py <engraving dir> <site root>   -> <site>/analysis/hot-cross-buns.html
"""
import html, json, os, re, sys
OP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'onepage')   # the beat square shared with every piece page (19 Dec)

ENG, SITE = sys.argv[1], sys.argv[2]
SLUG = 'hot-cross-buns'
notes = json.load(open(os.path.join(ENG, 'notes.json')))


def svg(name, prefix):
    s = open(os.path.join(ENG, name + '.svg')).read()
    s = re.sub(r'<g id="n(\d+)" class="nh">', r'<g class="nh" data-n="\1">', s)
    s = re.sub(r'\swidth="[^"]+"\sheight="[^"]+"', ' class="eng" role="img" aria-label="%s"' % prefix, s, count=1)
    s = s.replace('font-family="serif"', 'font-family="Inter, system-ui, sans-serif"')
    assert 'id="n' not in s
    return s


LINES = [svg('line%d' % i, 'Line %d on the staff' % i) for i in range(1, 5)]
# the beat box (19 Dec 14:52): where beats 1 to 4 stand on each line, from the noteheads; each line is a frame for the box
EDGES = []
for i, l in enumerate(LINES):
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', l)[1].split()]
    hx = {int(m[1]): float(m[2]) for m in re.finditer(r'data-n="(\d+)">\s*<g transform="translate\(([-\d.]+),', l)}
    co = sorted((n[0] - 4 * i, hx[n[4]], hx[n[4]] + 1.3) for n in notes if 4 * i <= n[0] < 4 * i + 4); assert all(c[0] * 2 % 1 == 0 for c in co) and len(co) == len(hx)
    # the words (19 Dec evening): an edge stands in the gap between two words, so it never cuts one. LilyPond centres a word under its notehead, so a word
    # reaches as far right of the note as left of it, whatever font the reader's device has. The last edge stands before the bar line.
    wx = sorted(float(m[1]) for m in re.finditer(r'translate\(([-\d.]+), [-\d.]+\)">\s*<text[^>]*>\s*<tspan>\w', l)); assert len(wx) == len(co)
    co = [(c[0], min(x, c[1]), max(c[1] + c[2] - x, c[2])) for c, x in zip(co, wx)]
    tall = [float(m[1]) for m in re.finditer(r'translate\(([-\d.]+), [-\d.]+\)">\s*<rect x="0.0000" y="-2.0000" width="[\d.]+" height="4.0000"', l)]
    end = min(x for x in tall if x > co[-1][2]) - .3
    es = []
    for q in range(4):
        k = [j for j, c in enumerate(co) if c[0] == q]
        if not k: es.append(max(es[-1] + (end - es[-1]) / 2, co[-1][2] + .3)); continue   # beat 4 of the minim: no note, after its word
        j = k[0]; es.append((co[j - 1][2] + co[j][1]) / 2 if j else co[0][1] - .75)
        if j: assert co[j][1] - co[j - 1][2] > .9, (i, q, co)
    es.append(end); assert all(b > a + 2 for a, b in zip(es, es[1:])), es
    EDGES.append([round(100 * (x - vb[0]) / vb[2], 2) for x in es])
FR = ['<div class="fr" data-l="%d">%s</div>' % (i, l) for i, l in enumerate(LINES)]
# The whole song = the four line engravings stacked (each line one bar, as the page names them).
VW = [float(re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+)', l).group(1)) for l in LINES]
WHOLE = ''.join('<div class="wl wl%d"><span class="wn">%d</span><div class="wlb" style="width:%.1f%%">%s</div></div>' % (i + 1, i + 1, 100 * VW[i] / max(VW), l) for i, l in enumerate(FR))

LINE_TXT = [
    dict(t='Going down', same='a',
         words=['Three notes, going down: E, D, C.',
                'Each note is a <b class="w" data-t="step">step</b>: the very next key down.',
                'On the staff, each note sits one place lower.',
                'The last note is a <b class="w" data-t="minim">minim</b>. Hold it for two beats.']),
    dict(t='The same again', same='a',
         words=['Line 2 is the same as line 1.',
                'Same notes, same fingers, same rhythm.',
                'Learn line 1, and you can already play line 2.']),
    dict(t='Something different', same='b',
         words=['Now the tune stays on one key, then moves.',
                'Four quick notes on C, then four on D.',
                'Two <b class="w" data-t="quavers">quavers</b> fit in one beat. Say <i>ti-ti</i>.',
                'From C to D is one step up.']),
    dict(t='The same as line 1', same='a',
         words=['Line 1 comes back: E, D, C.',
                'The song ends on C, with your thumb.',
                'Lines 1, 2 and 4 are the same. Learn one, and you know three.']),
]

KNOW = [
    'Only three notes: <b>E, D and C</b>.',
    'Lines 1, 2 and 4 go <b>down</b>: E, D, C. Each note is the next key.',
    'Lines <b>1, 2 and 4</b> are the same.',
    'Line <b>3</b> is different: quick notes on C, then on D.',
    'Every line has <b>four beats</b>. Count 1 2 3 4.',
]

TERMS = [
    ('beat', 'Beat', 'The steady pulse you can clap or tap your foot to.', 'Every line has four beats. The clicks are the beat.', 'clap'),
    ('bar', 'Bar', 'A small box of music between two bar lines (the lines that go up and down). Here each bar holds four beats.', 'Each line of this song is one bar.', None),
    ('time', 'Time signature 4/4', 'The two numbers at the start. The top 4 means four beats in every bar.', 'At the start of each line here.', None),
    ('crotchet', 'Crotchet', 'A note one beat long. Say <i>ta</i>.', '“Hot”, “cross” in lines 1, 2 and 4.', 'l1'),
    ('quavers', 'Quavers', 'Two quick notes in one beat, joined by a line (a beam). Say <i>ti-ti</i>.', 'All of line 3.', 'l3'),
    ('minim', 'Minim', 'A note two beats long. It is white inside, with a stem. Say <i>ta-a</i> and hold it.', '“buns!” at the end of lines 1, 2 and 4.', 'l1'),
    ('step', 'Step', 'From one key to the very next key. On the staff: from a line to the next space, or a space to the next line.', 'E to D and D to C (down); C to D in line 3 (up).', 'l1'),
    ('fingers', 'Finger numbers', 'Your thumb is 1, the pointer 2, the middle finger 3, then 4, and 5 for the little finger.', 'Thumb on C, 2 on D, 3 on E.', None),
    ('position', 'Five-finger position', 'One finger on each of five white keys next to each other. Here: thumb on middle C, then D, E, F, G.', 'This song uses only fingers 1, 2 and 3.', None),
]

D = dict(notes=notes, edges=EDGES, tempo=92, slow=0.6, lines=[[0, 4], [4, 8], [8, 12], [12, 16]], same=[l['same'] for l in LINE_TXT])

esc = html.escape


def chips(ts):
    return ''.join('<button class="chip" data-t="%s">%s</button>' % (k, esc(n)) for k, n in ts)


def map_html(cls):
    out = ['<div class="map %s" id="map" role="group" aria-label="The whole song, line by line">' % cls]
    for i, l in enumerate(LINE_TXT):
        out.append('<button class="box %s" data-line="%d" aria-label="Play line %d"><span class="bn">%d</span>'
                   '<span class="bs">%s</span></button>' % (l['same'], i, i + 1, i + 1, 'E D C' if l['same'] == 'a' else 'C · D'))
    out.append('</div>')
    return ''.join(out)


def counts(bi):
    s, e = D['lines'][bi]
    cells = []
    for n in notes:
        if s <= n[0] < e:
            cells.append('<span class="ct" data-n="%d" style="flex:%s"><b>%s</b><i>%s</i></span>' % (n[4], n[1], esc(n[7]), esc(n[8])))
    return '<div class="counts" aria-label="Count and say">%s</div>' % ''.join(cells)


line_secs = []
for i, l in enumerate(LINE_TXT):
    fing = ' '.join(str(n[5]) for n in notes if D['lines'][i][0] <= n[0] < D['lines'][i][1])
    line_secs.append('''
<section class="piece" id="line{n}" data-line="{i}">
 <h3 class="band"><span class="pn {same}">{n}</span> Line {n}: {t}</h3>
 <div class="score">{svg}</div>
 {counts}
 <div class="row"><button class="btn play" data-line="{i}">▶ Listen</button><button class="btn ghost slow" data-line="{i}" data-my="">Slow</button>
  <a class="back" href="#rhythm">↑ Rhythm: how to count it</a></div>
 <div class="stairs" data-line="{i}" aria-label="The notes as steps: high is high, long is long"></div>
 <p class="legend">The notes as steps: a high note sits high, a long note is long.</p>
 <div class="words">{words}</div>
 <p class="fing">Fingers: <b>{fing}</b></p>
</section>'''.format(n=i + 1, i=i, t=esc(l['t']), same=l['same'], svg=FR[i], counts=counts(i),
                     words=''.join('<p>%s</p>' % w for w in l['words']), fing=fing))

cards = ''.join('''<div class="card" id="t-{k}"><h4>{n}</h4><p>{p}</p><p class="where"><b>In this piece:</b> {w}</p>{h}</div>'''
                .format(k=k, n=esc(n), p=p, w=esc(w) if '<' not in w else w,
                        h=('<button class="btn ghost hear" data-hear="%s">▶ Hear it in the piece</button>' % hear) if hear else '')
                for k, n, p, w, hear in TERMS)

TITLE = 'Hot Cross Buns: the song piece by piece, with score, sound and fingers'
DESC = 'Hot Cross Buns for beginners: three notes, four lines, each one played and lit as you listen, counted and clapped, then practised one line at a time.'

page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Piano Butler</title>
<meta name="description" content="{desc}"><link rel="canonical" href="https://thepianobutler.com/analysis/{slug}.html">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{p=p||{{}};p.page='{slug}';p.held=true;gtag('event',n,p)}}catch(e){{}}}}</script>
<style>
@font-face{{font-family:PF;src:url(../learn/pf.woff2) format('woff2');font-weight:700}}
:root{{--mp:18px;--navy:#26296b;--coral:#e4572e;--bg:#fbfaf6;--line:#e2e1ec;--soft:#5f6190;--tint:#fff4ef;--green:#2e7d4f}}
*{{box-sizing:border-box;min-width:0}}html{{-webkit-text-size-adjust:100%;scroll-padding-top:16px}}
body{{margin:0;background:var(--bg);color:var(--navy);font:17px/1.6 Inter,system-ui,sans-serif;overflow-x:clip}}
main{{max-width:760px;margin:0 auto;padding:22px 18px 60px}}
.kick{{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin:0}}
h1{{font:700 40px/1.1 PF,Georgia,serif;margin:6px 0 8px}}h2{{font:700 26px/1.2 PF,Georgia,serif;margin:44px 0 10px}}
h3{{font-size:19px;margin:0 0 8px;display:flex;align-items:center;gap:10px}}h4{{margin:0 0 4px;font-size:17px}}
.lead{{font-size:18px;margin:0 0 14px}}p{{margin:0 0 8px}}
.btn{{font:600 16px Inter,system-ui,sans-serif;background:var(--navy);color:#fff;border:0;border-radius:10px;padding:10px 16px;min-height:44px;cursor:pointer}}
.btn.ghost{{background:#fff;color:var(--navy);border:1.5px solid var(--navy)}}.btn.on{{background:var(--coral);border-color:var(--coral);color:#fff}}
.row{{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0}}.back{{font-size:14px;color:var(--soft)}}
.map{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:10px 0}}
.box{{display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:64px;border-radius:10px;text-decoration:none;color:#fff;padding:6px;text-align:center;transition:transform .15s}}
.box.a{{background:var(--navy)}}.box.b{{background:var(--coral)}}.box .bn{{font:700 22px PF,Georgia,serif}}.box .bs{{font-size:13px;line-height:1.2;opacity:.95}}
.box.lit{{transform:scale(1.07);box-shadow:0 0 0 3px #fff,0 0 0 6px var(--coral)}}
.box{{border:0;cursor:pointer;font-family:inherit}}.fr{{position:relative;width:100%}}#rd{{color:var(--navy);font-weight:600}}.legend{{font-size:14px;color:var(--soft)}}.sw{{display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:-1px;margin-right:4px}}
.score{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;overflow-x:auto}}
svg.eng{{display:block;width:100%;height:auto;color:var(--navy)}}.wl{{display:flex;align-items:center;gap:6px}}.wl+.wl{{margin-top:14px;padding-top:10px;border-top:1px dashed var(--line)}}.wn{{font:700 14px PF,Georgia,serif;color:var(--soft);width:14px;flex:none}}.wl{{max-width:440px;margin:0 auto}}.wlb svg.eng{{max-width:none;overflow:visible}}.wlb{{padding-bottom:4px}}.rhy,#pscore{{padding-bottom:26px;overflow:visible}}svg.eng{{overflow:visible}}.piece .fr{{max-width:368px}}.rhy .fr,#pscore .fr{{max-width:440px}}.piece#line3 .fr{{max-width:440px}}
.nh path,.nh polygon{{transition:fill .08s}}.nh.lit path,.nh.lit polygon{{fill:var(--coral);stroke:var(--coral)}}
.know{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px 6px 40px;margin:0}}.know li{{margin:0 0 8px}}
.vals{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:10px 0}}.val{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px;text-align:center}}
.val svg{{width:64px;height:56px;display:block;margin:0 auto 4px}}.val b{{display:block;font-size:20px}}.val span{{font-size:14px;color:var(--soft)}}
.counts{{display:flex;gap:4px;margin:8px 0 0;max-width:460px}}.ct{{background:#fff;border:1px solid var(--line);border-radius:8px;text-align:center;padding:3px 0;line-height:1.2;transition:background .08s}}.ct.lit{{background:#fbd9cf;border-color:var(--coral)}}
.ct b{{display:block;font-size:15px}}.ct i{{display:block;font-size:14px;color:var(--soft);font-style:normal}}
.piece{{border-top:1px solid var(--line);padding:24px 0 8px}}.pn{{display:inline-flex;width:34px;height:34px;border-radius:8px;color:#fff;align-items:center;justify-content:center;font:700 18px PF,Georgia,serif}}
.pn.a{{background:var(--navy)}}.pn.b{{background:var(--coral)}}
.stairs{{margin:10px 0;max-width:460px}}.stairs svg{{display:block;width:100%;height:auto}}.stairs rect.st{{fill:#d9daea;transition:fill .08s}}.stairs rect.st.lit{{fill:var(--coral)}}
.stairs text{{font:700 15px Inter,system-ui,sans-serif;fill:var(--navy)}}
.fing{{color:var(--soft)}}.fing b{{color:var(--navy);letter-spacing:.1em}}
.w{{border-bottom:2px dotted var(--coral);cursor:pointer;font-weight:600}}
.kb{{position:relative;height:150px;max-width:420px;margin:12px 0;user-select:none;-webkit-user-select:none;touch-action:manipulation}}
.wk{{position:absolute;top:22px;bottom:0;background:#fff;border:1.5px solid var(--navy);border-radius:0 0 8px 8px;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;padding-bottom:6px;font-weight:700;cursor:pointer}}
.bk{{position:absolute;top:22px;height:72px;background:var(--navy);border-radius:0 0 5px 5px;z-index:2}}
.fn{{position:absolute;top:0;width:24px;margin-left:-12px;text-align:center;font-weight:700;font-size:15px}}.fn.use{{color:var(--coral)}}.fn.no{{color:#b9bad2}}
.wk.lit{{background:var(--coral);color:#fff;border-color:var(--coral)}}.kb:not(.hearing) .wk.next{{box-shadow:inset 0 -6px 0 var(--coral);background:var(--tint)}}.wk.good{{background:#e3f1e8}}
.ptabs{{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:8px 0}}.ptab{{padding:10px 4px}}.ptab.on{{background:var(--navy);border-color:var(--navy);color:#fff}}
.step{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px 4px;margin:10px 0}}.step .msg:empty{{display:none}}.step h4 span{{color:var(--coral)}}
.dots{{display:flex;gap:10px;margin:6px 0}}.dot{{width:44px;height:44px;border-radius:50%;border:2px solid var(--navy);background:#fff;font-size:20px;cursor:pointer}}.dot.done{{background:var(--green);border-color:var(--green);color:#fff}}
.star{{font-size:28px;color:var(--coral)}}.msg{{min-height:1.6em;font-weight:600}}.msg.ok{{color:var(--green)}}
.whatbar{{border-left:4px solid var(--coral);padding:4px 0 4px 12px;margin:12px 0;font-weight:600}}
.parent{{background:var(--tint);border-radius:12px;padding:12px 16px;margin:14px 0}}
.cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}}.card{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px}}.card.flash{{box-shadow:0 0 0 3px var(--coral)}}
.card .where{{font-size:14px;color:var(--soft)}}.chip{{font:600 14px Inter,system-ui,sans-serif;background:#fff;border:1.5px solid var(--line);border-radius:99px;padding:6px 12px;margin:0 6px 6px 0;color:var(--navy);cursor:pointer}}
details.q{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:8px 0}}details.q summary{{cursor:pointer;font-weight:600}}
.src{{font-size:14px;color:var(--soft);margin-top:40px;border-top:1px solid var(--line);padding-top:14px}}.src li{{margin:0 0 6px}}
@media (max-width:480px){{h1{{font-size:32px}}h2{{font-size:23px}}.box{{min-height:58px}}.box .bs{{font-size:12px}}.val svg{{width:52px;height:46px}}.val b{{font-size:17px}}}}
#sheet{{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);width:min(440px,calc(100vw - 24px));background:#fff;border:2px solid var(--coral);border-radius:14px;padding:14px 60px 14px 16px;box-shadow:0 8px 30px rgba(38,41,107,.25);z-index:20}}#sheet[hidden]{{display:none}}#sheetX{{position:absolute;right:8px;top:8px;min-width:44px;padding:6px}}
.tgs{{display:flex;gap:5px;margin:10px 0}}.tgs button{{flex:0 1 auto;font:600 14px Inter,system-ui,sans-serif;background:#fff;color:var(--navy);border:1.5px solid var(--navy);border-radius:999px;min-height:40px;padding:0 12px;cursor:pointer}}.tgs button.sel{{background:var(--navy);color:#fff}}{beatcss}
/* the box clears the finger numbers above and the words below */.bbx{{top:-8px;bottom:-7px}}.bbx.one{{border-width:3px}}.bbx b{{bottom:-25px}}.rhy,#pscore{{padding-bottom:38px}}.score{{padding-top:14px}}.wl+.wl{{margin-top:18px;padding-top:14px}}</style></head><body><main>
<p class="kick">Piece analysis · for beginners</p>
<h1>Hot Cross Buns</h1>
<p class="lead">A very old song with only three notes. Long ago, street sellers sang it to sell hot cross buns.</p>
<h2 class="band" id="top">The whole song</h2>
<p>This is the whole song: four lines. We’ll go through it line by line, then put it back together.</p>
{map_top}
<p class="legend"><span class="sw" style="background:var(--navy)"></span>same tune <span class="sw" style="background:var(--coral);margin-left:10px"></span>a different tune. Tap a box: that line plays here. <a id="rd" href="#line1" hidden>Read about line 1 ↓</a></p>
<div class="score whole" id="wholeTop">{whole}</div>
<h2 class="band co" id="listen">Listen</h2>
<div class="row"><button class="btn play" data-line="all" id="listenFirst">▶ Listen first</button><button class="btn ghost slow" data-line="all" data-my="">Slow</button></div>
<p class="legend">The orange box on the score stands on the beat: 1, 2, 3, 4. The first beat is stronger. Listen, and tap your knee with it. Then sing along with the words.</p>

<h2 class="band" id="know">Know your piece</h2>
<ol class="know">{know}</ol>

<h2 class="band co" id="rhythm">Rhythm: how to count it</h2>
<p><b class="w" data-t="time">4/4</b> at the start means four <b class="w" data-t="beat">beats</b> in every <b class="w" data-t="bar">bar</b>. Each line of this song is one bar.</p>
<div class="vals">
 <div class="val"><svg viewBox="0 0 40 50" aria-hidden="true"><ellipse cx="16" cy="40" rx="8" ry="5.6" transform="rotate(-20 16 40)" fill="currentColor"/><rect x="22.4" y="6" width="2" height="33" fill="currentColor"/></svg><b>ta</b><span>crotchet · 1 beat</span></div>
 <div class="val"><svg viewBox="0 0 56 50" aria-hidden="true"><ellipse cx="12" cy="40" rx="7.5" ry="5.3" transform="rotate(-20 12 40)" fill="currentColor"/><ellipse cx="40" cy="40" rx="7.5" ry="5.3" transform="rotate(-20 40 40)" fill="currentColor"/><rect x="18" y="6" width="2" height="33" fill="currentColor"/><rect x="46" y="6" width="2" height="33" fill="currentColor"/><rect x="18" y="6" width="30" height="5" fill="currentColor"/></svg><b>ti-ti</b><span>two quavers · 1 beat</span></div>
 <div class="val"><svg viewBox="0 0 40 50" aria-hidden="true"><ellipse cx="16" cy="40" rx="7.6" ry="5.2" transform="rotate(-20 16 40)" fill="none" stroke="currentColor" stroke-width="2.4"/><rect x="22.4" y="6" width="2" height="33" fill="currentColor"/></svg><b>ta-a</b><span>minim · 2 beats</span></div>
</div>
<p>Count <b>1 2 3 4</b> in every bar. In line 3, two quick notes share each beat: count <b>1 + 2 + 3 + 4 +</b> (say “1 and 2 and …”).</p>
<div class="score rhy words-on">{l1}</div>{c1}
<div class="score rhy words-on" style="margin-top:12px">{l3}</div>{c3}
<div class="row"><button class="btn play clap" data-line="0" id="clapAll">▶ Clap line 1</button><button class="btn play clap" data-line="2" id="clap3">▶ Clap line 3</button></div><div class="tempo"></div>
<p class="legend">First four clicks to get ready, then a soft click on every beat. Clap on each note and say its word: ta, ti-ti, ta-a.</p>

<h2 class="band" id="lines">Line by line</h2>
{lines}

<h2 class="band" id="whole">What the whole song shows</h2>
<p class="whatbar">Same, same, different, same. Three lines are the same, so you only learn two different lines.</p>
<div class="row"><button class="btn play" data-line="all" id="playWhole">▶ Play the whole song</button></div>
<div class="score whole" id="wholeBot" hidden>{whole}</div>

<h2 class="band" id="practise">Practise it</h2>
<p>One line at a time. Pick a line.</p>
<div class="ptabs" role="tablist">{ptabs}</div>
<div id="pbox">
 <div class="score" id="pscore"></div>
 <div class="tgs" role="group" aria-label="Show and hear the beat"><button data-tg="beat">Beat</button><button data-tg="click">Click</button><button data-tg="words">Count</button><button data-tg="count">Count-in</button></div>
 <div class="tempo"></div>
 <p class="legend"><b>Beat</b>: an orange box on the score stands on the beat. <b>Click</b>: you hear it. <b>Count</b>: you see 1 2 3 4. <b>Speed</b>: − and + change it (hold to run); <b>Tap</b> sets it to the beat you tap. <b>Count-in</b>: four beats before you start.</p>
 <div class="step"><h4><span>1</span> Say and clap</h4><p>Clap each note and say its word with the clicks.</p><div class="row"><button class="btn play clap" id="pClap">▶ Clap along</button></div><div id="pcounts"></div></div>
 <div class="step"><h4><span>2</span> Find the fingers</h4><p>On the screen, tap the key that glows, in order. These are the keys your fingers 1, 2 and 3 play.</p>
  <div class="kb" id="kb"></div><div class="row"><button class="btn ghost" id="pFollow">Start again</button></div><p class="msg" id="kbmsg"></p></div>
 <div class="step"><h4><span>3</span> Play it slowly</h4><p>Play along on your piano. The keys light as they sound.</p><div class="row"><button class="btn play" id="pSlow" data-my="▶ ">▶ Slow</button><button class="btn ghost play" id="pNormal">▶ At speed</button></div></div>
 <div class="step"><h4><span>4</span> Three in a row</h4><p>Play the line on your piano. Tap a circle each time it is right. A mistake? Start the row again.</p>
  <div class="dots" id="dots"><button class="dot" aria-label="Right 1"></button><button class="dot" aria-label="Right 2"></button><button class="dot" aria-label="Right 3"></button></div>
  <div class="row"><button class="btn ghost" id="pReset">Start the row again</button></div><p class="msg" id="starmsg"></p></div>
</div>
<div class="parent"><b>For parents:</b> press <b>▶ Clap along</b> together, then let your child play one line slowly. Three right in a row earns that line’s star (kept on this device).</div>

<details class="q" id="words"><summary>Every word on this page</summary><div class="cards">{cards}</div></details>

<h2 class="band" id="check">Check yourself</h2>
<details class="q"><summary>How many different notes are in the song?</summary><p>Three: E, D and C.</p></details>
<details class="q"><summary>Which line is different?</summary><p>Line 3: quick notes on C, then on D.</p></details>
<details class="q"><summary>Which finger plays C?</summary><p>Finger 1, your thumb.</p></details>
<details class="q"><summary>How many beats does the last note get?</summary><p>Two. It is a minim: ta-a.</p></details>

<div class="src"><b>Sources</b><ul>
<li>The tune and words: traditional English, public domain. The tune is written here in C, with the words most often sung. Engraving (LilyPond) and sound (the site’s piano samples) are our own.</li>
<li>“Long ago, street sellers sang it”: I. and P. Opie, <i>The Oxford Dictionary of Nursery Rhymes</i>, no. 84: formerly a London street cry (mentioned in <i>Poor Robin’s Almanack</i> for 1733); the rhyme in print in <i>Christmas Box</i>, London, 1797. As listed in the Traditional Ballad Index, “Hot Cross Buns”.</li>
</ul><p>© 2026 Piano Butler. All rights reserved.</p></div>
</main>
<div id="nowbar" hidden><div class="mini"><i data-l="0" style="flex:1"></i><i data-l="1" style="flex:1"></i><i data-l="2" style="flex:1"></i><i data-l="3" style="flex:1"></i></div><p id="nowT"></p><button id="nowX">■ Stop</button></div><a id="upMap" href="#map" hidden>↑ Map</a>
<div id="sheet" role="dialog" aria-live="polite" aria-label="What this word means" hidden><button class="btn ghost" id="sheetX" aria-label="Close">✕</button><div id="sheetC"></div></div>
<script>var D={data};</script><script>{beatjs}</script>
<script>
(function(){{
var FILES=[];['C','Ds','Fs','A'].forEach(function(l,i){{for(var o=1;o<=7;o++)FILES.push({{n:l+o,m:12*(o+1)+[0,3,6,9][i]}})}});
var ctx=null,out=null,bufs={{}},cur=null;
function near(m){{var b=FILES[0];FILES.forEach(function(f){{if(Math.abs(f.m-m)<Math.abs(b.m-m))b=f}});return b}}
function onset(b){{var d=b.getChannelData(0),sr=b.sampleRate,w=Math.round(sr*.02),h=Math.round(sr*.002),lim=Math.min(d.length,Math.round(sr*1.2)),env=[],i,j,e,mx=0;
 for(i=0;i+w<=lim;i+=h){{e=0;for(j=i;j<i+w;j+=2)e+=d[j]*d[j];e=Math.sqrt(e/(w/2));env.push(e);if(e>mx)mx=e}}
 if(!mx)return 0;for(i=0;i<env.length;i++)if(env[i]>=mx*.05)break;return i<=0?0:(i*h+w/2)/sr}}
function ensure(){{if(!ctx){{var C=window.AudioContext||window.webkitAudioContext;ctx=new C();out=ctx.createGain();out.gain.value=.9;out.connect(ctx.destination)}}if(ctx.state==='suspended')ctx.resume();return ctx}}
var HAVE={{'C2':1,'C3':1,'C4':1,'C5':1,'C6':1,'C7':1,'Ds2':1,'Ds3':1,'Ds4':1,'Ds5':1,'Ds6':1,'Fs2':1,'Fs3':1,'Fs4':1,'Fs5':1,'Fs6':1,'A1':1,'A2':1,'A3':1,'A4':1,'A5':1,'A6':1}};
FILES=FILES.filter(function(f){{return HAVE[f.n]}});
function load(ms){{var need={{}};ms.forEach(function(m){{var f=near(m);need[f.n]=f}});
 return Promise.all(Object.keys(need).map(function(n){{if(bufs[n])return bufs[n];
  return bufs[n]=fetch('../audio/piano/'+n+'.mp3').then(function(r){{return r.ok?r.arrayBuffer():Promise.reject()}})
   .then(function(ab){{return new Promise(function(res,rej){{ctx.decodeAudioData(ab,res,rej)}})}})
   .then(function(b){{return{{b:b,on:onset(b),m:need[n].m}}}}).catch(function(){{return null}})}}))}}
function voice(m,t,len,vel,nodes){{var f=near(m),x=bufs[f.n];Promise.resolve(x).then(function(x){{if(!x)return;
 var g=ctx.createGain(),v=.12+.5*vel;g.connect(out);g.gain.setValueAtTime(v,t);g.gain.setValueAtTime(v,t+len);g.gain.exponentialRampToValueAtTime(.0008,t+len+.22);
 var s=ctx.createBufferSource();s.buffer=x.b;s.playbackRate.value=Math.pow(2,(m-x.m)/12);s.connect(g);s.start(t,x.on);s.stop(t+len+.25);nodes.push(s)}})}}
function click(t,acc,nodes){{var o=ctx.createOscillator(),g=ctx.createGain();o.frequency.value=acc?1500:1100;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(acc?.16:.09,t+.004);g.gain.exponentialRampToValueAtTime(.0001,t+.05);o.connect(g);g.connect(out);o.start(t);o.stop(t+.06);nodes.push(o)}}
function lat(){{try{{return ctx.outputLatency||ctx.baseLatency||0}}catch(e){{return 0}}}}
function lit(sel,on){{document.querySelectorAll(sel).forEach(function(e){{e.classList.toggle('lit',on)}})}}
function clearLit(){{document.querySelectorAll('.lit').forEach(function(e){{e.classList.remove('lit')}})}}
/* the beat box on the score (onepage/beat.js): hosts = the scores that show it; x = beats of the song */
function box(hosts,x,s,late,tag,at){{var w=x<s,b=Math.floor(x+1e-6),li=Math.floor((w?s:b)/4),k=((b%4)+4)%4,half=Math.floor((x-b)*2+1e-6),q=w?s%4:k,E=D.edges[li],t=String(k+1)+(half&&li===2&&!w?'+':'');if(half&&li===2&&!w)t='+';
 hosts.forEach(function(h){{var f=h.querySelector('.fr[data-l="'+li+'"]');if(f)PBBox(h).at(f,E[q],E[q+1]-E[q],t,k===0,2*k+half,late,tag,at,w)}})}}
function H(q){{return[].slice.call(document.querySelectorAll(q))}}
function stopAll(){{PBBoxOff();KB.classList.remove('hearing');document.querySelectorAll('.box.sel').forEach(function(b){{b.classList.remove('sel')}});document.getElementById('nowbar').hidden=true;if(cur){{cur.nodes.forEach(function(n){{try{{n.stop()}}catch(e){{}}}});cancelAnimationFrame(cur.raf);var b=cur.btn;cur=null;if(b){{b.classList.remove('on');b.textContent=b.dataset.label}}clearLit()}}}}
window.pbStop=stopAll;window.pbCur=function(){{return cur}};
/* play beats [s,e) at rate; opts: clap (clicks and a bar of count-in), click, count, btn, host (the scores that carry the box), my (follows the reader's speed), on: go on without a count-in, onNote(i), onEnd */
function play(s,e,rate,opts){{stopAll();ensure();opts=opts||{{}};var spb=60/D.tempo/rate,nodes=[],me={{nodes:nodes,raf:0,btn:opts.btn,s:s,e:e,opts:opts}};cur=me;
 KB.classList.add('hearing');if(me.btn){{if(!me.btn.dataset.label)me.btn.dataset.label=me.btn.textContent;me.btn.classList.add('on');me.btn.textContent='■ Stop'}}
 var ns=D.notes.filter(function(n){{return n[0]>=s&&n[0]<e}});
 load(ns.map(function(n){{return n[2]}})).then(function(){{if(cur!==me)return;
  var ci=(opts.clap||opts.count)&&!opts.on?4:0,ck=opts.clap||opts.click,t0=ctx.currentTime+.12+ci*spb;
  for(var b=-ci;b<(ck?e-s:0);b++)click(t0+b*spb,b===-4||(b>=0&&(s+b)%4===0),nodes);
  ns.forEach(function(n){{voice(n[2],t0+(n[0]-s)*spb,n[1]*spb*.95,opts.clap?n[3]*.8:n[3],nodes)}});
  var end=t0+(e-s)*spb,curN=-1;
  function tick(){{if(cur!==me)return;var now=ctx.currentTime-lat(),x=(now-t0)/spb+s,k=-1;
   me.x=x;if(x>=s-ci&&x<e){{var c=Math.floor((x-s+ci)*2+1e-9),xc=s-ci+c/2,at=t0+(c/2-ci)*spb;box(opts.host||[],xc,s,now-at,(x<s?'in':'b')+Math.floor(xc/4),at)}}
   if(opts.whole&&x>=s){{var li=Math.min(3,Math.floor(x/4)),mp=document.querySelector('.map.top').getBoundingClientRect();document.getElementById('nowbar').hidden=mp.bottom>70&&mp.top<innerHeight-80;document.querySelectorAll('#nowbar .mini i').forEach(function(q,i){{q.classList.toggle('lit',i===li)}});document.getElementById('nowT').textContent='Line '+(li+1)+(li===2?': something different':li?': the same again':'')}}
   ns.forEach(function(n,j){{if(x>=n[0]&&x<n[0]+n[1]*.97)k=j}});
   if(k!==curN){{if(curN>=0)setN(ns[curN],false);curN=k;if(k>=0){{setN(ns[k],true);if(opts.onNote)opts.onNote(ns[k])}}}}
   if(now<end+.05)me.raf=requestAnimationFrame(tick);else{{stopAll();if(opts.onEnd)opts.onEnd()}}}}
  me.raf=requestAnimationFrame(tick)}})}}
function setN(n,on){{lit('[data-n="'+n[4]+'"]',on);if(on)H('.box').forEach(function(b){{b.classList.toggle('lit',+b.dataset.line===n[9]-1)}});lit('.kb [data-m="'+n[2]+'"]',on)}}
var TP=PBTempo({{key:'hot-cross-buns',full:D.tempo,slow:Math.round(D.tempo*D.slow),min:30,max:Math.round(D.tempo*1.2),change:function(v){{var c=cur;if(c&&c.opts.my){{var o=Object.assign({{}},c.opts),f=c.s;if(c.x!=null&&c.x>=c.s){{f=Math.floor(c.x);o.on=true}}play(f,c.e,my(),o)}}pbEv('hcb_tempo',{{bpm:v}})}}}});
function my(){{return TP.get()/D.tempo}}
function seg(line){{return line==='all'?[0,16]:D.lines[+line]}}
document.querySelectorAll('button.play[data-line],button.slow[data-line]').forEach(function(b){{b.addEventListener('click',function(){{
 if(cur&&cur.btn===b){{stopAll();return}}var sg=seg(b.dataset.line),isSlow=b.classList.contains('slow'),clap=b.classList.contains('clap');
 var bot=b.id==='playWhole';if(bot)document.getElementById('wholeBot').hidden=false;
 play(sg[0],sg[1],isSlow||clap?my():1,{{btn:b,clap:clap,my:isSlow||clap,whole:b.dataset.line==='all',host:H(clap?'.rhy':bot?'#wholeBot':b.dataset.line==='all'?'#wholeTop':'#line'+(+b.dataset.line+1)+' .score')}});pbEv(clap?'hcb_clap':'hcb_listen',{{line:b.dataset.line,slow:isSlow}})}})}});
/* the map plays in place (her 19 Dec 14:55): a tap on a box plays that line on the score under the map; the page does not move */
H('.map.top .box').forEach(function(b){{b.addEventListener('click',function(){{var on=b.classList.contains('sel'),i=+b.dataset.line,r=document.getElementById('rd');stopAll();r.hidden=false;r.href='#line'+(i+1);r.textContent='Read about line '+(i+1)+' ↓';if(on)return;
 play(D.lines[i][0],D.lines[i][1],1,{{btn:document.getElementById('listenFirst'),host:H('#wholeTop')}});b.classList.add('sel');pbEv('hcb_listen',{{line:i,map:true}})}})}});
/* stairs: one block per note, height by pitch, width by length */
document.querySelectorAll('.stairs').forEach(function(el){{var sg=D.lines[+el.dataset.line],W=460,H=120,bw=W/4,ns=D.notes.filter(function(n){{return n[0]>=sg[0]&&n[0]<sg[1]}});
 var lv={{60:0,62:1,64:2}},nm={{60:'C',62:'D',64:'E'}},s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="The notes as steps">';
 [0,1,2].forEach(function(l){{s+='<line x1="0" x2="'+W+'" y1="'+(H-8-l*36)+'" y2="'+(H-8-l*36)+'" stroke="#e2e1ec"/>'}});
 ns.forEach(function(n){{var x=(n[0]-sg[0])*bw+2,w=n[1]*bw-4,l=lv[n[2]],y=H-8-(l+1)*36+4;s+='<rect class="st" data-n="'+n[4]+'" x="'+x+'" y="'+y+'" width="'+w+'" height="32" rx="5"/><text x="'+(x+w/2)+'" y="'+(y+21)+'" text-anchor="middle">'+nm[n[2]]+'</text>'}});
 el.innerHTML=s+'</svg>'}});
/* term cards */
var SH=document.getElementById('sheet');function shut(){{if(cur&&SH.contains(cur.btn))stopAll();SH.hidden=true}}
function openCard(k){{var c=document.getElementById('t-'+k);if(!c)return;var C=document.getElementById('sheetC');C.innerHTML=c.innerHTML;SH.hidden=false;var h=C.querySelector('.hear');if(h)hearB(h);pbEv('hcb_term',{{term:k}})}}
document.getElementById('sheetX').addEventListener('click',shut);document.getElementById('nowX').addEventListener('click',stopAll);document.addEventListener('keydown',function(e){{if(e.key==='Escape')shut()}});
document.addEventListener('click',function(e){{if(!SH.hidden&&!SH.contains(e.target)&&!(e.target.closest&&e.target.closest('[data-t]')))shut()}});
document.querySelectorAll('.w[data-t],.chip[data-t]').forEach(function(e){{e.addEventListener('click',function(){{openCard(e.dataset.t)}})}});
function hearB(b){{delete b.dataset.label;b.addEventListener('click',function(){{if(cur&&cur.btn===b){{stopAll();return}}var h=b.dataset.hear,sg=(h==='all'||h==='clap')?[0,16]:D.lines[+h.slice(1)-1];play(sg[0],sg[1],h==='clap'?my():1,{{btn:b,clap:h==='clap',my:h==='clap'}})}})}}
document.querySelectorAll('.card .hear').forEach(hearB);
/* keyboard C4..B4 with finger numbers */
var KB=document.getElementById('kb');(function(){{var wm=[60,62,64,65,67,69,71],wn=['C','D','E','F','G','A','B'],bm=[[61,1],[63,2],[66,4],[68,5],[70,6]],ww=100/7,h='';
 var fin={{60:1,62:2,64:3,65:4,67:5}};
 wm.forEach(function(m,i){{h+='<div class="wk" data-m="'+m+'" style="left:'+(i*ww)+'%;width:'+ww+'%">'+wn[i]+'</div>';if(fin[m])h+='<div class="fn '+(m<=64?'use':'no')+'" style="left:'+((i+.5)*ww)+'%">'+fin[m]+'</div>'}});
 bm.forEach(function(b){{h+='<div class="bk" style="left:'+(b[1]*ww-ww*.3)+'%;width:'+(ww*.6)+'%"></div>'}});KB.innerHTML=h}})();
/* practice */
var PL=0,want=[],pos=0,STAR={{}};try{{STAR=JSON.parse(localStorage.getItem('pb_hcb_stars')||'{{}}')}}catch(e){{STAR={{}}}}
function saveStar(){{try{{localStorage.setItem('pb_hcb_stars',JSON.stringify(STAR))}}catch(e){{}}}}
var LS=[{lsvgs}],LC=[{lcounts}];
function tabs(){{document.querySelectorAll('.ptab').forEach(function(t){{var i=+t.dataset.p;t.classList.toggle('on',i===PL);t.setAttribute('aria-selected',i===PL);t.textContent='Line '+(i+1)+(STAR[i]?' ★':'')}})}}
function follow(){{var sg=D.lines[PL];want=D.notes.filter(function(n){{return n[0]>=sg[0]&&n[0]<sg[1]}});pos=0;mark();document.getElementById('kbmsg').textContent='';document.getElementById('kbmsg').className='msg'}}
function mark(){{KB.querySelectorAll('.wk').forEach(function(k){{k.classList.remove('next','good')}});if(pos<want.length){{var k=KB.querySelector('.wk[data-m="'+want[pos][2]+'"]');if(k)k.classList.add('next')}}}}
var row=0;function dots(){{document.querySelectorAll('#dots .dot').forEach(function(d,i){{d.classList.toggle('done',i<row);d.textContent=i<row?'✓':''}});
 var m=document.getElementById('starmsg');if(STAR[PL]){{m.innerHTML='<span class="star">★</span> Line '+(PL+1)+': star earned!';m.className='msg ok'}}else{{m.textContent='';m.className='msg'}}}}
function pick(i){{stopAll();PL=i;row=0;document.getElementById('pscore').innerHTML=LS[i];document.getElementById('pcounts').innerHTML=LC[i];tabs();follow();dots()}}
document.querySelectorAll('.ptab').forEach(function(t){{t.addEventListener('click',function(){{pick(+t.dataset.p)}})}});
var TG={{beat:1,click:1,words:1,count:1}};try{{var sv=JSON.parse(localStorage.getItem('pb_hcb_switches')||'null');if(sv)TG=Object.assign(TG,sv)}}catch(e){{}}
function paint(){{var h=document.getElementById('pscore');h.classList.toggle('words-on',!!TG.words);h.classList.toggle('nobeat',!TG.beat);document.querySelectorAll('[data-tg]').forEach(function(b){{var on=!!TG[b.dataset.tg];b.classList.toggle('sel',on);b.setAttribute('aria-pressed',on)}})}}
document.querySelectorAll('[data-tg]').forEach(function(b){{b.addEventListener('click',function(){{TG[b.dataset.tg]=TG[b.dataset.tg]?0:1;paint();try{{localStorage.setItem('pb_hcb_switches',JSON.stringify(TG))}}catch(e){{}}}})}});paint();
function pbtn(id,slow,clap){{var b=document.getElementById(id);b.addEventListener('click',function(){{if(cur&&cur.btn===b){{stopAll();return}}var sg=D.lines[PL];play(sg[0],sg[1],slow?my():1,{{btn:b,clap:clap,my:slow,click:!!TG.click,count:!!TG.count,host:H('#pscore')}});pbEv('hcb_practice',{{step:id,line:PL+1}})}})}}
pbtn('pClap',true,true);pbtn('pSlow',true,false);pbtn('pNormal',false,false);
KB.addEventListener('pointerdown',function(ev){{var k=ev.target.closest('.wk');if(!k)return;ev.preventDefault();var m=+k.dataset.m;ensure();
 load([m]).then(function(){{voice(m,ctx.currentTime+.01,.5,.55,[])}});k.classList.add('lit');setTimeout(function(){{k.classList.remove('lit')}},220);
 var msg=document.getElementById('kbmsg');if(pos>=want.length)return;
 if(m===want[pos][2]){{pos++;mark();if(pos>=want.length){{msg.textContent='Well done! You found every finger.';msg.className='msg ok';pbEv('hcb_practice',{{step:'fingers_done',line:PL+1}})}}else{{msg.textContent='';msg.className='msg'}}}}
 else{{msg.textContent='Not that one. Look for the glowing key.';msg.className='msg'}}}});
document.getElementById('pFollow').addEventListener('click',follow);
document.querySelectorAll('#dots .dot').forEach(function(d,i){{d.addEventListener('click',function(){{if(i!==row)return;row++;if(row>=3){{STAR[PL]=1;saveStar();tabs();pbEv('hcb_star',{{line:PL+1}})}}dots()}})}});
document.getElementById('pReset').addEventListener('click',function(){{row=0;dots()}});
pick(0);
}})();
</script></body></html>
'''


def lc(bi):
    return counts(bi)


html_out = page.format(
    title=esc(TITLE), desc=esc(DESC), slug=SLUG,
    map_top=map_html('top'), beatjs=re.sub(r'/\*.*?\*/', '', open(os.path.join(OP, 'beat.js')).read() + open(os.path.join(OP, 'tempo.js')).read(), flags=re.S), beatcss=open(os.path.join(OP, 'beat.css')).read(), whole=WHOLE,
    know=''.join('<li>%s</li>' % k for k in KNOW),
    l1=FR[0].replace('data-n=', 'data-x='), c1=counts(0).replace('data-n=', 'data-x='),
    l3=FR[2].replace('data-n=', 'data-x='), c3=counts(2).replace('data-n=', 'data-x='),
    lines=''.join(line_secs),
    ptabs=''.join('<button class="btn ghost ptab" role="tab" data-p="%d">Line %d</button>' % (i, i + 1) for i in range(4)),
    cards=cards,
    data=json.dumps(D, separators=(',', ':')),
    lsvgs=','.join(json.dumps(s) for s in FR),
    lcounts=','.join(json.dumps(counts(i)) for i in range(4)),
)
# The rhythm section's two examples light while "Clap along" plays: they carry data-x, switched on by the same notes.
html_out = html_out.replace("function setN(n,on){", "function setN(n,on){lit('[data-x=\"'+n[4]+'\"]',on);", 1)
for bad in ('TODO', 'Director', 'her yes', 'pending', 'AMEB', 'ABRSM', 'Trinity', 'exam', 'Grade'):
    assert bad not in html_out, bad
os.makedirs(os.path.join(SITE, 'analysis'), exist_ok=True)
p = os.path.join(SITE, 'analysis', SLUG + '.html')
open(p, 'w').write(html_out)
print('wrote', p, len(html_out))
