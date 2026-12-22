# Composer links on the repertoire list pages (23 Dec 2026)

Her 23 Dec 00:21 "계속 잔처리 부탁해". The composer's name on every list page opens Wikipedia; some keys opened a namesake
(Lindley Evans -> the actor Luke Evans, M. Isaacs -> a mathematician, D. Holland -> a jazz bassist) or a page that does not exist.

- `links.py <repo> --write --with-g5`: 254 links on 34 pages, plus CertP's "HILL, M." -> Mirrie_Hill (it opened Alfred_Hill). Only COMPOSER_LINKS lines change.
- Every target title was checked with Wikipedia's API in Chrome (exists, right description).
- People with no English Wikipedia page get a Wikipedia search with their name, as the pages already do. Where the first name is not certain
  (Durham, Bowman, Keane, Smith, Terry, Pearson, Brown, Pollard, Eagles, Gibson, Miller and others) the search has the surname only.
- `G5/data_g5_leisure.js`: CHUA, S. Singaporean -> Australian (CLAUDE.md, Key Composer Facts); the G5 page already said so.
- Not changed: `g8-preview`; keys that no row uses.
