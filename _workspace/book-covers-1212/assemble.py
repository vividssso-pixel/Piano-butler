#!/usr/bin/env python3
"""Put the cream front cover before p. 1 and the back cover after the last page. Usage: assemble.py <covers dir> <book.pdf> <name> <out.pdf>"""
import sys, pikepdf
cov, src, name, out = sys.argv[1:5]
book = pikepdf.open(src); f = pikepdf.open(f'{cov}/{name}-front.pdf'); b = pikepdf.open(f'{cov}/{name}-back.pdf')
book.pages.insert(0, f.pages[0]); book.pages.append(b.pages[0])
book.save(out); print(out, len(book.pages))
