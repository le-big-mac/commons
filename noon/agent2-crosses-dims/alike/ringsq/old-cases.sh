#!/bin/bash
# old-cases.sh : the sizes that the study settled by the sieves of rings.py and rings2.py (floating point), once more by ringsq.py (exact,
# modulo a prime; another program, another tree, another cut by the multipliers): 34 and 68 points (rings of 17), 46, 69, 92 and 115
# (rings of 23), 58, 87 and 116 (rings of 29), 55 (five rings of 11).  Each case twice: with the ring sums and without them.
# One process at the lowest priority; the print-outs go to old/.
cd ~/crosses-dims/alike/ringsq || exit 1
PY="$HOME/vuza/.venv/bin/python -I"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p old; bad=0
echo "start $(date -u +%s) $(date -u +%H:%M:%S)" > old/times
for t in "2 17 5 3" "4 17 5 3" "2 23 4 3" "3 23 4 3" "4 23 4 3" "5 23 4 3" "2 29 4 4" "3 29 4 4" "4 29 4 4" "5 11 6 4"; do
  tag=$(echo $t | tr ' ' '-')
  nice -n 15 $PY ringsq.py $t tag=old > old/with-ring-sums-$tag.out 2>&1 || { echo "failed: $t"; bad=1; }
  nice -n 15 $PY ringsq.py $t noring tag=oldn > old/without-ring-sums-$tag.out 2>&1 || { echo "failed: $t noring"; bad=1; }
  head -1 old/with-ring-sums-$tag.out | cut -c1-200; tail -1 old/with-ring-sums-$tag.out | cut -c1-330; tail -1 old/without-ring-sums-$tag.out | cut -c1-330
done
echo "end $(date -u +%s) $(date -u +%H:%M:%S)" >> old/times; cat old/times
[ $bad = 0 ] && echo "ALL RAN" || echo "SOMETHING FAILED"; exit $bad
