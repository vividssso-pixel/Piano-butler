# Open three piece pages (prepared 21 Dec 2026, NOT applied)

**DO NOT RUN YET.** Her 21 Dec 13:11: how the piece pages open (all at once, a preview-style opening, a few first) is decided first. This kit is one of those options (a few first); the Director brings it to her with the others. If another way is chosen, leave this folder unused.

The Director's note of 21 Dec 11:52: one opening kit for Für Elise, Minuet in F (K. 2) and Gymnopédie No. 1, each with its practice page. She runs it: `bash _workspace/piece-analysis-1215/open-1221/apply.sh`, then `git push`.

What it changes (9 files, one commit, nothing pushed):
- the six pages `analysis/{beethoven-fur-elise,mozart-minuet-f-major-k2,satie-gymnopedie-1}{,-practice}.html`: robots `noindex, nofollow` -> `index, follow`; the GA flag `held=true` -> `false`;
- `onepage/open.json`: the three slugs, so a rebuild from the generator gives the same open pages (checked: rebuild = kit, byte for byte);
- `sitemap.xml`: six lines with the day she runs it (105 -> 111 addresses; parses);
- `practise.html` (Learn & Practise): one line above "New tools are added here": "Piece by piece, with our own score and sound: Für Elise · Mozart, Minuet in F · Satie, Gymnopédie No. 1".

Guards: md5 of all nine files before (any change since 21 Dec 13:4x Sydney stops it; then a run makes the lists again with `kit.py lists . <tmp>`); each replacement must match exactly once;
every page of ours the six pages and the new line link to must be open (today: the practice/analysis pairs and `printables/cadences-and-non-chord-notes.html`, open since 26f3460); nothing
is copied unless the result equals md5-after. A second run says "Already applied". Tested on a scratch git copy: one commit of 9 files; second run "Already applied".
After a commit it moves git's leftover .lock files aside (as every kit here does): run it when no other git is working in the folder.
Not opened: analysis/index.html (lists held pages), the other pieces. Rec. a picture card on Learn & Practise later, once more pieces are open.
