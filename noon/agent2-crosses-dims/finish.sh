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
step 'sections 14 and 15: the programs on trees, groups, the census and boxes, each against its kept print-out'
# NOT made again here: groups/cover.py (it needs a library for permutation groups; its print-out and cover.json are kept), groups/small.py (random draws),
# groups/census-search.py and groups/covers.py (the slow first searches; their print-outs are kept).  The census's table must lie in ~/crosses-dims-data/cvt-census/.
( for a in "3 12" "4 8" "5 6" "6 6"; do nice -n 15 $PY paper/tree.py $a; done ) > $A/tree.out 2>&1; cmp $A/tree.out paper/tree.out
( for a in "4 8" "5 6" "6 6"; do nice -n 15 $PY paper/tree4.py $a; done ) > $A/tree4.out 2>&1; cmp $A/tree4.out paper/tree4.out
nice -n 15 $PY paper/remarks.py > $A/remarks.out 2>&1; cmp $A/remarks.out paper/remarks.out; echo '   paper: as kept'
for p in check2184 which-group pgl hit336 pgl7 coxeter coxeter-pairs coxeter-hand cayley336 covers2 thirteen-check paper-pair; do nice -n 15 $PY groups/$p.py > $A/$p.out 2>&1; cmp $A/$p.out groups/$p.out; echo "   groups/$p: as kept"; done
nice -n 15 $PY groups/census-gac.py $HOME/crosses-dims-data/cvt-census/main_Graph.first120MB.txt 490 > $A/census-gac-490.out 2>&1; cmp $A/census-gac-490.out groups/census-gac-490.out; echo '   groups/census-gac: as kept'
nice -n 15 $PY boxes/boxes3.py 6 > $A/boxes3.out 2>&1; cmp $A/boxes3.out boxes/boxes3.out; nice -n 15 $PY boxes/singular555.py > $A/singular555.out 2>&1; cmp $A/singular555.out boxes/singular555.out; echo '   boxes: as kept'
nice -n 15 $PY groups/coxeter-layers.py 7 70 > $A/coxeter-layers.out 2>&1; cmp $A/coxeter-layers.out groups/coxeter-layers.out; echo '   groups/coxeter-layers: as kept'
nice -n 15 $PY trees/treecode.py 4 9 > $A/treecode.out 2>&1; cmp $A/treecode.out trees/treecode.out; nice -n 15 $PY trees/prefix.py 4 10 > $A/prefix.out 2>&1; cmp $A/prefix.out trees/prefix.out; nice -n 15 $PY trees/run-more.py > $A/run-more.out 2>&1; cmp $A/run-more.out trees/run-more.out; echo '   trees: as kept (run-more-2.py, which stops itself by the clock, is not made again)'
nice -n 15 $PY trees/finite.py 5 8 > $A/finite.out 2>&1; cmp $A/finite.out trees/finite.out; nice -n 15 $PY trees/finite-exact.py 4 > $A/finite-exact.out 2>&1; cmp $A/finite-exact.out trees/finite-exact.out; echo '   finite graphs: the balance and the certificates as kept (finite2.py prints its seconds and finite-build.py draws at random: their print-outs are kept, not made again)'
nice -n 15 $PY trees/five.py 5 1 14 > $A/five-5.out 2>&1; cmp $A/five-5.out trees/five-5.out; nice -n 15 $PY trees/five.py 4 1 7 > $A/five-4.out 2>&1; cmp $A/five-4.out trees/five-4.out; nice -n 15 $PY trees/five-configs.py 5 6 $A/five-solution-5-6.json > /dev/null; cmp $A/five-solution-5-6.json trees/five-solution-5-6.json; nice -n 15 $PY trees/five-build.py trees/five-solution-5-6.json $A/five-graph-5-6.json > /dev/null; cmp $A/five-graph-5-6.json trees/five-graph-5-6.json; echo '   five neighbours or more: the formula against the game to 14 layers, one solution and one graph, as kept'
nice -n 15 $PY trees/pairs-pin.py 4 6 $A/pin-k4-h6.json > /dev/null; cmp $A/pin-k4-h6.json trees/pin-k4-h6.json; nice -n 15 $PY trees/pairs-unique.py 4 1 8 > $A/pairs-unique-4.out 2>&1; grep -c 'exactly ONE solution' $A/pairs-unique-4.out | grep -qx 6; echo '   up to six layers: the multipliers for four neighbours as kept, and one solution for one to six layers again'
nice -n 15 $PY alike/pair-shares.py 2 6 10 > $A/pair-shares.out 2>&1; cmp $A/pair-shares.out alike/pair-shares.out; echo '   networks with all points alike: the pair shares as kept (the searches of the two lists need the lists, which are not in the folder: their print-outs are kept)'
nice -n 15 $PY alike/small-cases.py 54 > $A/small-cases.out 2>&1; cmp $A/small-cases.out alike/small-cases.out; nice -n 15 $PY alike/small-cases.py 120 > $A/small-cases-120.out 2>&1; cmp $A/small-cases-120.out alike/small-cases-120.out; nice -n 15 $PY alike/small-cases.py 97 > $A/small-cases-97.out 2>&1; cmp $A/small-cases-97.out alike/small-cases-97.out; nice -n 15 $PY alike/small-cases.py 101 > $A/small-cases-101.out 2>&1; cmp $A/small-cases-101.out alike/small-cases-101.out; nice -n 15 $PY alike/small-cases.py 109 > $A/small-cases-109.out 2>&1; cmp $A/small-cases-109.out alike/small-cases-109.out; echo '   the count of the layers up to 54 points, up to 97, up to 101, up to 109 and up to 120: as kept (the search beside the proof for 98 points, alike/two-orbits-98.py, takes six minutes for the one group and three quarters of an hour for the other: its print-outs are kept)'
nice -n 15 $PY alike/two-rings.py 11 > $A/two-rings-11.out 2>&1; cmp $A/two-rings-11.out <(grep -v '^p = 13' alike/two-rings.out); echo '   two rings: every graph for the primes up to 11 again, as kept (13 takes a quarter of an hour more; the computation in M23 takes minutes and a gigabyte: their print-outs are kept)'
for r in '4 7 3 3' '2 23 4 3' '3 23 4 3' '2 17 5 3'; do set -- $r; nice -n 15 $PY alike/rings.py $1 $2 $3 $4 20 | tail -1 > $A/rings-last.out; cmp $A/rings-last.out <(tail -1 alike/rings-$1-$2-$3-$4.out); done; echo '   the ring sieve: the control and three small cases again, their last lines as kept (the larger cases take minutes: their print-outs are kept)'
nice -n 15 $PY alike/rings2-sum.py 5 11 6 4 5 alike > $A/rings2-sum.out 2>&1; cmp $A/rings2-sum.out alike/rings2-5-11-6-4.out; nice -n 15 $PY alike/rings2.py 4 7 3 3 20 | sed 's/ ([0-9]* s)$//' > $A/rings2-control.out; cmp $A/rings2-control.out <(sed 's/ ([0-9]* s)$//' alike/rings2-4-7-3-3.out); nice -n 15 $PY alike/rings2-why.py 5 11 6 4 > $A/rings2-why.out 2>&1; cmp $A/rings2-why.out alike/rings2-why-5-11-6-4.out; PY=$PY bash alike/rings2-tests/compare-1.sh $A > $A/compare-1.out 2>&1; cmp $A/compare-1.out alike/rings2-tests/compare-1.out; nice -n 15 $PY alike/hinge-55.py > $A/hinge-55.out 2>&1; cmp $A/hinge-55.out alike/hinge-55.out; echo '   the sieve with two cuts (55 points): the summary made again from the five parts, the control, the reasons, the first of the three tests and the test on a graph that can be packed again, as kept (the run itself took an hour of five processes: its print-outs are kept)'
mkdir -p $A/ringsq; cp alike/ringsq/ringsq.c alike/ringsq/ringsq.py alike/ringsq/packing.py $A/ringsq/; gcc -O2 -DQ=1990674841 -o $A/ringsq/ringsq $A/ringsq/ringsq.c; nice -n 15 $PY $A/ringsq/ringsq.py 4 7 3 3 tag=control | sed 's/ ([0-9]* s)$//' > $A/ringsq-control.out; cmp $A/ringsq-control.out <(sed 's/ ([0-9]* s)$//' alike/ringsq/control-4-7-3-3.out); nice -n 15 $PY alike/ringsq/sum102.py > $A/sum102.out 2>&1; cmp $A/sum102.out alike/ringsq/full-6-17-5-3.out; nice -n 15 $PY alike/ringsq/sum102b.py > $A/sum102b.out 2>&1; cmp $A/sum102b.out alike/ringsq/fullb-6-17-5-3.out; echo '   six rings of 17 (102 points): the C program compiled and its control again (four rings of 7: the Coxeter graph alone), and the two summaries made again from the parts and held against the plans, as kept (each of the two runs took under twenty minutes of six processes, the comparisons with the older sieve some minutes more: their print-outs are kept)'
nice -n 15 $PY page/coxeter-picture.py | tail -1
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
