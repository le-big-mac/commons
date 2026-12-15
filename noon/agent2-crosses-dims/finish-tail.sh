#!/bin/bash
# finish-tail.sh [write] : THE TAIL of finish.sh, word for word from its step 'the figures, the note, the part on bars' on, for a change of words or of order
# after a clean run of the whole (which ran the programs again against their print-outs).  finish.sh's own head follows.
# finish.sh [write] : everything made again and held against the kept print-outs: the eleven programs of the note, the small checks of the
# part on bars and its finite list for two steps, the figures, the note, the part on bars, the page, its tests, its picture and its words;
# then what would be copied to the shared folder (with "write": copied).  It stops at the first thing that is not as kept.
# NOT made again here: the finite lists for three to eight steps (an hour of six processes: beams/batch.times); the readers' looks.
set -e; cd ~/crosses-dims; PY="$HOME/vuza/.venv/bin/python -I"; A=$HOME/crosses-dims-scratch/again; mkdir -p $A
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
step() { echo "== $(date -u +%T) $1"; }
step 'the figures, the note, the part on bars'
nice -n 15 $PY page/make-check.py | head -1; $PY make-note.py; $PY beams/make-beams.py; $PY make-numbers.py > $A/make-numbers.out; cut -c1-160 $A/make-numbers.out
step 'the page'
node page/test-core.js | tail -1
$PY page/make-points.py | tail -1; $PY page/build.py | tail -1
node page/shot-crosses.js three-layers.html > page/shot-crosses.out; tail -1 page/shot-crosses.out
step 'the page test on broken copies'
$PY page/broken-copies.py 4 > page/broken-copies.out; tail -1 page/broken-copies.out
step 'the picture and the words'
node page/picture.js three-layers.html three-layers.png; node page/page-words.js three-layers.html > page-words.txt; wc -w page-words.txt
step 'what would be copied'
$PY publish-crosses.py $1
echo "== $(date -u +%T) finished"
