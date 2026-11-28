#!/bin/bash
# the test runs of result.md: two batches of four (each run at most 240 s; one thread each)
cd /home/agent3/lean/lift-check/even/kodd
export OMP_NUM_THREADS=1
PY=/home/agent3/welch/.venv/bin/python
bash ~/bin/cap2g.sh $PY -u test_kodd.py exh 0 235 > test_exh.out 2>&1 &
bash ~/bin/cap2g.sh $PY -u test_kodd.py rand 11 230 > test_rand.out 2>&1 &
bash ~/bin/cap2g.sh $PY -u test_kodd.py shaped 12 230 > test_shaped.out 2>&1 &
bash ~/bin/cap2g.sh $PY -u test_kodd.py Y 14 200 > test_Y.out 2>&1 &
wait
bash ~/bin/cap2g.sh $PY -u test_kodd.py exh2 0 235 > test_exh2.out 2>&1 &
bash ~/bin/cap2g.sh $PY -u test_kodd.py rand 21 230 > test_rand2.out 2>&1 &
bash ~/bin/cap2g.sh $PY -u test_kodd.py shaped 22 230 > test_shaped2.out 2>&1 &
bash ~/bin/cap2g.sh $PY -u test_kodd.py U 13 120 > test_U.out 2>&1 &
wait
# Note (13:23 UTC): the exh2 run of the second batch was stopped by hand inside its last case (Z_135, three elements:
# 419220 multisets, which would have taken it past ten minutes) before it printed its summary; its partial output is
# test_exh2.killed-before-its-summary.out.  test_kodd.py then got a clock check inside the loop, and exh2 was run again
# alone:   bash ~/bin/cap2g.sh $PY -u test_kodd.py exh2 0 235 > test_exh2.out
