#!/bin/bash
# finish.sh [write] : everything made again and held against the kept print-outs: the eleven programs of the note, the small checks of the
# part on bars and its finite list for two steps, the figures, the note, the part on bars, the page, its tests, its picture and its words;
# then what would be copied to the shared folder (with "write": copied).  It stops at the first thing that is not as kept.
# NOT made again here: the finite lists for three to eight steps (an hour of six processes: beams/batch.times); the readers' looks.
set -e; cd ~/crosses-dims; PY="$HOME/vuza/.venv/bin/python -I"; A=$HOME/crosses-dims-scratch/again; rm -rf $A; mkdir -p $A
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
step() { echo "== $(date -u +%T) $1"; }
step 'the programs of the note, each against its kept print-out'
for p in identity chain lemma4 rho direct fourteen beam33 beamz patch3; do nice -n 15 $PY $p.py > $A/$p.out 2>&1; cmp $A/$p.out $p.out; echo "   $p: as kept"; done
nice -n 15 $PY lemma4.py 150 > $A/lemma4.out; cmp $A/lemma4.out lemma4.out
nice -n 15 $PY rho.py 60 12 > $A/rho.out; cmp $A/rho.out rho.out
for a in "5 1" "6 2" "10 1" "12 2" "23 3" "29 4" "23 4" "29 3" "31 5"; do nice -n 15 $PY torus.py $a; done > $A/torus.out 2>&1; cmp $A/torus.out torus.out; echo "   torus: as kept"
nice -n 15 $PY beam.py 7 > $A/beam.out 2>&1; cmp $A/beam.out beam.out; echo "   beam: as kept"
step 'the part on bars: the small checks, the list for two steps again, the singular pairs again'
( cd beams && nice -n 15 $PY selfcheck.py > $A/selfcheck.out 2>&1 && cmp $A/selfcheck.out selfcheck.out && nice -n 15 $PY beamall.py test | tail -1 && nice -n 15 $PY beamall.py 2 > $A/beamall-2.out 2>&1 && cmp $A/beamall-2.out beamall-2.out && nice -n 15 $PY redo-singular.py > $A/redo-singular.out 2>&1 && cmp $A/redo-singular.out redo-singular.out && tail -1 beamall-2.out | cut -c1-200 )
step 'the figures, the note, the part on bars'
nice -n 15 $PY page/make-check.py | head -1; $PY make-note.py; $PY beams/make-beams.py; $PY make-numbers.py | cut -c1-160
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
