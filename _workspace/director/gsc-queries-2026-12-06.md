# Search Console queries, last 3 months (read 6 Dec 2026, nightly rooms run, Library)

Source: Search Console, property https://thepianobutler.com/, Performance > Search results, "Last 3 months" = 4 Sep to 3 Dec 2026, web search, Queries tab. Read only in her Chrome; nothing was changed in Search Console and no file was downloaded.

## Totals for the period (Search Console's own cards)
- Clicks about 1,150 · impressions about 46,800 (the cards round: "1.15천", "4.68만") · average CTR 2.4% · average position 7.6.

## The file
- `gsc-queries-2026-12-06.csv`: the top 200 queries by clicks, then impressions (every query with 8 or more impressions), copied from the page table and checked byte for byte against the page (SHA-256 of the table text in the browser = SHA-256 of this file).
- The table holds 1,000 rows at most. The other 800 rows each have 0 clicks and 3 impressions or fewer. For the full 1,000 rows, the "Export" button at the top right of that page downloads them (her click; a nightly run does not download files).
- Search Console hides rare queries: the 1,000 rows carry 178 of the 1,150 clicks and 13,025 of the 46,800 impressions.

## Topics across all 1,000 rows (counted by word match in the browser, same day)
| Topic (words matched) | Queries | Clicks | Impressions |
|---|---|---|---|
| Diploma (frsm, lrsm, lmus, amus, atcl, ltcl, ftcl, arsm, diploma) | 184 | 122 | 10,330 |
| Repertoire / pieces / list / syllabus | 345 | 144 | 8,891 |
| ABRSM | 213 | 18 | 1,213 |
| Trinity | 136 | 12 | 1,146 |
| AMEB | 78 | 26 | 881 |
| Theory words (ledger line, clef, interval, key/time signature, rhythm, staff) | 14 | 0 | 64 (almost all "ledger line") |
| Free / printable / worksheet | 6 | 1 | 25 |
| Scales or arpeggios | 1 | 0 | 2 |
| Aural / ear training / sight-singing | 1 | 0 | 2 |
| Chords, sight-reading, practice diary | 0 | 0 | 0 |
| "piano butler" (the name) | 2 | 4 | 8 |

## What this measures (and what it does not)
- Measured: in these 3 months, the people Google shows the site to search for exam repertoire lists, mostly diplomas. Search for scales, aural, theory or practice diaries reaching this site is close to zero (2, 2, 64 and 0 impressions).
- Not measured: whether those searchers would use a scales book or Learn. Searches only show what the site already ranks for; there is no public page about scales, aural or theory yet, so no search could reach one. `download` and `who_am_i` (measuring kit) answer the first question after opening.
