# One frame spec per sheet: title, head label, foot lines (the old foot's words, kept), QR (same address as the old QR).
import json, re, io, html
import qrcode, qrcode.image.svg
A = json.load(open('work/analysis.json'))
def qr_svg(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=1, box_size=10)
    b = io.BytesIO(); img.save(b); s = b.getvalue().decode(); s = s[s.index('<svg'):]
    s = re.sub(r'(<path[^>]*?)fill="[^"]*"', r'\1', s).replace('<path ', '<path fill="#26296b" ', 1)
    s = re.sub(r'<svg ', '<svg aria-hidden="true" style="width: 11mm; height: 11mm; background: rgb(255, 255, 255); flex: 0 0 auto;" ', s, 1)
    return re.sub(r' (width|height)="[^"]*mm"', '', s)
BOLD = [r'thepianobutler\.com/\S+?(?=[\s.]*$|\s)', r'\bScales\b', r'\bScale finder\b', r'the (?:ABRSM|AMEB|Trinity) diploma repertoire lists']
def bold(t):
    t = html.escape(t)
    for b in BOLD: t = re.sub(b, lambda m: '<b>' + m.group(0) + '</b>', t)
    return t
specs = {}
for s, a in A.items():
    logical = []
    for l in a['foot']:
        l = l.strip()
        if re.match(r'(Free to print again|Free at|Every work|The fingers|©)', l) or not logical: logical.append(l)
        else: logical[-1] += ' ' + l
    rows = []
    for i, l in enumerate(logical):
        if l.startswith('©'): rows.append('<span class="ft-c">%s</span>' % html.escape(l))
        else: rows.append('<span class="ft-m">%s</span>' % bold(l))
    specs[s] = dict(title=a['title'], label=a['title'], land=a['W'] > a['H'], href=a['url'], foot='<br>'.join(rows), qr=qr_svg(a['url']), foot_text=logical)
json.dump(specs, open('work/specs.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v['foot_text'] for k, v in list(specs.items())[:3]}, indent=1, ensure_ascii=False))
