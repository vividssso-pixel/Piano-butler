#!/usr/bin/env python3
# Diploma recital programme planners, one A4 page per board family (Library, Part B item 1 of claude/printables-marketing-2026-12-10.md).
# python3 make-planner.py <dir with scale-fingering-chart-src-1209.html> <out dir>
# Every rule on the sheets comes from the boards' own PDFs on the Mac (the same ones used for the 10 Dec list intros, 99d4e0d):
#   Trinity: Trinity/Syllabus/Classical Music Performance Diplomas Syllabus.pdf ("from 2024", printed pages n/34):
#            p. 11 (two sections: recital; programme & planning, written programme), p. 13 (at least two works; list, own choice
#            or both; works composed as unities normally complete), p. 14 (ATCL 32-38, LTCL 37-43, FTCL 42-48 minutes; total of all
#            works incl. short breaks between movements, not between works; minimum without repeats, no leeway; over the maximum
#            may be curtailed), pp. 14-15 (any own choice: submit the whole programme for approval), p. 16 (memory not required;
#            repeats: da capo / dal segno observed; no exposition repeats, no repeats of more than two bars, none within
#            variations), p. 17 (Baroque suite exception), p. 20 (written programme contents; FTCL programme notes 1,200-1,600
#            words), p. 21 (balance, contrast of styles, effective order).
# 12 Dec 2026: seven rewordings from the syllabus check _workspace/director/planner-syllabus-check-2026-12-12.md (A21, A22, B18,
#            B20, B25, T14, T22); Trinity rows 9.4 -> 8.6 mm so the sheet stays one A4 page.
#   ABRSM:   ABRSM/Syllabus/Performance LRSM and FRSM Qualification Specification from 2024 English.pdf: p. 4 (Unit 2: LRSM 2000
#            words or 10 minutes spoken, FRSM 3500 words or 17 minutes, each +-10%), p. 11 (LRSM 45, FRSM 55 minutes, +-10%,
#            first note to last incl. transitions; at least 50% from the published list; more than 50% own choice needs prior
#            authorisation), p. 12 (variety of moods, keys and tempi; at least two contrasting pieces or movements; works complete
#            unless the list says; own choice at or beyond ARSM (LRSM) / LRSM (FRSM) standard; first page of own-choice pieces
#            uploaded as PDF; memory not required).
#   AMEB:    AMEB Syllabus/Piano Syllabus 2026.pdf: piano foreword p. 50 (CertP 25-35, AMusA 25-40, LMusA 35-50 minutes incl.
#            gaps between pieces; list rules; three styles and/or periods), p. 51 (LMusA one complete work from memory),
#            General Requirements 6 (repeats; da capo) and 8(f) (diploma scores for the examiner) on p. ix, time table p. x
#            (CertP 45, AMusA 50, LMusA 60 minutes in all).
import os, re, sys, html, io
import qrcode, qrcode.image.svg
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); e = html.escape
FONTS = ''.join(re.findall(r'@font-face\{[^}]*\}', open(os.path.join(SRC, 'scale-fingering-chart-src-1209.html')).read()))
BOW = '<svg viewBox="0 0 40 24" width="30" height="18"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2.2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2.2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
CSS = '''@page{size:A4;margin:0}
*{box-sizing:border-box}body{margin:0;font-family:Inter,sans-serif;color:#26296b;font-variant-numeric:lining-nums tabular-nums}
.pg{width:210mm;height:297mm;padding:12mm 13mm 10mm;display:flex;flex-direction:column}
.rh{display:flex;justify-content:space-between;font-size:7.5pt;font-weight:800;letter-spacing:.2em;color:#8a8cb0;padding-bottom:2mm;border-bottom:1px solid #26296b;box-shadow:0 2px 0 -1px #fff,0 3px 0 -1px #26296b}
h1{font-family:PF;font-weight:900;font-size:24pt;margin:5mm 0 1mm;line-height:1.05}
.sub{font-size:9.5pt;color:#4a4d86;margin:0 0 3mm}
.rules{display:grid;grid-template-columns:repeat(var(--n),1fr);gap:0;border:1.2px solid #26296b;border-radius:2mm;overflow:hidden;margin-bottom:2mm}
.rules .d{padding:2mm 3mm;border-right:.6px solid #cfcfe2} .rules .d:last-child{border-right:0}
.rules .d b{display:block;font-family:PF;font-weight:900;font-size:13pt;line-height:1.1}
.rules .d .t{font-size:11pt;font-weight:800;color:#e4572e} .rules .d .x{font-size:7.6pt;color:#4a4d86;line-height:1.35;margin-top:.6mm}
ul.all{margin:0 0 2.5mm;padding:0 0 0 4mm;font-size:7.9pt;line-height:1.4;color:#26296b;columns:2;column-gap:7mm} ul.all li{break-inside:avoid;margin-bottom:.5mm} ul.all li::marker{color:#e4572e}
.who{display:flex;gap:5mm;font-size:8pt;font-weight:700;margin:1mm 0 1.5mm} .who span{flex:1;border-bottom:.8px solid #26296b;padding-bottom:1mm} .who span.s{flex:.55}
table{width:100%;border-collapse:collapse;table-layout:fixed}
th{font-size:6.8pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#8a8cb0;text-align:left;padding:0 1.2mm 1.2mm;border-bottom:1.2px solid #26296b;vertical-align:bottom;line-height:1.2}
td{height:var(--rowh);border-bottom:.6px solid #b9b9d4;border-right:.6px dotted #cfcfe2;padding:0 1.2mm;font-size:8pt;color:#8a8cb0;vertical-align:top}
td:last-child,th:last-child{border-right:0} td.n{font-weight:800;padding-top:1.2mm;text-align:center}
td.m,td.c{background:#faf9f4} th.m,th.c{text-align:center}
tr.tot td{height:9mm;border-bottom:1.2px solid #26296b;font-weight:800;color:#26296b;font-size:8.5pt;vertical-align:middle}
.lc{font-size:6.6pt;letter-spacing:.04em;padding-top:1mm;line-height:1.5}
.chk{display:grid;grid-template-columns:1fr 1fr;column-gap:7mm;row-gap:1.3mm;margin-top:3mm;font-size:8pt;line-height:1.35}
.chk div{display:flex;gap:2mm} .chk div::before{content:'';flex:none;width:3.2mm;height:3.2mm;border:1px solid #26296b;border-radius:50%;margin-top:.3mm}
h2{font-size:7.5pt;font-weight:800;letter-spacing:.16em;color:#e4572e;margin:3mm 0 0;text-transform:uppercase}
.src{font-size:7pt;color:#6d6f9c;line-height:1.45;margin:auto 0 0;padding-left:3mm;border-left:2px solid #e4572e}
.ft{display:flex;justify-content:space-between;align-items:center;gap:5mm;font-size:7.5pt;color:#8a8cb0;border-top:1px solid #cfcfe2;padding-top:2.5mm;margin-top:2.5mm}
.ft .l{display:flex;align-items:center;gap:2.5mm;flex:1} .ft b{color:#26296b} .ft .q svg{width:15mm;height:15mm;display:block}'''

