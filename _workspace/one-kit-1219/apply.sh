#!/bin/bash
# ONE kit (her 19 Dec 16:43, 17:03-17:07): (A) no page number on one-page sheets, (B) three reference sheets open, (C) the Scales cards on two lines.
# Run once, then push. Commits only the files it changes; does not push. Stops before changing anything if a file is not as expected.
cd "$(dirname "$0")/../.." || exit 1
K=_workspace/one-kit-1219; FILES=$(awk '{print $2}' $K/md5-after.txt)
[ -z "$(git status --porcelain --untracked-files=no -- printables.html printables-groups-preview.html sitemap.xml 'printables/*.html' $FILES)" ] || { echo "STOP: one of the files has changes that are not committed yet. Nothing done."; exit 1; }
# A, file by file: a sheet that is not the one this kit was made from is left as it is (another run may have rebuilt a held one)
sheets() { python3 - "$K" "$1" <<'P'
import hashlib,sys,shutil
K,go=sys.argv[1],sys.argv[2]=='go'; md=lambda f:hashlib.md5(open(f,'rb').read()).hexdigest()
rd=lambda n:{f:h for h,f in (l.split() for l in open(f'{K}/{n}'))}
old,new=rd('md5-before.txt'),rd('md5-after.txt'); todo=[]; left=[]
for f in new:
    if md(f'{K}/out/{f}')!=new[f]: sys.exit(f'STOP: the kit itself is damaged: {f}')
    h=md(f)
    if h==new[f]: continue
    (todo if h==old[f] else left).append(f)
for f in left: print('left as it is (changed since this kit was made):',f)
if go:
    for f in todo: shutil.copyfile(f'{K}/out/{f}',f)
P
}
sheets look >/dev/null || { echo "Nothing done."; exit 1; }
# B and C are tried on a copy first
T=$(mktemp -d); mkdir "$T/printables"; cp printables.html printables-groups-preview.html sitemap.xml "$T/"; cp printables/*.html "$T/printables/"
for R in "$T" .; do
  python3 _workspace/scales-cards-1219/patch.py "$R" && python3 _workspace/open-sheets-1219/open.py "$R" staff-and-clefs notes-rests-and-rhythm time-signatures-chart || { echo "Nothing committed."; exit 1; }
done > "$T/log" || { cat "$T/log"; exit 1; }
sheets go || { echo "Nothing committed."; exit 1; }
F=$(git diff --name-only -- printables.html printables-groups-preview.html sitemap.xml 'printables/*.html' $FILES)
[ -n "$F" ] || { echo "Already applied."; exit 0; }
git add -- $F && git commit -q -m "Open three reference sheets; no page number on one-page sheets; the Scales cards on two lines (her 19 Dec 16:43, 17:03-17:07; kit _workspace/one-kit-1219)" -- $F
for l in .git/*.lock; do [ -f "$l" ] && mv "$l" ".git/stale-$(basename "$l")-$(date +%s)"; done
git log -1 --oneline; git show --stat --format= HEAD | tail -1; echo "Done. Next: git push"
