#!/bin/bash
# run102b.sh : the case of 102 points once more WITHOUT the ring sums: all 639 patterns of sizes, every graph asked for all three numbers
# (rule (2) of ringsq.py) after the tree and the multipliers.  Six processes at the lowest priority; process i does the i-th of six parts
# of every pattern.  Each writes its own print-out; stamps of the clock go to fullb-6-17-5-3.times.  Nothing is fetched from anywhere.
cd ~/crosses-dims/alike/ringsq || exit 1
PY="$HOME/vuza/.venv/bin/python -I"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
[ -e fullb-6-17-5-3.times ] && { echo "a run has been started before (fullb-6-17-5-3.times is there): stopped"; exit 1; }
/usr/bin/grep -a -q "^RULE2 = False" ringsq.py || { echo "ringsq.py has not got rule (2) as a thing of its own (patch-rule2.py): stopped"; exit 1; }
echo "start $(date -u +%s) $(date -u +%H:%M:%S)" > fullb-6-17-5-3.times
for i in 0 1 2 3 4 5; do
  ( nice -n 15 $PY ringsq.py 6 17 5 3 noring part=$i/6 tag=fullb > fullb-6-17-5-3.part-$((i + 1))-of-6.out 2>&1; echo "part $((i + 1)) exit $? $(date -u +%s) $(date -u +%H:%M:%S)" >> fullb-6-17-5-3.times ) &
done
wait
echo "end $(date -u +%s) $(date -u +%H:%M:%S)" >> fullb-6-17-5-3.times
cat fullb-6-17-5-3.times; tail -q -n 1 fullb-6-17-5-3.part-*-of-6.out | cut -c1-400
