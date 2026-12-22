#!/usr/bin/env python3
"""Merge found videos into lib/pb-videos.json.
Input: a CSV with the columns vq,vid (a GA4 export of video_open where how = found; other columns are ignored),
or lines "query<TAB>video id". An entry already in the list is kept. Usage: python3 merge.py found.csv"""
import csv, io, json, re, sys
p = "lib/pb-videos.json"; L = json.load(io.open(p, encoding="utf8")); n = 0
rows = list(csv.reader(io.open(sys.argv[1], encoding="utf8-sig"), delimiter="\t" if "\t" in io.open(sys.argv[1], encoding="utf8-sig").readline() else ","))
head = [h.strip().lower() for h in rows[0]]
qi, vi = (head.index("vq"), head.index("vid")) if "vq" in head and "vid" in head else (0, 1)
for r in rows[(1 if "vq" in head else 0):]:
    if len(r) <= max(qi, vi): continue
    q, v = re.sub(r"\s+", " ", r[qi]).strip().lower(), r[vi].strip()
    if not q or len(q) >= 100 or not re.fullmatch(r"[A-Za-z0-9_-]{11}", v) or q in L: continue   # a 100-char query was cut by GA4: skip
    L[q] = v; n += 1
io.open(p, "w", encoding="utf8").write(json.dumps(dict(sorted(L.items())), ensure_ascii=False, indent=2) + "\n")
print("added", n, "total", len(L))
