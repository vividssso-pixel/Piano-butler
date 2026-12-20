#!/bin/bash
# The reference shelf kit (Director's note 19 Dec 17:34): (A) the number in the header of the three OPEN sheets (REFERENCE 01 to 03: 3 PDFs, 6 pictures),
# (B) the six groups and the order of the reference sheets on Books & Sheets. It opens nothing. Run once, then push.
# Commits only the files it changes; does not push. Stops before changing anything if a file is not as expected.
cd "$(dirname "$0")/../.." || exit 1
echo "This kit is now part of _workspace/open-shelf-1220/apply.sh: please run that one. Nothing done."; exit 1
K=_workspace/ref-shelf-1219; FILES=$(awk '{print $2}' $K/md5-after.txt)
[ -z "$(git status --porcelain --untracked-files=no -- printables.html $FILES)" ] || { echo "STOP: one of the files has changes that are not committed yet. Nothing done."; exit 1; }
sheets() { python3 - "$K" "$1" <<'P'
import hashlib,sys,shutil
K,go=sys.argv[1],sys.argv[2]=='go'; md=lambda f:hashlib.md5(open(f,'rb').read()).hexdigest()
rd=lambda n:{f:h for h,f in (l.split() for l in open(f'{K}/{n}'))}
old,new=rd('md5-before.txt'),rd('md5-after.txt'); todo=[]
for f in new:
    if md(f'{K}/out/{f}')!=new[f]: sys.exit(f'STOP: the kit itself is damaged: {f}')
    h=md(f)
    if h==new[f]: continue
    if h!=old[f]: sys.exit(f'STOP: {f} has changed since this kit was made.')
    todo.append(f)
if go:
    for f in todo: shutil.copyfile(f'{K}/out/{f}',f)
P
}
sheets look || { echo "Nothing done."; exit 1; }
python3 $K/shelf.py . || { echo "Nothing done."; exit 1; }
sheets go || { echo "Nothing committed."; exit 1; }
F=$(git diff --name-only -- printables.html $FILES)
[ -n "$F" ] || { echo "Already applied."; exit 0; }
git add -- $F && git commit -q -m "Reference shelf: six groups in order on Books & Sheets; the number in the header of the three open sheets (Director's note 19 Dec 17:34; kit _workspace/ref-shelf-1219)" -- $F
for l in .git/*.lock; do [ -f "$l" ] && mv "$l" ".git/stale-$(basename "$l")-$(date +%s)"; done
git log -1 --oneline; echo "Done. Next: git push"
