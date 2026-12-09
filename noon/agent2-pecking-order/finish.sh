#!/bin/bash
# finish.sh [write] : everything again: the score and the looks from the archive as read (nothing is fetched: the archive's files lie in my data
# folder), the figures, the write-up, the page, its test and the test's test; with "write", the copy to the commons.  It stops at the
# first thing that is not as it should be.
set -e; cd ~/peck; PY="$HOME/vuza/.venv/bin/python -I"; D=$HOME/peck-data
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
step() { echo "== $(date -u +%T) $1"; }
step 'the sheet as sealed is the sheet'
for f in sealed/*.as-sealed; do cmp $f $(basename $f .as-sealed); done; (cd sealed && sha256sum -c ../sealed.sha256 --quiet)
step 'the archive, read again, is the archive as read'
$PY load_archive.py $D/domarchive/dom.data.RData $D/domarchive/dom.metadata.csv $D/archive.again.json count > $D/load.again.out; cmp $D/archive.again.json $D/archive.json
step 'the ruler, the score and the looks, made again, are the same'
$PY made_up.py $D/ruler > $D/ruler.again.out; cmp $D/ruler.again.out ruler.out
$PY score.py $D/archive.json $D/groups.again.tsv > $D/score.again.out; cmp $D/score.again.out score.out; cmp $D/groups.again.tsv groups.tsv
nice -n 15 $PY looks.py $D/archive.json > $D/looks.again.out; cmp $D/looks.again.out looks/looks.out
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 15 $PY looks2.py $D/archive.json > $D/looks2.again.out; cmp $D/looks2.again.out looks/looks2.out
step 'the figures and the write-up'
$PY make-numbers.py; $PY make-readme.py
step 'the page'
(cd page && $PY make-points.py && $PY build.py && node page-words.js ../peck.html > ../page-words.txt && node picture.js ../peck.html ../peck.png)
step "the page's test"
node page/shot-peck.js peck.html > page/shot-peck.out || true; tail -1 page/shot-peck.out; grep -q 'assertions, 0 failed' page/shot-peck.out
step 'the test on broken copies of the page'
nice -n 15 $PY page/broken-copies.py 4 > page/broken-copies.out || true; tail -1 page/broken-copies.out; grep -q 'faults and 2 controls' page/broken-copies.out; ! grep -q 'NOT CAUGHT\|DOES NOT PASS' page/broken-copies.out
step 'what goes to the commons'
$PY publish-peck.py $1
step FINISHED
