#!/bin/bash
# finish.sh [write] : everything made again and held against the kept print-outs: the sealed files, the ruler and the score, the
# readings of today's sources against the saved papers, the first form of the sums, the reckoning, the blind readers' lists
# against my readings, the figures, the write-up, the quotations, the page, its tests, its picture and its words; then what
# would be copied to the shared folder (with "write": copied).  It stops at the first thing that is not as kept.
# Not made again here: the reading of the page pictures by eye (mine and the two blind readers'); the pictures are the Archive's.
set -e; cd ~/hales; PY="$HOME/vuza/.venv/bin/python -I"; A=$HOME/hales-scratch/again; rm -rf $A; mkdir -p $A
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
step() { echo "== $(date -u +%T) $1"; }
step 'the sealed files are the sheet'"'"'s, and the list has the posted fingerprint'
( cd sheet/sealed && sha256sum -c ../sealed-files.sha256 | grep -v ': OK$' || true ) | tee $A/sealed.out; test ! -s $A/sealed.out; test "$(sha256sum sheet/sealed-files.sha256 | cut -c1-64)" = "$(cat sheet/fingerprint.txt)"
for f in expectations.md score-h.py ruler-h.py ruler-h.out; do cmp sheet/$f sheet/sealed/$f; done; cmp sums.py sheet/sealed/sums.py; cmp sums.first.out sheet/sealed/sums.first.out
step 'the ruler, the first form of the sums, and the score again'
( cd sheet && $PY ruler-h.py > $A/ruler-h.out ); cmp $A/ruler-h.out sheet/ruler-h.out; tail -1 sheet/ruler-h.out
$PY sums.py > $A/sums.first.out; cmp $A/sums.first.out sums.first.out
( cd sheet && $PY score-h.py readings.tsv > $A/score-h.out ); cmp $A/score-h.out sheet/score-h.out; tail -2 sheet/score-h.out | head -1
step 'today'"'"'s figures again out of the saved papers (every quoted piece looked for in its source), against the readings as scored'
$PY sheet/make-readings-modern.py | grep -P '^(A1|S1|M1|M2|M3)\t' > $A/modern.tsv; grep -P '^(A1|S1|M1|M2|M3)\t' sheet/readings.tsv | cmp - $A/modern.tsv; wc -l < $A/modern.tsv
step 'the reckoning'
$PY reckon.py > $A/reckon.out; cmp $A/reckon.out reckon.out; grep 'stated sums' reckon.out; $PY reckon.py json | tail -1
$PY look-rest.py > $A/look-rest.out; cmp $A/look-rest.out look-rest.out; head -1 look-rest.out | cut -c1-120
step 'my readings of the pages against the two blind readers'"'"' lists'
$PY reader/compare-readers.py > $A/compare-readers.out; cmp $A/compare-readers.out reader/compare-readers.out; tail -1 reader/compare-readers.out
step 'the figures, the write-up, the quotations'
$PY make-numbers.py | tail -1; $PY make-readme.py; $PY quotes-check.py | tail -1
step 'the page'
$PY page/make-check.py | head -1; node page/test-core.js | tail -1
$PY page/make-points.py | tail -1; $PY page/build.py | tail -1
node page/shot-hales.js sunflower.html > page/shot-hales.out; tail -1 page/shot-hales.out
step 'the page test on broken copies'
$PY page/broken-copies.py 3 > page/broken-copies.out; tail -1 page/broken-copies.out
step 'the picture and the words'
node page/picture.js sunflower.html sunflower.png; node page/page-words.js sunflower.html > page-words.txt; wc -w page-words.txt
step 'what would be copied'
$PY publish-hales.py $1
echo "== $(date -u +%T) finished"
