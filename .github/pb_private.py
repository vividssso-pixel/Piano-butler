#!/usr/bin/env python3
"""Paid piece pages on the public site (1 Jan 2027, her "비공개 저장소 작업을 지금 하고").

A page that carries  <script src="/lib/pb-lock.js" data-id="piece/...">  is published as TWO files:
  <name>.html  a shell: the same page with the free pieces only (data-free on the lock tag; the other pieces' words, the check questions
               and, on a practice page, their score data taken out; an analysis page keeps the notes and the score, so that the
               whole piece can be heard: her 2 Jan 2027), so a visitor sees exactly what the lock already showed;
  <name>.pbx   the full page, encrypted (AES-256-GCM; 12-byte nonce, then the ciphertext and tag).
The key is HMAC-SHA256(PB_PAGE_SECRET, "<id>|<v>"), v = the first 16 hex of the full page's SHA-256.
The database gives the key (pb_page_key, migration S) only when pb_can_open says yes, so the secret lives
in two places only: Supabase (pb_private.page_secret) and the deploy's secret PB_PAGE_SECRET.
lib/pb-lock.js fetches the key and the .pbx, decrypts in the browser and shows the full page.

    python3 .github/pb_private.py test <page.html>     # writes <page>.shell.html next to /tmp, prints sizes
"""
import hashlib, hmac, json, os, re, sys
from html.parser import HTMLParser

LOCK_V = '0102t'   # the shell asks for this pb-lock.js, so no browser uses a cached one that knows no shells
LOCK = re.compile(r'<script src="/lib/pb-lock\.js[^"]*" data-id="(piece/[a-z0-9-]{1,60})"([^>]*)></script>')

def locked_id(text):
    m = LOCK.search(text); return m.group(1) if m and 'data-free="all"' not in m.group(2) else None   # "all": a whole free piece is published as it is

class _Kids(HTMLParser):
    """Offsets of the direct children of <main>."""
    VOID = {'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr'}
    def __init__(self, text):
        super().__init__(convert_charrefs=False); self.t = text; self.lines = [0]
        for m in re.finditer('\n', text): self.lines.append(m.end())
        self.depth = 0; self.main = None; self.kids = []; self.cur = None
    def off(self):
        l, c = self.getpos(); return self.lines[l - 1] + c
    def handle_starttag(self, tag, attrs):
        if tag in self.VOID: 
            if self.main is not None and self.depth == self.main + 1: self.kids.append([self.off(), None, tag, dict(attrs)]); self._close_void()
            return
        if tag == 'main' and self.main is None: self.main = self.depth
        elif self.main is not None and self.depth == self.main + 1: self.cur = [self.off(), None, tag, dict(attrs)]; self.kids.append(self.cur)
        self.depth += 1
    def _close_void(self):
        k = self.kids[-1]; k[1] = self.t.index('>', k[0]) + 1
    def handle_startendtag(self, tag, attrs):
        if self.main is not None and self.depth == self.main + 1:
            self.kids.append([self.off(), None, tag, dict(attrs)]); self._close_void()
    def handle_endtag(self, tag):
        if tag in self.VOID: return
        self.depth -= 1
        if self.main is not None and self.depth == self.main + 1 and self.cur is not None and self.cur[1] is None:
            self.cur[1] = self.t.index('>', self.off()) + 1; self.cur = None
        if tag == 'main' and self.depth == self.main: self.main_end = self.off(); self.main = -99

def _body_kids(text):
    b = text.find('<main'); e = text.find('</main>', b)
    if b < 0 or e < 0: raise ValueError('no <main>')
    p = _Kids(text); p.feed(text[:e + 7]); p.close()
    if any(k[1] is None for k in p.kids): raise ValueError('unclosed child of <main>')
    return p.kids

def _keep_after_whole(attrs):
    c = ' ' + (attrs.get('class') or '') + ' '
    return attrs.get('id') == 'words' or ' src ' in c or ' words ' in c

def _free(text):
    m = re.search(r'\bdata-free="(\d+)"', LOCK.search(text).group(2)); return int(m.group(1)) if m else 1

