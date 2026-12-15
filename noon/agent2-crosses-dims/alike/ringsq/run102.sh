#!/bin/bash
# run102.sh : the whole case of 102 points (six rings of 17, five neighbours, three layers) through ringsq.py, in six processes at the
# lowest priority: the pattern with one jump between every two rings (number 9 of the 90 kept, by far the largest) in five parts, and
# the other 89 patterns one after the other in a sixth process.  Each process writes its own print-out; stamps of the clock go to
# full-6-17-5-3.times.  Nothing is fetched from anywhere.  Reckoned (dry-6-17-5-3.out): some 6,500 seconds of one processor in all.
cd ~/crosses-dims/alike/ringsq || exit 1
PY="$HOME/vuza/.venv/bin/python -I"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
[ -e full-6-17-5-3.times ] && { echo "a run has been started before (full-6-17-5-3.times is there): stopped"; exit 1; }
echo "start $(date -u +%s) $(date -u +%H:%M:%S)" > full-6-17-5-3.times
others=$(seq 0 89 | /usr/bin/grep -v '^9$' | paste -sd,)
( nice -n 15 $PY ringsq.py 6 17 5 3 pattern=$others tag=full > full-6-17-5-3.others.out 2>&1; echo "others exit $? $(date -u +%s) $(date -u +%H:%M:%S)" >> full-6-17-5-3.times ) &
for i in 0 1 2 3 4; do
  ( nice -n 15 $PY ringsq.py 6 17 5 3 pattern=9 part=$i/5 tag=full > full-6-17-5-3.p9-part-$((i + 1))-of-5.out 2>&1; echo "part $((i + 1)) exit $? $(date -u +%s) $(date -u +%H:%M:%S)" >> full-6-17-5-3.times ) &
done
wait
echo "end $(date -u +%s) $(date -u +%H:%M:%S)" >> full-6-17-5-3.times
cat full-6-17-5-3.times; tail -q -n 1 full-6-17-5-3.others.out full-6-17-5-3.p9-part-*-of-5.out | cut -c1-400
