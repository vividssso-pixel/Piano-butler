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

## To apply (hers)
`bash _workspace/dollhouse/sf-from-1214/apply.sh`, then push. It stops unless drills.src.html is 277f242's.
If another drills change lands first, a run re-guards this script.

## Note for the Director
A tap on a key page's Scale finder link already sends the key page's own `scale_finder_open` {key} (7caf7de); the Scale finder then sends its arrival event (`from: 'key'`). Same event name, two meanings: count arrivals with `from`, clicks with `key`; never add the two.
Untracked test builds `out/`, `out0/` (~35 MB) and `t.tgz`: removable with her yes.
