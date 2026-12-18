# The weekly practice sheet = the Practice Diary's "This week" page (p. 8) on the shared sheet template.
# python3 make-sheet.py spec | compose      (run in a work folder: repo/ = files from the Mac, work/; see README.md)
import sys, json, re, io, html, pymupdf, qrcode, qrcode.image.svg
URL = 'https://thepianobutler.com/printables/weekly-practice-sheet.html?from=pdf'      # the old sheet's own QR address
LINK, COPY = 'thepianobutler.com/printables/weekly-practice-sheet.html', '© 2026 Piano Butler. All rights reserved.'
DIARY, PAGE = 'repo/printables/pdf/practice-diary.pdf', 7
def qr_svg(url):                                                       # as sheet-frame-1215/specs.py
    b = io.BytesIO(); qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=1, box_size=10).save(b)
    s = b.getvalue().decode(); s = s[s.index('<svg'):]
    s = re.sub(r'(<path[^>]*?)fill="[^"]*"', r'\1', s).replace('<path ', '<path fill="#26296b" ', 1)
    s = re.sub(r'<svg ', '<svg aria-hidden="true" style="width: 11mm; height: 11mm; background: rgb(255, 255, 255); flex: 0 0 auto;" ', s, count=1)
    return re.sub(r' (width|height)="[^"]*mm"', '', s)
if sys.argv[1] == 'spec':
    foot = f'<span class="ft-m">Free to print again: <b>{LINK}</b></span><br><span class="ft-c">{COPY}</span>'
    json.dump({'weekly-practice': dict(title='This week', label='This week', land=False, href=URL, foot=foot, qr=qr_svg(URL))}, open('work/specs.json', 'w'), ensure_ascii=False)
    sys.exit()
F = json.load(open('work/frames/frames.json'))['weekly-practice']
def part(keep):
    """the diary page with every word and line outside `keep` taken out (not covered)"""
    d = pymupdf.open(); d.insert_pdf(pymupdf.open(DIARY), from_page=PAGE, to_page=PAGE); p = d[0]; W, H = p.rect.width, p.rect.height
    for r in ((0, 0, W, keep.y0), (0, keep.y1, W, H), (0, keep.y0, keep.x0, keep.y1), (keep.x1, keep.y0, W, keep.y1)): p.add_redact_annot(pymupdf.Rect(*r))
    p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    for x in p.get_contents():                                         # the diary's cream page under its white one
        st = d.xref_stream(x)
        if b'.9137 .8941 .8471 rg' in st: d.update_stream(x, st.replace(b'.9137 .8941 .8471 rg', b'1 1 1 rg'))
    return d
p8 = pymupdf.open(DIARY)[PAGE]; t = p8.get_text()
assert 'This week' in t and 'How I felt' in t and 'Next lesson' in t
date, rest = pymupdf.Rect(358, 62, 552.6, 78), pymupdf.Rect(42.7, 115, 552.8, 678.8)
f = pymupdf.open('work/frames/weekly-practice.pdf'); pg = f[0]; box = pymupdf.Rect(F['x0'], F['y0'], F['x1'], F['y1'])
s = min(1.0, box.width / rest.width); GAP = 4
need = (date.height + GAP + rest.height) * s; free = box.height - need; assert free > 0
x0 = box.x0 + (box.width - rest.width * s) / 2; y = box.y0 + min(14, free / 3)
pg.show_pdf_page(pymupdf.Rect(x0 + (date.x0 - rest.x0) * s, y, x0 + (date.x1 - rest.x0) * s, y + date.height * s), part(date), 0, clip=date); y += (date.height + GAP) * s
pg.show_pdf_page(pymupdf.Rect(x0, y, x0 + rest.width * s, y + rest.height * s), part(rest), 0, clip=rest)
f.save('work/weekly-practice.pdf', garbage=3, deflate=True)
print(f'scale {s:.4f}; {box.y1 - y - rest.height * s:.0f} pt free above the foot')
