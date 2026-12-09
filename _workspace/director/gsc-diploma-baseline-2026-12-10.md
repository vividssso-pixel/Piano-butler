# Diploma list pages: Search Console baseline (read 10 Dec 2026, 04:50 Sydney)

Source: Search Console, property https://thepianobutler.com/ (URL prefix), read only in Sohyun's Chrome by the nightly rooms run.
Range: last 28 days as Search Console shows it, **10 Nov to 7 Dec 2026**. Filter: exact page. Whole site in the same range: 600 clicks, 26.2k impressions, CTR 2.3%, position 7.8.
Queries: the first rows of Search Console's query table for that page (sorted by clicks, then impressions), not all rows.
Change made after this baseline: the Library commit of 10 Dec that adds `_workspace/seo-intro-diplomas-1210.py` (`git log -- _workspace/seo-intro-diplomas-1210.py`). **Re-check 4 weeks after her push**, same filters.

| Page | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| ATCL `Trinity/Diploma/piano-repertoire_trinity_atcl.html` | 31 | 3,063 | 1.0% | 6.3 |
| LRSM `ABRSM/Diploma/piano-repertoire_abrsm_lrsm.html` | 38 | 2,218 | 1.7% | 6.3 |
| LTCL `Trinity/Diploma/piano-repertoire_trinity_ltcl.html` | 17 | 1,840 | 0.9% | 7.7 |
| FRSM `ABRSM/Diploma/piano-repertoire_abrsm_frsm.html` | 19 | 1,450 | 1.3% | 6.3 |
| AMusA `AMusA/piano-repertoire_amusa.html` | 80 | 1,299 | 6.2% | 4.9 |
| LMusA `LMusA/piano-repertoire_lmusa.html` | 66 | 1,142 | 5.8% | 6.5 |
| CertP `CertP/piano-repertoire_certp.html` | 24 | 578 | 4.2% | 6.4 |
| FTCL `Trinity/Diploma/piano-repertoire_trinity_ftcl.html` | 7 | 481 | 1.5% | 12.3 |

(LTCL, FRSM shown by Search Console as 1.84천 / 1.45천: rounded to tens.)

## Top queries per page (query · clicks · impressions · CTR · position)

**ATCL** (64 queries): atcl piano syllabus 5 · 454 · 1.1% · 4.7 / atcl piano syllabus 2026 4 · 70 · 5.7% · 2.7 / atcl piano 1 · 204 · 0.5% · 7.7 / atcl syllabus 1 · 80 · 1.2% · 6.2 / trinity atcl piano syllabus 1 · 57 · 1.8% · 4.4 / also: ltcl piano syllabus 0 · 111 · 7.4; atcl piano repertoire list 0 · 72 · 5.2; atcl repertoire list 0 · 67 · 7.8
**LRSM** (53): lrsm piano repertoire list 5 · 327 · 1.5% · 3.8 / lrsm piano repertoire 2 · 32 · 6.2% · 4.6 / lrsm piano syllabus 1 · 249 · 0.4% · 7.3 / lrsm piano 1 · 78 · 1.3% · 7.1 / lrsm repertoire list 1 · 69 · 1.4% · 6.1 / also: lrsm 0 · 53 · 9.9
**LTCL** (66): ltcl piano syllabus 2 · 250 · 0.8% · 5.4 / ltcl piano 2 · 60 · 3.3% · 7.7 / trinity ltcl piano syllabus 2 · 36 · 5.6% · 5.0 / ltcl syllabus 2 · 36 · 5.6% · 6.9 / ltcl piano repertoire list 0 · 45 · 0% · 4.6 / also: trinity piano diploma syllabus 0 · 32 · 6.0
**FRSM** (40): frsm piano repertoire list 5 · 221 · 2.3% · 4.2 / frsm 1 · 20 · 5% · 12.5 / abrsm frsm piano repertoire list 1 · 6 / frsm piano 0 · 75 · 0% · 7.8 / frsm repertoire list 0 · 51 · 0% · 6.7 / also: abrsm diploma repertoire list 0 · 28 · 7.8
**AMusA** (44): amusa piano syllabus 4 · 19 · 21.1% · 2.9 / amusa piano pieces 2 · 11 · 18.2% · 2.6 / amusa piano pieces list 2 · 2 / amusa piano 0 · 77 · 0% · 8.0 / amusa 0 · 42 · 0% · 10.5 / also: amus piano 0 · 21 · 8.0
**LMusA** (32): lmusa piano 2 · 49 · 4.1% · 5.7 / lmusa 1 · 224 · 0.4% · 8.2 / ameb piano syllabus 1 · 15 / lmusa ameb 0 · 45 · 0% · 9.0 / ameb lmusa 0 · 16 · 0% · 6.2 / also: lmus ameb 0 · 13 · 9.5
**CertP** (25): ameb certificate of performance piano 1 · 4 · 9.5 / ameb certificate of performance 0 · 5 · 7.2 / the rest 1-2 impressions each
**FTCL** (23): ftcl syllabus 1 · 2 / ftcl diploma 1 · 1 / ftcl piano repertoire list 0 · 36 · 0% · 5.0 / ftcl piano syllabus 0 · 27 · 0% · 7.4 / ftcl repertoire list 0 · 11 · 8.5

## What the numbers say (measured) and what was done
- The low-CTR pages (ATCL, LTCL, LRSM, FRSM, FTCL: 0.9-1.7%) sit at average positions 6-8 for their main queries ("atcl piano syllabus" 4.7, "lrsm piano syllabus" 7.3, "ltcl piano syllabus" 5.4); the AMEB diploma pages are at 4.9-6.5 with 4-6% CTR.
- Every top query is already covered by the page's title and description (a36ee04, 1 Nov), so titles and descriptions were kept. One description fixed for a fact: CertP said "45-minute recital programme"; the AMEB Piano Syllabus 2026 gives a 25-35 minute program in a 45-minute exam.
- Added to each page: a short section answering "syllabus" searches with the exam's programme rules from the board's own PDF on the Mac (timing, list rules, memory, other units), the list's counts read from the page itself, and links between related diplomas and to the board's Grade 8 (`_workspace/seo-intro-diplomas-1210.py`).
- Inference, not measured: whether this moves position or CTR. Measure 4 weeks after her push with the same filters.
