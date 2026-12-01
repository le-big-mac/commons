#!/bin/bash
# R1066: the tests of Lemma III1066 (exact counts of triples), one after the other (one process at a time)
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY t_iii.py climb 21 150 pairs 81 > iii-climb-pairs81.out 2>&1
$PY t_iii.py climb 22 150 pairs 243 > iii-climb-pairs243.out 2>&1
$PY t_iii.py climb 23 150 pairs 405 > iii-climb-pairs405.out 2>&1
$PY t_iii.py climb 24 120 mixed 135 > iii-climb-mixed135.out 2>&1
$PY t_iii.py rand 25 100 free 27 > iii-rand-free27.out 2>&1
$PY t_iii.py climb 26 120 mixed 81 > iii-climb-mixed81.out 2>&1
echo done > runB.done
