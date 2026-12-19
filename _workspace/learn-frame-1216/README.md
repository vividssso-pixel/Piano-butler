# Learn: the Read & listen frame stops growing (nightly run, 16 Dec 2026)

Found by the January plan run's reviewer (feedback-inbox, 15 Dec, "For Library"). Measured 16 Dec
in cloud Chromium (412 and 1280 px, 12 s): on learn/t2.html and p2.html the frame grew 2 px every
1.5 s with no end (t2 at 412: 1438, 1440 ... 1452 px). Cause: the read page reports its
documentElement.scrollHeight, never less than the frame's inside (frame - 2 px border), and the
page set the frame to that + 4.

Fix (`fix-learn-frame-1216.py --go`, exact-once per file), as drills got in b7a14e1: + 2 (the
border only) and a dead band (grow past 2 px, shrink past 40 px). 75 learn pages + the generator
`_workspace/learn-gen-1203.py` (FRAME_JS). Left out: learn/s1-six-preview.html (a room window's
1cf62c3 within 24 h) and `_workspace/s1-six/six_template.py`: same fix there at its next build.

Checks: all 75 pages at 412 and 1280: frame height the same after 4.5 s more, inner page not
cut (scrollHeight <= clientHeight + 1), no sideways scroll, no page errors: 0 bad. t2 at 412
now 1434 px steady. Mac md5s = the tested cloud files. All 75 pages are noindex and not in the
sitemap (held).

19 Dec 2026: learn/s1-six-preview.html and _workspace/s1-six/six_template.py have the same fix now (see ../s1-six/README.md). None left.