def qr_svg(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=0, box_size=10)
    b = io.BytesIO(); img.save(b); s = b.getvalue().decode(); s = s[s.index('<svg'):]
    return re.sub(r'(<path[^>]*?)fill="[^"]*"', r'\1', s).replace('<path ', '<path fill="#26296b" ', 1)

S = [
 dict(slug='trinity', board='Trinity', short='TRINITY ATCL · LTCL · FTCL', title='Trinity diploma programme planner',
  sub='For the ATCL, LTCL and FTCL piano recital. Write the works in the order you will play them, time each one, and tick the board’s rules before you send the programme.',
  dips=[('ATCL', '32–38 min', 'Marked out of 100'), ('LTCL', '37–43 min', 'Marked out of 100'), ('FTCL', '42–48 min', 'Not marked; programme notes 1,200⁠–⁠1,600 words')],
  rules=['The time is the total of all the works, with short breaks between movements but <b>not between works</b>.',
         'The minimum must be reached <b>without repeats</b>; there is no leeway. Over the maximum, the recital may be cut short.',
         'At least <b>two works</b>: all from the repertoire list, list and own choice mixed, or own choice only.',
         'Any own-choice work (or a single movement of a work listed complete) means the <b>whole programme</b> goes to Trinity for approval first. Own choice may not be repertoire listed in any current Trinity grade, certificate or lower diploma (but a whole work may be proposed when only a movement or part of it is set for a grade).',
         'Sonatas, suites and other complete unities are normally played complete.',
         'Play da capo and dal segno. Leave out exposition and recapitulation repeats, repeats of more than two bars and repeats within variations (a Baroque suite may keep ornamented repeats, at the examiner’s judgement).',
         'Nothing has to be played from memory. Copies of every piece go to the examiner (originals in the room; for a digital exam, each piece as one file): <b>without copies the exam is invalid</b>.',
         'A written programme is required (marked at ATCL and LTCL): names (candidate, and accompanist if any), date, composers, full titles with movements and opus numbers (where available) in playing order, and an accurate time for each piece and for the whole.'],
  cols=[('No.', 7, 'n'), ('Composer', 27, ''), ('Work: full title, movements, opus', 58, ''), ('Period / style', 22, ''), ('Key', 14, ''), ('List or own choice', 18, 'c'), ('Minutes (no repeats)', 18, 'm'), ('Total so far', 20, 'm')],
  listcell='List · Own', rows=7, rowh='8.6mm',
  checks=['Total between the minimum and maximum for my diploma, without repeats', 'At least two works', 'Own choice in it? Programme approved by Trinity (approval letter ready)',
          'Contrasting styles, and an order that works as a whole', 'No exposition or recapitulation repeats, repeats over two bars or repeats in variations', 'Written programme: names, date, full titles, opus numbers where available, every time and the total',
          'FTCL: programme notes on each work, 1,200–1,600 words in all', 'Copies of every piece ready for the examiner'],
  src='Rules from Trinity College London, <i>Classical Music Performance Diplomas Syllabus</i> (online edition, March 2026), pp. 11–21. Check the current syllabus and the piano repertoire list at trinitycollege.com before you enter.'),
 dict(slug='abrsm', board='ABRSM', short='ABRSM LRSM · FRSM', title='ABRSM diploma programme planner',
  sub='For the LRSM and FRSM performance (Unit 1). Write the pieces in the order you will play them, time each one, and keep the published-list half in view.',
  dips=[('LRSM', '45 min ± 10%', 'That is 40½–49½ min. Own choice at or beyond ARSM standard. Unit 2: 2,000 words or a 10-minute video (± 10%)'),
        ('FRSM', '55 min ± 10%', 'That is 49½–60½ min. Own choice at or beyond LRSM standard. Unit 2: 3,500 words or a 17-minute video (± 10%)')],
  rules=['The time runs from the first note to the last, <b>including the moves between pieces</b>.',
         'At least <b>50% of the repertoire</b> from the published list for your diploma; the rest may be own choice of the right standard, or the whole programme may come from the list.',
         'More than 50% own choice needs ABRSM’s authorisation first.',
         'A balanced programme: a variety of moods, keys and tempi, and at least two pieces or movements contrasting in period or style.',
         'Works and movements are played complete unless the list says otherwise; follow every instruction in the list.',
         'Upload the first page of each own-choice piece as a PDF with the video.',
         'Nothing has to be played from memory.',
         'The performance is 80% of the diploma; Unit 2, about your programme, is the other 20%.'],
  cols=[('No.', 7, 'n'), ('Composer', 28, ''), ('Piece or movements', 60, ''), ('Period / style', 22, ''), ('Key · mood · tempo', 25, ''), ('List or own choice', 18, 'c'), ('Minutes', 13, 'm'), ('Total so far', 15, 'm')],
  listcell='List · Own', rows=8,
  checks=['Total inside 40½–49½ min (LRSM) or 49½–60½ min (FRSM), moves between pieces included', 'At least half from the published list (or ABRSM’s authorisation)',
          'Moods, keys and tempi varied; at least two pieces or movements contrasting in period or style', 'Every work and movement complete, as the list asks',
          'Own choice at the right standard, in a fully notated score; first pages ready as PDFs', 'Unit 2 topic chosen; length inside its ± 10%',
          'Exam video: one continuous take, never paused or edited (rehearse it as a full run-through)', 'Pieces checked against the current list'],
  src='Rules from ABRSM, <i>Music Performance Diplomas from 2024: LRSM and FRSM Qualification Specification</i> (Version 1, November 2023), pp. 4, 7 and <span style="white-space:nowrap">11–12</span>. Check the current specification and the piano LRSM or FRSM list at abrsm.org before you enter.'),
 dict(slug='ameb', board='AMEB', short='AMEB CERTP · AMUSA · LMUSA', title='AMEB CertP and diploma programme planner',
  sub='For the AMEB Piano Certificate of Performance, AMusA and LMusA programme. Write the works in playing order, time each one with its gap, and tick the list rules.',
  dips=[('CertP', '25–35 min', 'One work from each of Lists A, B, C and D; the rest from Lists A, C or D. 45 minutes in all with General Knowledge'),
        ('AMusA', '25–40 min', 'One work from List A, at least three from Lists B, C or D; more from B, C or D. 50 minutes in all'),
        ('LMusA', '35–50 min', 'As AMusA, at a concert standard, and at least one complete work from memory. 60 minutes in all')],
  rules=['The time includes <b>appropriate gaps between the pieces</b>.',
         'The programme as a whole covers <b>at least three styles and/or historical periods</b>.',
         'AMusA and LMusA need not have a work from every list.',
         'Repeats need not be played (CertP: unless the syllabus or the examiner asks). At AMusA and LMusA they are at your discretion, if the program still meets every other requirement. Da capo is always observed.',
         'Bring an original score of every piece, even if you play from memory; AMusA and LMusA candidates also give the examiners clear, unmarked copies of all scores.',
         'The exam has two sections: the pieces (this programme) and General Knowledge.'],
  cols=[('No.', 7, 'n'), ('Composer', 28, ''), ('Work', 62, ''), ('Style / period', 26, ''), ('Key', 14, ''), ('List', 18, 'c'), ('Minutes with gap', 14, 'm'), ('Total so far', 15, 'm')],
  listcell='A · B · C · D', rows=8, rowh='9.6mm',
  checks=['Total inside 25–35 (CertP), 25–40 (AMusA) or 35–50 min (LMusA), gaps included', 'CertP: one each from A, B, C and D; the rest from A, C or D',
          'AMusA / LMusA: one from List A and at least three from B, C or D', 'At least three styles and/or periods',
          'LMusA: one complete work from memory (which one?)', 'Original scores (and clear, unmarked copies for AMusA / LMusA) ready',
          'Da capo observed; any repeats you choose to play still keep the programme inside the time (AMusA / LMusA)', 'Tip: time each work with its gap in a full run-through'],
  src='Rules from the AMEB <i>Piano Syllabus 2026</i> (Manual of Syllabuses): piano foreword pp. 50–51 and programme requirements pp. 77, 79, 81; General Requirements 1, 6 and 8, pp. viii–ix; examination times, p. x. Check the current syllabus at ameb.edu.au before you enter.'),
]

