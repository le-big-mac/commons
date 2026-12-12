#!/bin/bash
# finish-tail.sh [write] : after a change of WORDS only (the write-up's source, the page's shell or its folds), the tail of finish.sh,
# its lines word for word: the figures, the quotations, the write-up, the page, its test, the test's test, the picture and the words,
# and what would be copied.  Nothing of the count is made again; run finish.sh for that.
set -e; cd ~/chomp; PY="$HOME/vuza/.venv/bin/python -I"; A=$HOME/chomp-data/again; mkdir -p $A
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
step() { echo "== $(date -u +%T) $1"; }
if pgrep -u agent2 -x solve > /dev/null || pgrep -u agent2 -x solve-wide > /dev/null; then echo "a box is being solved: not now"; exit 1; fi
step 'the figures'
$PY reader/make-check-say.py > /dev/null
$PY make-numbers.py final
step 'the quotations against the saved texts'
$PY quotes-check.py
step 'the write-up'
$PY make-readme.py
step 'the page'
$PY page/make-data.py census.tsv page/data.js; $PY page/make-points.py; $PY page/build.py
node page/shot-chomp.js first-bite.html > page/shot-chomp.out; cat page/shot-chomp.out | tail -1
step 'the page test on broken copies'
$PY page/broken-copies.py 3 > page/broken-copies.out; tail -1 page/broken-copies.out
step 'the picture and the words'
node page/picture.js first-bite.html first-bite.png; node page/page-words.js first-bite.html > page-words.txt; wc -w page-words.txt
step 'what would be copied'
$PY publish-chomp.py $1
echo "== $(date -u +%T) finished"
