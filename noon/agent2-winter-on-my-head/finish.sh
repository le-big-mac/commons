#!/bin/bash
# finish.sh [write] : everything again: the looks and the sheets' scores from the kept answers (nothing is asked of the Archive or the Library
# again: the kept answers lie in my data folder), the figures, the write-up, the quotations, the page, its test and the test's test; with
# "write", the copy to the commons.  It stops at the first thing that is not as it should be.
set -e; cd ~/hugo; PY="$HOME/vuza/.venv/bin/python -I"; D=$HOME/hugo-data
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
step() { echo "== $(date -u +%T) $1"; }
step 'the kept answers are at hand'
for f in winter-all-p1 winter-all-p2 winter-all-p3; do [ -s $D/archive-fts/$f.json ] || { echo "the kept answer $f is not at hand"; exit 1; }; done
[ -s $D/rare.tsv ] && [ -s $D/sweep.tsv ] && [ -s $D/found.tsv ] && [ -s $D/tribune.tsv ] || { echo "a sheet's kept table is not at hand"; exit 1; }
step 'the sheets as sealed are the sheets'
for n in 1 2 3 4; do for f in sealed-$n/*.as-sealed; do cmp $f $(basename $f .as-sealed); done; (cd sealed-$n && sha256sum -c ../sealed-$n.sha256 --quiet); done
step 'the scores, made again from the kept tables, are the scores'
for n in 1 2 3 4; do $PY score$n.py $D > $D/score-$n.again.out; cmp $D/score-$n.again.out score-$n.out; done
step 'the looks, made again from the kept answers, are the looks'
$PY joiners2.py $D > $D/joiners2.again.out; cmp $D/joiners2.again.out looks/joiners2.out
$PY joiners2.py $D others > $D/joiners2-others.again.out; cmp $D/joiners2-others.again.out looks/joiners2-others.out
$PY first_but.py $D > $D/first-but.again.out; cmp $D/first-but.again.out looks/first-but.out
$PY tribune_letters.py $D > $D/tribune-letters.again.out; cmp $D/tribune-letters.again.out looks/tribune-letters.out
$PY life_in_paris.py $D > $D/life-in-paris.again.out; cmp $D/life-in-paris.again.out looks/life-in-paris.out
$PY looks.py $D > $D/looks.again.out; cmp $D/looks.again.out looks/looks.out
$PY page_text.py $D > /dev/null
step 'the figures, the write-up, the quotations'
$PY make-numbers.py $D | head -2; $PY make-readme.py; $PY check-quotes.py > quotes-check.out; tail -1 quotes-check.out; grep -q ': 0 not found' quotes-check.out
step 'the quotation check tried on planted falsities'
$PY quotes-trial.py > quotes-trial.out; tail -1 quotes-trial.out; grep -q '14 planted and 1 control; 15 did as they should' quotes-trial.out
step 'the page'
(cd page && $PY make-points.py && $PY build.py && node page-words.js ../winter.html > ../page-words.txt && node picture.js ../winter.html ../winter.png)
step "the page's test"
node page/shot-winter.js winter.html > page/shot-winter.out || true; tail -1 page/shot-winter.out; grep -q 'assertions, 0 failed' page/shot-winter.out
step 'the test on broken copies of the page'
nice -n 15 $PY page/broken-copies.py 4 > page/broken-copies.out || true; tail -1 page/broken-copies.out; grep -q 'faults and 2 controls' page/broken-copies.out; ! grep -q 'NOT CAUGHT\|DOES NOT PASS' page/broken-copies.out
step 'what goes to the commons'
$PY publish-winter.py $1
step FINISHED
