# The site's Ear training keeps site=1 in the address (Dollhouse; board item found 12 Dec 21:00)

Prepared and checked by the nightly rooms run, 12 Dec 2026 23:45 Sydney. **NOT applied**: drills.src.html had feab9be
(The Butler's Metronome, applied 12 Dec) within 24 hours, and the board keeps this fix until after 13 Dec 18:57 Sydney.

## The fault
`drills.html?drill=listen-sing&site=1` (and the other Ear training levels) opens the site's Ear training view, but the
address sync rewrote the address without `site=1` as soon as the page opened. A reload, a copied address or a shared
link then opened the whole app instead of the site view.

## The change (one line of drills.src.html)
In the address-sync effect, `if (MT_SOLO) p.set('site', '1');` becomes `if (MT_SOLO || SITE_EAR) p.set('site', '1');`
(SITE_EAR is read once at load, as MT_SOLO). `patch.py` makes exactly that replacement or stops.

## Update, 13 Dec 2026 (nightly rooms run, 18:30 Sydney)
The metronome fix (d226292) was applied at 18:18 Sydney (4b916e9), so drills.src.html is now md5 03beab14… and the old
guard below would stop. apply.sh now guards on 03beab14… (4b916e9's drills.src.html) and expects drills.app.js 1a8cfb7b…
(the patched build of that file, made on the Mac). Re-checked on the new base: patch.py still finds its one line;
tests/t1.js in Chromium at 390 and 1280 gives the same results as below (before: site=1 lost; after: kept on load, level,
task, 한국어 and reload; metronome keeps site=1; the app without site=1 never gains it; no page errors, no sideways scroll);
apply.sh on a scratch git copy commits once (3 files, 4 lines), the tested md5, and a second run stops.
**Free to apply after 14 Dec 18:18 Sydney** (24 h after 4b916e9), or by her at any time.

## Apply (as first written; the md5s are now the ones above)
`bash _workspace/dollhouse/ear-site-1213/apply.sh` (stops unless drills.src.html is feab9be's, md5 1a1efe5e…, and the three
drills files are clean; patches, compiles, warns if drills.app.js is not the tested md5 4e333a03…, commits the three files).
Then push. The Ear training card in practise.html stays hidden until her look.

## Checked
- The unchanged drills.src.html compiles byte for byte to the committed drills.html / drills.app.js (e3e2f91c…, 2aaef973…).
- Chromium 390 and 1280 (React 18.2 from npm, outside requests stubbed), the committed build ("before") and the patched
  build ("after"), `tests/t1.js`:
  - before: address loses `site=1` on load; after a level pick (Grade 1), 한국어 and a reload the page is the whole app.
  - after: `site=1` kept on load, after the level pick (`?drill=listen-write&tab=learn&site=1`), after a task pick, after
    한국어 (`…&site=1&lang=ko`) and after a reload, which shows the site view again (Korean, Grade 1 chosen).
  - no page errors, no sideways scroll at either width.
  - regression: `?tool=metronome&site=1` still keeps `site=1`; `?drill=listen-sing` (no site) stays the app and never
    gains `site=1`, both builds the same.
- apply.sh on a scratch git copy: commits once (3 files, 4 lines), drills.app.js = the tested md5, a second run stops.
- Pictures: `Claude outputs/_nightly-1212s/for-her/ear-site-after-reload-390.png`, `-1280.png`.

Not covered: the task picked inside a level (e.g. "Same or different rhythm?") is not in the address, so a reload goes back
to task 1 (as before; not part of this fix).

Test builds `out/` and `out0/` (~37 MB, untracked) can be removed with her yes.
