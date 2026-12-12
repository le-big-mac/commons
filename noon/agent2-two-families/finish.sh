#!/bin/bash
# finish.sh [write] : everything after the long counts, made again and held against the kept print-outs: the sealed files, the
# counting programs built anew and run as far as is quick (against a plain search, and against the head of the kept tables), the
# rulers, the two scores, the looks, the checker's tables against mine, the figures, the quotations, the write-up, the page,
# its tests, its picture and words; then what would be copied to the shared folder (with "write": copied).
# It stops at the first thing that is not as kept.  The long counts themselves (four rows to 6,000: about twenty minutes;
# three rows to 50,000: about eight) are not run again here; the checker's own program counted four rows again to 3,000.
set -e; cd ~/chomp4; PY="$HOME/vuza/.venv/bin/python -I"; A=$HOME/chomp4-scratch/again; rm -rf $A; mkdir -p $A
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
step() { echo "== $(date -u +%T) $1"; }
step 'the sealed files are the sheets'"'"', and the lists have the posted fingerprints'
for s in sheet sheet2; do ( cd $s/sealed && sha256sum -c ../sealed-files.sha256 | grep -v ': OK$' || true ) | tee $A/sealed-$s.out; test ! -s $A/sealed-$s.out; test "$(sha256sum $s/sealed-files.sha256 | cut -c1-64)" = "$(cat $s/fingerprint.txt)"; done
for f in sieve.c brute.py check-levels.py check-bars.py; do cmp $f sheet/sealed/$f; done; for f in sieve2s.c sieve3.c; do cmp $f sheet2/sealed/$f; done
for f in expectations.md score.py ruler.py ruler.out; do cmp sheet/$f sheet/sealed/$f; done; for f in expectations2.md score2.py ruler2.py ruler2.out; do cmp sheet2/$f sheet2/sealed/$f; done
step 'the counting programs, built anew: against the plain search to 26, and against the head of the kept tables'
for p in sieve sieve2 sieve2s sieve2h sieve2b sieve2p sieve2d sieve3 sieve3d; do gcc -O2 -march=native -Wall -o $A/$p $p.c; done
$PY brute.py 26 > $A/brute-26.txt; cmp $A/brute-26.txt brute-26.txt
$A/sieve 26 $A/levels-26.tsv $A/dump-26.txt 2>/dev/null; sort -n -k1,1 -k2,2 -k3,3 -k4,4 $A/dump-26.txt | cmp - brute-26.txt; $PY check-levels.py $A/levels-26.tsv brute-26.txt | tee $A/check-levels.out | tail -1; grep -q ' 0 differ' $A/check-levels.out
$A/sieve 500 $A/levels-500.tsv 2> $A/sieve-500.log; grep -q 'DONE N 500: 4316097 lost positions' $A/sieve-500.log; head -501 levels-6000.tsv | cmp - $A/levels-500.tsv
$A/sieve2s 1500 $A/levels2s-1500.tsv $A/stats-1500.tsv 2>/dev/null; head -1501 levels-6000.tsv | cmp - $A/levels2s-1500.tsv; head -1501 stats-6000.tsv | cmp - $A/stats-1500.tsv
head -3001 levels-6000.tsv | cmp - levels-3000.tsv
$A/sieve2b 1500 $A/levels2b-1500.tsv $A/minb-1500.tsv 2>/dev/null; head -1501 levels-6000.tsv | cmp - $A/levels2b-1500.tsv; head -1501 minb-6000.tsv | cmp - $A/minb-1500.tsv
$A/sieve3 3000 $A/levels3-3000.tsv $A/dump3-3000.txt 2>/dev/null; head -3001 levels3-50000.tsv | cmp - $A/levels3-3000.tsv
awk '$4==0 {print $1, $2, $3}' brute-26.txt > $A/brute3-26.txt; awk '$1<=26' $A/dump3-3000.txt | sort -n -k1,1 -k2,2 -k3,3 | cmp - $A/brute3-26.txt
$PY check-bars.py levels-6000.tsv ~/chomp/census.tsv | tee $A/check-bars.out; grep -q ' 0 differ' $A/check-bars.out
step 'the rulers and the two scores'
$PY sheet/ruler.py > $A/ruler.out; cmp $A/ruler.out sheet/ruler.out; $PY sheet2/ruler2.py > $A/ruler2.out; cmp $A/ruler2.out sheet2/ruler2.out
$PY sheet/score.py levels-3000.tsv > $A/score-3000.out; cmp $A/score-3000.out sheet/score-3000.out
$PY sheet2/score2.py levels3-50000.tsv levels-6000.tsv stats-6000.tsv > $A/score2.out; cmp $A/score2.out sheet2/score2.out
step 'the looks after the scores'
$PY after.py > $A/after.out; cmp $A/after.out after.out
$PY after3rows.py dump3-49901-50000.txt > $A/after3rows.out; cmp $A/after3rows.out after3rows.out
$PY look-after-1.py levels-3000.tsv > $A/look-after-1.out; cmp $A/look-after-1.out look-after-1.out
step 'the checker'"'"'s tables against mine, and its findings run again'
$PY after2.py > $A/after2.out; cmp $A/after2.out after2.out
$A/sieve2p 60 $A/levels2p-60.tsv $A/pairs-60.txt 20 26 50 60 2>/dev/null; head -61 levels-6000.tsv | cmp - $A/levels2p-60.tsv; cmp $A/pairs-60.txt pairs-60.txt
$A/sieve2d 26 $A/levels2d-26.tsv $A/perd-26 1 26 2>/dev/null; head -27 levels-6000.tsv | cmp - $A/levels2d-26.tsv; $PY check-perd.py $A/perd-26 brute-26.txt 26
$PY after4.py ~/chomp4-scratch/perd/perd levels-6000.tsv 6000 5001 6000 > $A/after4.out; cmp $A/after4.out after4.out
step 'five rows: the earlier study'"'"'s program on a small box against the head of the kept table; the score again'
gcc -O2 -march=native -fopenmp -o $A/solve ~/chomp/solve.c; OMP_NUM_THREADS=2 $A/solve 5 80 dump 2>/dev/null | $PY five/five.py 80 levels-6000.tsv $A/five-80.hist > $A/five-80.tsv 2> $A/five-80.err; head -81 five/five-250.tsv | cmp - $A/five-80.tsv; grep -q ': 0 of 80' $A/five-80.err
$PY five/five-score.py five/five-250.tsv five/five-250.hist 100 > $A/five-score-250.out; cmp $A/five-score-250.out five/five-score-250.out
step 'six and seven rows: the sealed files, the program on small boxes, the ruler, the scores and the looks again, the copy in rows/'
( cd ~/chomp-rows/sheet3/sealed && sha256sum -c ../sealed-files.sha256 | grep -v ': OK$' || true ) | tee $A/sealed-sheet3.out; test ! -s $A/sealed-sheet3.out; test "$(sha256sum ~/chomp-rows/sheet3/sealed-files.sha256 | cut -c1-64)" = "$(cat ~/chomp-rows/sheet3/fingerprint.txt)"
gcc -O2 -march=native -fopenmp -o $A/solveh ~/chomp-rows/solveh.c
( cd $A && OMP_NUM_THREADS=2 ./solveh 6 60 s-6x60.hist > s-6x60.bars 2>/dev/null && OMP_NUM_THREADS=2 ./solveh 7 45 s-7x45.hist > s-7x45.bars 2>/dev/null )
$PY ~/chomp-rows/rows.py $A/s-6x60.bars $A/s-6x60.hist 6 $A/s60-6.tsv > /dev/null; cmp $A/s60-6.tsv rows/t60-6.tsv; $PY ~/chomp-rows/rows.py $A/s-7x45.bars $A/s-7x45.hist 7 $A/s45-7.tsv > /dev/null; cmp $A/s45-7.tsv rows/t45-7.tsv
for r in 3 4 5; do $PY ~/chomp-rows/rows.py $A/s-6x60.bars $A/s-6x60.hist $r $A/s60-$r.tsv > /dev/null; done; $PY ~/chomp-rows/check-small.py $A/s60 60 | cut -c1-60
$PY ~/chomp-rows/ruler3.py > $A/ruler3.out; cmp $A/ruler3.out rows/ruler3.out
( cd rows && $PY check-small.py box6 250 > $A/check-box6.out && $PY score-rows.py box6-6.tsv box6-6.hist 6 100 250 > $A/score6.out && $PY score-rows.py box7-7.tsv box7-7.hist 7 70 140 > $A/score7.out )
{ cat $A/check-box6.out; echo "(the check's exit: 0)"; cat $A/score6.out; } | cmp - rows/sheet3/score3-six.out; { head -1 rows/sheet3/score3-seven.out; cat $A/score7.out; } | cmp - rows/sheet3/score3-seven.out; head -141 rows/box6-6.tsv | cmp - rows/box7-6.tsv
$PY ~/chomp-rows/sheet3/tally3.py | cmp - rows/sheet3/tally3.out; tail -2 rows/sheet3/tally3.out | head -1
( cd rows && $PY byrows.py 3:box6-3.tsv:box6-3.hist:100:250 4:box6-4.tsv:box6-4.hist:100:250 5:box6-5.tsv:box6-5.hist:100:250 6:box6-6.tsv:box6-6.hist:100:250 7:box7-7.tsv:box7-7.hist:70:140 | cmp - byrows.out && { for r in 3 4 5 6; do $PY capfit.py box6-$r.tsv box6-$r.hist $r 100 250; done; $PY capfit.py box7-7.tsv box7-7.hist 7 70 140; } | cmp - capfit.out )
$PY copy-rows.py | tail -1; for f in $(cd rows && find . -type f | sort); do case $f in ./reader/recount-rows/*) cmp rows/$f ~/chomp-rows-check/${f#./reader/recount-rows/};; *) cmp rows/$f ~/chomp-rows/${f#./};; esac; done
step 'the paper'"'"'s own table of widths against mine (the paper'"'"'s file is not in this folder: it is its author'"'"'s)'
$PY compare-paper.py ~/chomp-data/garg-repo/a_stats_3000.csv > $A/compare-paper.out; cmp $A/compare-paper.out compare-paper.out; sed -n 3p compare-paper.out
$PY reader/compare-recount.py reader/recount/four.tsv reader/recount/three.tsv > $A/compare-recount.out; cmp $A/compare-recount.out reader/compare-recount.out; tail -1 reader/compare-recount.out
step 'the figures, the quotations, the write-up'
$PY reader/make-check-say.py > /dev/null; $PY reader/make-pairs-say.py > /dev/null; $PY reader/make-what-was-done.py
$PY make-numbers.py | tail -1
$PY make-readme.py
$PY quotes-check.py | tail -1
step 'the page'
$PY page/make-data.py | head -1 | cut -c1-150; node page/test-core.js | tail -1
$PY page/make-points.py | tail -1; $PY page/build.py | tail -1
node page/shot-two.js two-families.html > page/shot-two.out; tail -1 page/shot-two.out
step 'the page test on broken copies'
$PY page/broken-copies.py 3 > page/broken-copies.out; tail -1 page/broken-copies.out
step 'the picture and the words'
node page/picture.js two-families.html two-families.png; node page/page-words.js two-families.html > page-words.txt; wc -w page-words.txt
step 'what would be copied'
$PY publish-two.py $1
echo "== $(date -u +%T) finished"
