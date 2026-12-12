#!/bin/bash
# Put the cream covers on the three OPEN Scales PDFs (her 12 Dec 21:08) and update their page counts.
# Run from anywhere: bash ~/Desktop/Piano\ Butler/_workspace/book-covers-1212/apply_scales.sh   (then look, then git push)
# Stops unless the live files are still the ones these were made from.
set -e
cd "$(dirname "$0")/../.."
H=_workspace/book-covers-1212
m(){ md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
ok=1
chk(){ [ "$(m "$1")" = "$2" ] || { echo "STOP: $1 changed since 12 Dec (expected $2)"; ok=0; }; }
chk printables/pdf/scales-major.pdf 3635d6b8f58274a5b32e0fb1b6828300
chk printables/pdf/scales-minor.pdf 22fe6924425ad4de28ddddae2af19de0
chk printables/pdf/scales.pdf 7874d48141a6dc74b2bcef61be8e6295
grep -q 'the whole book, 37 pages' printables/scales.html || { echo "STOP: scales.html text changed"; ok=0; }
grep -q 'all 12 majors · 15 pages' printables/scales.html || { echo "STOP: scales.html text changed"; ok=0; }
grep -q 'all 12 minors · 23 pages' printables/scales.html || { echo "STOP: scales.html text changed"; ok=0; }
grep -q 'Major · 15 pages, both hands' printables.html || { echo "STOP: printables.html text changed"; ok=0; }
grep -q 'Minor · 23 pages, both hands' printables.html || { echo "STOP: printables.html text changed"; ok=0; }
[ $ok = 1 ] || exit 1
for n in scales-major scales-minor scales; do cp "$H/scales/$n.pdf" printables/pdf/$n.pdf; done
python3 - <<'P'
import pathlib
p=pathlib.Path('printables/scales.html'); s=p.read_text()
s=s.replace('the whole book, 37 pages','the whole book, 39 pages').replace('all 12 majors · 15 pages','all 12 majors · 17 pages').replace('all 12 minors · 23 pages','all 12 minors · 25 pages'); p.write_text(s)
p=pathlib.Path('printables.html'); s=p.read_text()
s=s.replace('Major · 15 pages, both hands','Major · 17 pages, both hands').replace('Minor · 23 pages, both hands','Minor · 25 pages, both hands'); p.write_text(s)
P
S="Claude outputs/Books - latest/Whole books (later)"
for n in scales-major scales-minor scales; do [ -f "$S/$n.pdf" ] && mv -n "$S/$n.pdf" "$S/$n.bak-1212-before-cream-covers.pdf" && cp "$H/scales/$n.pdf" "$S/$n.pdf"; done
git add printables/pdf/scales-major.pdf printables/pdf/scales-minor.pdf printables/pdf/scales.pdf printables/scales.html printables.html
git commit -q -m "Library: cream front and back covers on the three Scales PDFs (her 12 Dec 21:08: shelf card = PDF cover); page counts 17, 25, 39" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5E1gZVFXwBzroH4eUz"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
git log -1 --format='%h %s'
echo "Done. Look at printables/scales.html, then: git push"
