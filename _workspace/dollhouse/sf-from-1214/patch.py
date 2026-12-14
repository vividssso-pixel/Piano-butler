#!/usr/bin/env python3
"""Count Scale finder arrivals from the single sheets and the Scales key pages (board, Dollhouse; found 804150d / 7caf7de).
The sheets' links carry ?from=sheet-<name>, the key pages' ?from=key-<slug>; sfOpenEvent() counted both as 'direct'.
After: from = 'sheet' or 'key', and the exact page in a second parameter, from_page (e.g. sheet-technical-work-grade-3).
One exact-once replacement.   python3 patch.py drills.src.html [--write]"""
import sys
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
OLD = "    const from = ['book', 'repertoire', 'practise', 'learn'].includes(f) ? f : /\\/drills(\\.html)?$/.test(ref) ? 'app' : 'direct';\n    if (typeof window.gtag === 'function') window.gtag('event', 'scale_finder_open', { from });\n"
NEW = ("    // Dollhouse, 14 Dec (board: count arrivals from the single sheets): ?from=sheet-<name> -> 'sheet', ?from=key-<slug> (the Scales key pages) -> 'key';\n"
       "    // the exact page goes in from_page. Everything else as before.\n"
       "    const fam = /^(sheet|key)-[a-z0-9-]+$/.test(f || '') ? f.split('-')[0] : null;\n"
       "    const from = ['book', 'repertoire', 'practise', 'learn'].includes(f) ? f : fam ? fam : /\\/drills(\\.html)?$/.test(ref) ? 'app' : 'direct';\n"
       "    const ev = fam ? { from, from_page: f } : { from };\n"
       "    if (typeof window.gtag === 'function') window.gtag('event', 'scale_finder_open', ev);\n")
assert h.count(OLD) == 1, 'old text found %d times' % h.count(OLD)
h = h.replace(OLD, NEW)
if '--write' in sys.argv: open(p, 'w', encoding='utf-8').write(h); print('patched', p)
else: print('ok (dry run)')
