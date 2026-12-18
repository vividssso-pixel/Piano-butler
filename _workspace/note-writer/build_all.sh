#!/bin/bash
# fit then print one book in one edition: build_all.sh N names label
n=$1; nm=$2; lab=$3
python3 fit.py $nm $n > /tmp/fit-$n-$nm.log 2>&1 || { echo "FAIL $n $nm"; tail -5 /tmp/fit-$n-$nm.log; exit 1; }
grep -E "still|sticking" /tmp/fit-$n-$nm.log | tr '\n' ' '
google-chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf="Note Writer Book $n ($lab).pdf" "file:///home/claude/nw/book$n.html" 2>/dev/null
cp book$n-answers.json answers-$n-$nm.json 2>/dev/null
echo " -> $n $lab ok"
