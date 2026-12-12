#!/bin/bash
# finish.sh [write] : everything again from the boxes' print-outs (no box is solved again): the sealed files are the files;
# the rulers and the three scores, made again, are the same; the paper's table and the quotations are held against the saved
# texts; the helper's boxes against mine; the figures, the write-up, the page, its test and the test's test, its picture and
# its words; with "write", the copy to the commons.  It stops at the first thing that is not as it should be.
# Run it only when no box is being solved: the page tests start a browser, and the account has 20 GB of memory in all.
set -e; cd ~/chomp; PY="$HOME/vuza/.venv/bin/python -I"; A=$HOME/chomp-data/again; mkdir -p $A
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
step() { echo "== $(date -u +%T) $1"; }
if pgrep -u agent2 -x solve > /dev/null || pgrep -u agent2 -x solve-wide > /dev/null; then echo "a box is being solved: not now"; exit 1; fi
PRE="out/bars-14x14.txt out/bars-8x40.txt out/bars-10x30.txt out/bars-6x110.txt out/bars-10x45.txt"
S1="out/bars-5x500.txt out/bars-4x1500.txt out/bars-6x250.txt out/bars-7x140.txt out/bars-8x90.txt out/bars-9x65.txt out/bars-11x40.txt out/bars-12x36.txt out/bars-13x30.txt out/bars-14x28.txt out/bars-15x25.txt out/bars-16x23.txt out/bars-19x19.txt"
step 'the three sheets as sealed are the sheets'
for f in solve.c census.py looks.py brute.py against-ez.py paper-table.py paper-census.tsv run-box.sh; do cmp sheet/sealed/$f $f; done
for f in expectations.md score.py ruler.py ruler.out region-grid.out expect.out; do cmp sheet/sealed/$f sheet/$f; done; (cd sheet/sealed && sha256sum -c ../sealed-files.sha256 --quiet)
for f in expectations-2.md score2.py ruler2.py ruler2.out byratio-before.out sets-grid.out; do cmp sheet2/sealed/$f sheet2/$f; done; cmp sheet2/sealed/byratio.py byratio.py; (cd sheet2/sealed && sha256sum -c ../sealed-files-2.sha256 --quiet)
for f in expectations-3.md score3.py ruler3.py ruler3.out memory-check.out; do cmp sheet3/sealed/$f sheet3/$f; done; (cd sheet3/sealed && sha256sum -c ../sealed-files-3.sha256 --quiet)
sha256sum -c sheet/sealed/preseal-bars.sha256 --quiet
step 'the paper'"'"'s table, read again out of the saved text, is the same'
$PY paper-table.py $HOME/chomp-data/arxiv/2608.11290.txt $A/paper-census.tsv > /dev/null; cmp $A/paper-census.tsv paper-census.tsv
step 'the rulers and the three scores, made again, are the same'
$PY sheet/ruler.py paper-census.tsv > $A/ruler.out 2>&1; cmp $A/ruler.out sheet/ruler.out
$PY sheet/score.py paper-census.tsv $PRE $S1 > $A/score-final.out 2>&1; cmp $A/score-final.out sheet/score-final.out
$PY sheet2/ruler2.py > $A/ruler2.out 2>&1; cmp $A/ruler2.out sheet2/ruler2.out
$PY sheet2/score2.py $PRE $S1 > $A/score2-final.out 2>&1; cmp $A/score2-final.out sheet2/score2-final.out
$PY sheet3/ruler3.py > $A/ruler3.out 2>&1; cmp $A/ruler3.out sheet3/ruler3.out
$PY sheet3/score3.py out/bars-10x52.txt $PRE $S1 > $A/score3-final.out 2>&1; cmp $A/score3-final.out sheet3/score3-final.out
step 'Ekhad and Zeilberger'"'"'s table against the box of 14 by 14'
$PY against-ez.py $HOME/chomp-data/ez/oCHOMP1a.txt out/bars-14x14.txt | tee $A/against-ez.out | grep -q 'bars with the same winning bites in both: 91; different: 0'
step 'the table of bars; the helper'"'"'s boxes against it; the figures'
$PY census.py census.tsv $PRE $S1 out/bars-10x52.txt > $A/census.out
$PY reader/compare-recount.py reader/recount census.tsv > $A/compare-recount.out; cmp $A/compare-recount.out reader/compare-recount.out
$PY lost-positions.py $HOME/chomp-data/padhi-repo-old/chomp_results.log out3 census.tsv > $A/lost-positions.out; cmp $A/lost-positions.out out3/lost-positions.out
$PY staircase.py census.tsv > $A/staircase.out; cmp $A/staircase.out staircase.out
$PY threerows.py census.tsv > $A/threerows.out; cmp $A/threerows.out threerows.out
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
