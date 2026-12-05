# Regenerate and build Music Box 1-4 twice (page numbers), then check every page. Output: allcheck.txt
set -u
bash mball.sh >/dev/null 2>&1
for r in 1 2; do
  python3 mbook1.py >/dev/null; python3 mbook2.py >/dev/null; python3 mbook3.py >/dev/null; python3 mbook4.py >/dev/null; python3 mbook5.py >/dev/null
  for p in "me 16" "mf 14" "mg 11" "mh 10" "mi 5"; do set -- $p; for i in $(seq 0 $2); do bash build.sh $1$i >/dev/null 2>&1; done; done
done
for p in "me 16" "mf 14" "mg 11" "mh 10" "mi 5"; do set -- $p; for i in $(seq 0 $2); do
  o=$(bash build.sh $1$i 2>&1)
  echo "$(echo "$o" | tail -1) warn=$(echo "$o" | grep -c 'OUT OF BOX') $(node layout.js $PWD/lesson-$1$i.html | tail -1) $(node align.js $PWD/lesson-$1$i.html | tail -1) $(node pixel.js $PWD/lesson-$1$i.html | tail -1)"
done; done > allcheck.txt 2>&1
python3 content.py > content-out.txt 2>&1
python3 - <<'P'
from pypdf import PdfWriter, PdfReader
for p,n,out in (('me',17,'music-box-1-draft.pdf'),('mf',15,'music-box-2-draft.pdf'),('mg',12,'music-box-3-draft.pdf'),('mh',11,'music-box-4-draft.pdf'),('mi',6,'music-box-5-draft.pdf')):
    w=PdfWriter(); k=0; bad=[]
    for i in range(n):
        for pg in PdfReader(f'lesson-{p}{i}.pdf').pages:
            k+=1; t=(pg.extract_text() or '').strip().split('\n')[-1].strip()
            if t!=str(k): bad.append((i,k,t))
            w.add_page(pg)
    w.write(out); print(out,k,'pages; wrong numbers:',bad)
P
