
**19 Dec, nightly run (08:10 Sydney): the 20 older template sheets fixed with fix-viewer-band.py.** The script as first written dropped the SECOND title's lines on a sheet with two titles
(cadences-and-melody, chromatic-and-transposition, form-and-texture, related-keys-and-modes, scales-and-intervals): its pattern needed a `/G3 gs` line the second title does not have. Now optional, and the script stops if a
pattern is left. The 23 sheets of e14d28e have one title each. `t-band.js` opens every page in view.html: the 20 old files fail it, the 20 new ones pass.