def _trim_data(text, free, whole):
    """free 0 (nothing but the story): piece 1's own data stays, because the page's engine starts from it; the page does not show it"""
    i = text.find('var D=')
    if i < 0: raise ValueError('no var D=')
    D, end = json.JSONDecoder().raw_decode(text, i + 6)
    first = {int(b) for b, p in D['pieceOf'].items() if p < free}
    if not first: raise ValueError('piece 1 has no bars')
    if not whole:
        D['notes'] = [n for n in D['notes'] if n[0] in first]
        D['lines'] = D['lines'][:free] + [{k: [] for k in ln} if isinstance(ln, dict) else [] for ln in D['lines'][free:]]
    D['joins'] = {k: ([] if re.match(r'^j\d+$', k) and int(k[1:]) >= free - 1 else v) for k, v in D['joins'].items()}
    return text[:i + 6] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + text[end:]

def _wrap_scripts(text):
    """The shell's own inline scripts in <body> run only when no full page is about to be written in (window.pbSwap, pb-lock.js)."""
    b = text.find('<body')
    def w(m):
        body = m.group(2)
        if not body.strip(): return m.group(0)
        return m.group(1) + 'if(!window.pbSwap){' + body + '\n}' + '</script>'
    head, rest = text[:b], text[b:]
    rest, n = re.subn(r'(<script>)(.*?)</script>', w, rest, flags=re.S)
    if n == 0: raise ValueError('no inline script in <body>')
    return head + rest

def make_shell(text):
    """The page with the free pieces only. Stops (ValueError) if the page is not of the known shape."""
    kids = _body_kids(text); n = _free(text); free = max(1, n)
    cut = []
    after_check = False
    for s, e, tag, a in kids:
        if a.get('id') == 'check': after_check = True
        if tag == 'section' and 'piece' in (a.get('class') or '').split() and a.get('data-p') is not None and int(a['data-p']) >= free: cut.append((s, e))
        elif after_check and tag == 'details' and not _keep_after_whole(a): cut.append((s, e))   # the check questions; the whole piece's
        # own controls stay (the page's engine looks for them), its score comes from D.lines, which an analysis page keeps whole
    out = text
    for s, e in sorted(cut, reverse=True): out = out[:s] + out[e:]
    out = _trim_data(out, free, n > 0 and 'id="listenFirst"' in text)
    out = _wrap_scripts(out)
    if any(int(x) >= free for x in re.findall(r'<section class="piece"[^>]*data-p="(\d+)"', out)): raise ValueError('a later piece is still in the shell')
    return out

def seal(full: bytes, pid: str, secret: str):
    """(shell bytes, pbx bytes, v) for a full page."""
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    v = hashlib.sha256(full).hexdigest()[:16]
    key = hmac.new(secret.encode(), f'{pid}|{v}'.encode(), hashlib.sha256).digest()
    nonce = os.urandom(12)
    pbx = nonce + AESGCM(key).encrypt(nonce, full, None)
    return v, pbx

def publish(name: str, full: bytes, secret: str):
    """Returns (shell bytes, pbx bytes) for <name>.html; name is the file's own name (for data-full)."""
    text = full.decode('utf-8'); pid = locked_id(text)
    v, pbx = seal(full, pid, secret)
    shell = make_shell(text)
    base = os.path.basename(name)[:-5] + '.pbx'
    shell, n = LOCK.subn(lambda m: re.sub(r'pb-lock\.js[^"]*"', 'pb-lock.js?v=' + LOCK_V + '"', m.group(0).replace('data-id=', f'data-v="{v}" data-full="{base}" data-id=', 1), 1), shell)
    if n != 1: raise ValueError('lock tag not found once')
    return shell.encode('utf-8'), pbx

if __name__ == '__main__':
    if sys.argv[1:2] == ['test']:
        for f in sys.argv[2:]:
            b = open(f, 'rb').read(); sh, pbx = publish(f, b, 'test-secret-not-real')
            o = '/tmp/' + os.path.basename(f)[:-5]
            open(o + '.html', 'wb').write(sh); open(o + '.pbx', 'wb').write(pbx)
            print(f, len(b), '-> shell', len(sh), 'pbx', len(pbx))
