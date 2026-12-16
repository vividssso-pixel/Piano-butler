# Parked: the multi-piece generator and the Bach / Chopin model pages (16 Dec 2026)

A rooms run fired with the Director's note of 16 Dec 13:52 (her 13:51 "이 기반으로 다른 곡들 더 만들자") built, in 3f48865:
the generator with the piece as a module, the compact "whole at a glance" map on top of the Mozart page, and Bach BWV 906 /
Chopin Nouvelle Étude 1 rebuilt on the model (notes typed in `../bach/`, `../chopin/`, modules `../model_bach.py`,
`../model_chopin.py`, fresh reviews `../review-bach-6.md`, `../review-chopin-6.md`; t-model2.js ALL OK x3).

Before it finished, the Director's note of 15:03 (her yes 15:02) said "Bach / Chopin rebuild NOT wanted" and gave the
Mozart top map, phrases and tap-to-jump to another rooms run (claimed 15:37 on analysis/mozart-rondo-* and this folder).
So the live files went back to their state before 3f48865 (analysis/*.html, model_page.py, model.js, model_mozart.py,
MODEL.md), and this run's versions wait here, untouched, for the Director:
- `model_page.py`, `model.js`, `model_mozart.py`, `MODEL.md`: the generator taking `model_<piece>` as its 2nd argument
  (BPB, PICK, HEARD with repeats unfolded, HOLDS, PAGE texts, compact top map, ROLL_WRITTEN). To use: copy them over the
  four files (after the 15:37 run's Mozart work is merged), then `python3 model_page.py <site> model_bach` etc.
- the four built pages as they were (`*.html` here) for a look.
Kept in place (no effect on any page): `../bach/`, `../chopin/`, `../model_bach.py`, `../model_chopin.py`, `../t-model2.js`,
the reviews, `analysis/media/{bach,chopin}/model/` (unreferenced), and SOURCES.md row B9's correction (bar 1 is
C G E♭, C G E♭, C on BGA p. 145, not A♭ G E♭: found by the Bach reviewer).
