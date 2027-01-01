#!/usr/bin/env python3
"""Copy only the files the public site needs into a folder, for deploy.yml (23 Dec 2026, her "내부파일 보안할 수있게 해줘").

    python3 .github/build-site.py <out>

Before this, deploy.yml published the whole repository, so the working notes, scripts and drafts were on thepianobutler.com.
A file goes out only if it is tracked by git AND named below. Everything else stays in the repository.
A NEW top-level folder that visitors need must be added to DIRS.
The run STOPS (and the live site stays as it was) when a page that goes out names a file of ours that would be left behind."""
import os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pb_private   # paid piece pages: a shell + the full page encrypted (1 Jan 2027)
from urllib.parse import unquote

DIRS = ['ABRSM', 'AMusA', 'CertP', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7', 'G8', 'LMusA', 'Prelim', 'Trinity',
        'analysis', 'audio', 'books', 'buy', 'ear-training', 'learn', 'learn-preview', 'lib', 'printables',
        'Claude outputs/Workbook chapters']          # the drills app opens these Workbook PDFs
ROOT = {'CNAME', 'ads.txt', 'robots.txt', 'sitemap.xml', 'auth.js', 'butler-engine.js', 'data_aural_ameb.js',
        'data_technical_ameb.js', 'drills.app.js', 'og-image.png', 'piano-butler-logo.svg'}   # and every root .html
NEVER = re.compile(r'(^|/)Syllabus/|(^|/)\.|\.(md|py|sh|command|tgz|zip|bak)$|^drills\.src\.html$')

# Her own visits are not counted (her 1 Jan 2027 "내건 빼고 세줘야지"). A device that opened account.html, the dashboard or the shop
# admin as the owner keeps pb_not_counted = 1; this line, put before the Google tag of every page that goes out, turns the tag off there.
TAG = re.compile(rb'<script async(?:="")? src="https://www\.googletagmanager\.com/gtag/js\?id=G-D232EW4QWF">')
OFF = b"<script>try{if(localStorage.getItem('pb_not_counted')==='1')window['ga-disable-G-D232EW4QWF']=true}catch(e){}</script>"

def wanted(f):
    if NEVER.search(f): return False
    if '/' not in f: return f in ROOT or f.endswith('.html')
    return any(f.startswith(d + '/') for d in DIRS)

def refs(f, text):
    """Our own files named in a page: href, src, url(), and quoted paths in scripts."""
    for m in re.finditer(r'''(?:href|src|poster|content)\s*=\s*["']([^"'<>]+)["']|url\(\s*["']?([^"')]+)|["'`]([^"'`<>\n]{2,200}\.(?:html|js|css|json|png|jpe?g|webp|svg|mp3|m4a|pdf|woff2?))(?:[?#][^"'`]*)?["'`]''', text):
        u = next(x for x in m.groups() if x)
        u = unquote(re.split(r'[?#]', u)[0]).replace('&amp;', '&')
        u = re.sub(r'^https?://(www\.)?thepianobutler\.com/', '/', u)
        if not u or re.match(r'^[a-z]+:|^//', u): continue
        for base in ([''] if u.startswith('/') else [os.path.dirname(f), '']):
            yield os.path.normpath(os.path.join(base, u.lstrip('/') if u.startswith('/') else u))

def main(out):
    tracked = [f for f in subprocess.run(['git', 'ls-files', '-z'], capture_output=True, check=True).stdout.decode().split('\0') if f]
    have, go = set(tracked), [f for f in tracked if wanted(f)]
    out_set, missing = set(go), {}
    for f in go:
        if not f.endswith(('.html', '.js', '.css', '.json')): continue
        for r in refs(f, open(f, encoding='utf-8', errors='ignore').read()):
            if r in have and r not in out_set: missing.setdefault(r, f)
    if missing:
        print('STOPPED: a public page names a file that would not be published. Add it to build-site.py or change the page.')
        for r, f in sorted(missing.items())[:40]: print(f'  {f} -> {r}')
        return 1
    for need in ('index.html', 'CNAME', 'sitemap.xml', 'robots.txt', 'drills.html', 'drills.app.js'):
        if need not in out_set: print('STOPPED: missing', need); return 1
    secret = os.environ.get('PB_PAGE_SECRET', '').strip()
    if secret and not re.fullmatch(r'[a-f0-9]{64}', secret):
        print('STOPPED: PB_PAGE_SECRET must be 64 hex characters (openssl rand -hex 32).'); return 1
    off = sealed = 0; whole = []
    for f in go:
        t = os.path.join(out, f); os.makedirs(os.path.dirname(t) or '.', exist_ok=True)
        if f.endswith('.html'):
            b = open(f, 'rb').read(); m = TAG.search(b)
            if m: b = b[:m.start()] + OFF + b[m.start():]; off += 1
            elif b'googletagmanager.com/gtag/js' in b: print('note: her own visits are still counted on', f)
            if pb_private.locked_id(b.decode('utf-8', 'ignore')):
                if secret:
                    try: shell, pbx = pb_private.publish(f, b, secret)
                    except Exception as e: print('NOTE: the paid page', f, 'could not be sealed and is NOT published this time:', e); continue
                    open(t, 'wb').write(shell); open(t[:-5] + '.pbx', 'wb').write(pbx); sealed += 1; continue
                whole.append(f)
            open(t, 'wb').write(b)
        else: shutil.copyfile(f, t)
    print(f'{len(go)} files published, {len(tracked) - len(go)} kept back')
    print(f'{off} pages leave the owner out of the visitor numbers')
    print(f'{sealed} paid pages published as a shell + the full page encrypted')
    if whole: print(f'NOTE: PB_PAGE_SECRET is not set, so {len(whole)} paid pages went out WHOLE, as before 1 Jan 2027: ' + ', '.join(whole[:4]) + ' …')
    tops = sorted({f.split("/")[0] for f in tracked if '/' in f} - {f.split("/")[0] for f in go})
    print('folders kept back:', ', '.join(tops))
    return 0

if __name__ == '__main__': sys.exit(main(sys.argv[1]))
