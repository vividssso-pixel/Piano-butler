# Scale finder arrivals from the single sheets and the key pages (Dollhouse, 14 Dec 2026, nightly run)

Board item (Dollhouse): "Count Scale finder arrivals from the single sheets (804150d): `from: 'sheet'` for any `from` starting `sheet-` (and `key-` from the key pages)".

**Prepared and checked, NOT applied.** drills.src.html had her apply 277f242 (14 Dec 00:40 Sydney) within 24 hours, so the run did not touch it.

## What changes
`sfOpenEvent()` in drills.src.html (the `scale_finder_open` GA4 event sent once when `?tool=scale-finder` opens):

| Arrives with | Before | After |
|---|---|---|
| `?from=sheet-technical-work-grade-3` (the nine technical work sheets link this way) | `{from: 'direct'}` | `{from: 'sheet', from_page: 'sheet-technical-work-grade-3'}` |
| `?from=key-d-minor` (all 28 Scales key pages, held) | `{from: 'direct'}` | `{from: 'key', from_page: 'key-d-minor'}` |
| `book`, `repertoire`, `practise`, `learn`, a link inside drills, anything else | as before | as before |

`from_page` only shows in GA4 reports once it is added as an event-scope custom dimension (hers, like key / form / hands / held for the key pages).
No visible change on the page.

## Checks (cloud Chromium, 14 Dec)
- The unpatched source builds byte for byte to the committed drills.app.js (a6680edf…) and drills.html (170bea93…).
- Patched build: src dbe37a0f…, app 7c9620b3…, html 4a6169ed… (v=679faf42be).
- `tests/t.js`: nine arrivals (sheet, key, book, practise, scales-no3, none, from inside drills, `sheet-` alone, a bad `key-<x>`) at 390 and 1280, before and after: exactly one `scale_finder_open` each, the values in the table above; no page errors, no sideways scroll. Screenshots before / after pixel-identical at 390 and 1280.

## Re-guarded 15 Dec 2026 (nightly run)
drills.src.html changed after 14 Dec: b7a14e1 (the January plan run, 15 Dec 21:01 Sydney: house rooms follow the Handbook). The old guard (277f242's fae95812…) no longer matched, so apply.sh stopped.
patch.py is unchanged (its one replacement still matches exactly once). New guards: src 25233cb0… (b7a14e1's) → patched 3e0736c0…; build app 7f85c9c6…, html 4c552d69…. The unpatched source builds byte for byte to the committed drills.app.js (3ad2344c…) and drills.html (efcfc1cc…).
Checks (cloud Chromium, 15 Dec): tests/t.js 36 / 36 OK (nine arrivals at 390 and 1280, before and after, values as in the table); screenshots before / after pixel-identical at 390 and 1280. apply.sh tried on a scratch git copy: commits the three drills files once, a second run stops.
Why it matters now: the 28 key pages are OPEN since 15 Dec (876394b) and their Scale finder link carries ?from=key-<slug>; until this is applied those arrivals count as 'direct'.

## Re-guarded 21 Dec 2026 (scheduled run, the Director's note)
On 21 Dec she applied the shelves kit first (2674b08, 10:20 Sydney), so this apply.sh stopped (it expected b7a14e1's 25233cb0…).
patch.py is unchanged (its one replacement still matches exactly once in 2674b08's source). New guards: src 44569517… (2674b08's) → patched a5d0c55c…; build app b0b14661…, html 090981b0… (v=ddc17bac1d). The unpatched source builds byte for byte to the committed drills.app.js (8ce2e1bf…) and drills.html (b608a9f4…) (built in the Mac's Linux shell, node 22).
Checks (cloud Chromium, 21 Dec): tests/t.js 36 / 36 OK (nine arrivals at 390 and 1280, before and after, values as in the table); screenshots before / after pixel-identical at 390 and 1280. apply.sh tried on a scratch git copy: commits the three drills files once (built md5s equal the tested ones), a second run stops. `out0/` and `out/` now hold the 21 Dec before / after builds.

## To apply (hers)
`bash _workspace/dollhouse/sf-from-1214/apply.sh`, then push. It stops unless drills.src.html is 2674b08's.
If another drills change lands first, a run re-guards this script.

## Note for the Director
A tap on a key page's Scale finder link already sends the key page's own `scale_finder_open` {key} (7caf7de); the Scale finder then sends its arrival event (`from: 'key'`). Same event name, two meanings: count arrivals with `from`, clicks with `key`; never add the two.
Untracked test builds `out/`, `out0/` (~35 MB) and `t.tgz`: removable with her yes.
