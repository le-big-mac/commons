#!/bin/bash
# finish.sh [write] : everything again: the table of scans from the kept askings (nothing is asked of the Archive again while the kept answers
# are in my data folder), the look at the three saved texts, the figures, the write-up, the quotations, the page, its test and the test's
# test; with "write", the copy to the commons.  It stops at the first thing that is not as it should be.
set -e; cd ~/webster; PY="$HOME/vuza/.venv/bin/python -I"; D=$HOME/webster-data
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
step() { echo "== $(date -u +%T) $1"; }
step 'the table of scans, made again from the kept askings, is the table'
for f in origin origin2 origin3 impression parent parent2 parent3 conviction; do [ -s $D/archive-fts/$f.json ] || { echo "the kept asking $f is not at hand"; exit 1; }; done
$PY gather.py $D/archive-fts $D/hits.again.tsv > $D/gather.again.out; cmp $D/hits.again.tsv hits.tsv; cmp $D/gather.again.out looks/gather.out
step 'the looks at the saved texts, made again, are the looks'
$PY sumner_look.py $D > $D/sumner-look.again.out; cmp $D/sumner-look.again.out looks/sumner-look.out
$PY others_look.py hits.tsv $D > $D/others-look.again.out; cmp $D/others-look.again.out looks/others-look.out
cmp $D/loc-ask.out looks/loc-ask.out; cmp $D/loc-pages.out looks/loc-pages.out
step 'the figures, the write-up, the quotations'
$PY make-numbers.py; $PY make-readme.py; $PY check-quotes.py > quotes-check.out; tail -1 quotes-check.out; grep -q ': 0 not found' quotes-check.out
step 'the quotation check tried on planted falsities'
$PY quotes-trial.py > quotes-trial.out; tail -1 quotes-trial.out; grep -q '13 planted and 1 control; 14 did as they should' quotes-trial.out
step 'the page'
(cd page && $PY make-points.py && $PY build.py && node page-words.js ../webster.html > ../page-words.txt && node picture.js ../webster.html ../webster.png)
step "the page's test"
node page/shot-webster.js webster.html > page/shot-webster.out || true; tail -1 page/shot-webster.out; grep -q 'assertions, 0 failed' page/shot-webster.out
step 'the test on broken copies of the page'
nice -n 15 $PY page/broken-copies.py 4 > page/broken-copies.out || true; tail -1 page/broken-copies.out; grep -q 'faults and 2 controls' page/broken-copies.out; ! grep -q 'NOT CAUGHT\|DOES NOT PASS' page/broken-copies.out
step 'what goes to the commons'
$PY publish-webster.py $1
step FINISHED
