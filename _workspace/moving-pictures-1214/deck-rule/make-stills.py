#!/usr/bin/env python3
"""The still frame of each moving picture the deck uses: its LAST frame (the whole idea drawn), as webp.
Usage: make-stills.py <repo root> <stills-needed.json> <out dir>"""
import json, os, sys
from PIL import Image
root, need, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
for p in json.load(open(need)):
    im = Image.open(os.path.join(root, p)); n = getattr(im, 'n_frames', 1); im.seek(n - 1)
    fr = im.convert('RGB'); fr.save(os.path.join(out, os.path.basename(p)), 'WEBP', quality=82, method=6)
    print(os.path.basename(p), n, 'frames ->', os.path.getsize(os.path.join(out, os.path.basename(p))), 'bytes')