made = []
for s in S:
    name = 'diploma-programme-planner-' + s['slug']; page = 'printables/%s.html' % name
    url = 'https://thepianobutler.com/%s?from=pdf' % page
    dips = ''.join('<div class="d"><b>%s</b><span class="t">%s</span><div class="x">%s</div></div>' % (d, t, x) for d, t, x in s['dips'])
    tw = sum(c[1] for c in s['cols'])
    col = ''.join('<col style="width:%.2f%%">' % (100 * c[1] / tw) for c in s['cols'])
    head = ''.join('<th class="%s">%s</th>' % (c[2], e(c[0])) for c in s['cols'])
    body = ''
    for i in range(1, s['rows'] + 1):
        cells = []
        for lab, w, k in s['cols']:
            if k == 'n': cells.append('<td class="n">%d</td>' % i)
            elif k == 'c': cells.append('<td class="c"><div class="lc">%s</div></td>' % s['listcell'])
            else: cells.append('<td class="%s"></td>' % k)
        body += '<tr>%s</tr>' % ''.join(cells)
    ncol = len(s['cols'])
    body += '<tr class="tot"><td colspan="%d" style="text-align:right">Total</td><td class="m"></td><td class="m"></td></tr>' % (ncol - 2)
    doc = '''<!DOCTYPE html><html><head><meta charset="utf-8"><title>%(title)s</title><style>%(fonts)s
%(css)s</style></head><body><div class="pg" style="--n:%(n)d;--rowh:%(rowh)s">
<div class="rh"><span>THE PIANO BUTLER</span><span>PROGRAMME PLANNER · %(short)s</span></div>
<h1>%(title)s</h1>
<p class="sub">%(sub)s</p>
<div class="rules">%(dips)s</div>
<ul class="all">%(rules)s</ul>
<div class="who"><span>Name</span><span class="s">Diploma</span><span class="s">Recital date</span></div>
<table><colgroup>%(col)s</colgroup><thead><tr>%(head)s</tr></thead><tbody>%(body)s</tbody></table>
<h2>Before the exam</h2>
<div class="chk">%(checks)s</div>
<p class="src">%(src)s Piano Butler is independent and is not affiliated with %(board)s.</p>
<div class="ft"><span class="l">%(bow)s<span>Every work you can choose from: <b>the %(board)s diploma repertoire lists</b> on Piano Butler.<br>Free at thepianobutler.com/%(page)s</span></span><span class="q">%(qr)s</span></div>
</div></body></html>''' % dict(rowh=s.get('rowh','10.2mm'), title=e(s['title']), fonts=FONTS, css=CSS, n=len(s['dips']), short=e(s['short']), sub=e(s['sub']), dips=dips,
        rules=''.join('<li>%s</li>' % r for r in s['rules']), col=col, head=head, body=body,
        checks=''.join('<div>%s</div>' % e(c) for c in s['checks']), src=s['src'], board=e(s['board']), bow=BOW, page=page, qr=qr_svg(url))
    open(os.path.join(OUT, name + '.html'), 'w').write(doc)
    made.append(dict(slug=s['slug'], name=name, page=page, board=s['board'], title=s['title'], dips=[d[0] for d in s['dips']], url=url))
import json; json.dump(made, open(os.path.join(OUT, 'made.json'), 'w'), indent=1)
print('\n'.join(m['name'] for m in made))
