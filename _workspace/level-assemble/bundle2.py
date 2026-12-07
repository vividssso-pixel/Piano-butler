"""January bundles v3 (4 Dec, her call: everything follows the Handbook; the Level book is left out): contents page, then
(was v2: (4 Dec, after the two reviewers): Level book, then 'Learn and use': room by room, in the
Level book's order, the room's Handbook page(s) (Learn) and its Workbook page(s) (Use), so every Workbook page faces
the Handbook page its header names. Teacher copy: + the Workbook answers, with a note on how to find a page's row."""
import fitz, json, re
HB = fitz.open('/tmp/lb/hb.pdf'); WB = fitz.open('/tmp/lb/wb.pdf')
ROOMS = json.load(open('/tmp/lb/hbrooms.json'))          # [{id,en,pages,wb}] from drills.src.html HB_ROOMS
FLOORS = json.load(open('/tmp/lb/hbfloors.json'))        # level -> [room ids]
NAVY = (38/255, 41/255, 107/255); CORAL = (228/255, 87/255, 46/255)
CSS = "@font-face{font-family:A;src:url(atk-r.ttf)}@font-face{font-family:A;font-weight:bold;src:url(atk-b.ttf)}@font-face{font-family:P;src:url(pf-b.ttf)}" \
      "*{font-family:A;color:#26296b}h1{font-family:P;font-size:30pt;margin:0 0 4pt}p{font-size:12pt;line-height:1.4;margin:0 0 8pt}" \
      ".k{font-size:8pt;letter-spacing:2pt;color:#e4572e;font-weight:bold;margin-bottom:6pt}table{border-collapse:collapse;width:100%;margin-top:6pt}" \
      "td,th{font-size:11pt;text-align:left;padding:4pt 6pt;border-bottom:0.5pt solid #c9cadf}th{font-size:8pt;letter-spacing:1pt;color:#e4572e}"
ARC = fitz.Archive('/tmp/fonts')
ANS = [27, 28, 42, 56, 72, 81, 112, 113, 129, 144]
ROWS = {p: set(int(x) for x in re.findall(r'(?m)^p\. ?(\d+)\s*$', WB[p - 1].get_text())) for p in ANS}
def rng(s):
    s = (s or '').replace('pp. ', '').replace('p. ', '').replace('–', '-')
    if not s: return []
    a, b = (s.split('-') + [s])[:2]; return list(range(int(a), int(b) + 1))
def html_page(doc, html):
    p = doc.new_page(width=595.28, height=841.89)
    p.insert_htmlbox(fitz.Rect(56, 70, 539, 800), html, css=CSS, archive=ARC)
def build(level, name, ans):
    rooms = [r for i in FLOORS[level] if 'review' not in i for r in ROOMS if r['id'] == i]
    names = [r['en'] for r in rooms]
    plan = [(n + 1, names[n], rng(r['pages']), rng(r['wb'][1] if r.get('wb') else '')) for n, r in enumerate(rooms)]
    for who in ('student', 'teacher'):
        out = fitz.open()
        rows = ''.join(f"<tr><td>{n}</td><td>{en}</td><td>{('p. ' + (str(h[0]) if len(h) == 1 else f'{h[0]}–{h[-1]}')) if h else '–'}</td>"
                       f"<td>{('p. ' + (str(w[0]) if len(w) == 1 else f'{w[0]}–{w[-1]}')) if w else 'online'}</td></tr>" for n, en, h, w in plan)
        html_page(out, f"<div class='k'>THE PIANO BUTLER · JANUARY 2027</div><h1>{name}</h1>"
                  "<p>Room by room, in the order of the drills' house: first the room's Handbook page (<b>Learn</b>), then its Workbook page (<b>Use</b>). "
                  "Every page keeps its own Handbook or Workbook number, so a Workbook page that says <i>Handbook p. 22</i> comes after Handbook page 22 (and the pages after it, when a room has two).</p>"
                  "<p>Learn the room in the lesson from its Handbook page; do its Workbook page during the week; play its drill on the drills link.</p>"
                  "<p>Page numbers: on a Handbook page, <i>p. 59</i> means Handbook page 59; on a Workbook page, a page number means a Workbook page unless it says <i>Handbook</i>.</p>"
                  f"<table><tr><th>ROOM</th><th>NAME</th><th>LEARN · HANDBOOK</th><th>USE · WORKBOOK</th></tr>{rows}</table>")
        for n, en, h, w in plan:
            for p in h: out.insert_pdf(HB, from_page=p - 1, to_page=p - 1)
            for p in w: out.insert_pdf(WB, from_page=p - 1, to_page=p - 1)
        if who == 'teacher':
            wbp = sorted(p for _, _, _, w in plan for p in w)
            html_page(out, f"<div class='k'>{name.upper()} · TEACHER</div><h1>Answers</h1>"
                      "<p>These are the Workbook's answer pages. Find a page's answers by its Workbook page number in the left column. "
                      f"The pages in this bundle: {', '.join(map(str, wbp))}. Rows for other pages belong to other levels.</p>")
            ans = [p for p in ANS if ROWS[p] & set(wbp)]   # only the answer pages that hold rows for this bundle
            for p in ans: out.insert_pdf(WB, from_page=p - 1, to_page=p - 1)
        fn = f'/tmp/lb/out/January bundle - {name} - {who}.pdf'
        out.rewrite_images(dpi_threshold=180, dpi_target=150, quality=82)
        out.save(fn, garbage=3, deflate=True); print(fn, len(out))
A = {'beginner': [27, 28, 42, 56, 72, 144], 'prelim': [27, 28, 42, 56, 72, 81, 112, 113, 144],
     'grade1': [27, 28, 56, 72, 81, 112, 113, 144], 'grade2': [27, 28, 42, 56, 72, 81, 112, 113, 129]}
N = {'beginner': 'Beginner', 'prelim': 'Prelim', 'grade1': 'Grade 1', 'grade2': 'Grade 2'}
if __name__ == '__main__':
    import sys
    for k in (sys.argv[1:] or A): build(k, N[k], A[k])
