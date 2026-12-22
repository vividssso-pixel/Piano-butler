"""The one site header (lib/pb-header.css, her 23 Dec 2026) on a long piece page: finish(html) swaps the page's own old header
and its header / nav / logo rules for the shared block. Learn is held, so the menu no longer links to it."""
import re
BLOCK = ('<header class="pbh"><div class="pbh-in"><a class="pbh-logo" href="/"><svg viewBox="0 0 40 24" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/>'
         '<path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a>'
         '<nav class="pbh-nav" aria-label="Site"><a href="/">Find pieces</a><a class="on" href="/practise.html">Learn &amp; Practise</a><a href="/printables.html">Books &amp; Sheets</a></nav></div></header>')
def finish(h):
    h, n = re.subn(r'<header>.*?</header>', lambda m: BLOCK, h, count=1, flags=re.S)
    if n != 1: raise SystemExit('site_header: no header found')
    a, b = h.index('<style>'), h.index('</style>')
    css = re.sub(r'(?<![\w.#-])(?:header|nav(?: a(?:\.on|:hover)?)?|\.logo)\{[^}]*\}', '', h[a:b]) + ".pbh-logo{font-family:PF,'Playfair Display',Georgia,serif;font-weight:700}"
    h = h[:a] + '<link rel="stylesheet" href="../lib/pb-header.css?v=1223a">' + css + h[b:]
    if '/learn/index.html' in h: raise SystemExit('site_header: a link to the held Learn page is left')
    return h
