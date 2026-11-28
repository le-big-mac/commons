#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY l2test.py 200 1 > l2test.out 2>&1
$PY l3test.py all 40 1 3,7,13,17 > l3_all_3_7_13_17.out 2>&1
$PY l3test.py all 60 1 5,7,11,13,17 > l3_all_5_7_11_13_17.out 2>&1
$PY l3test.py all 60 1 1,2,3,4,5 > l3_all_w12345.out 2>&1
$PY l3test.py all 60 1 1,1,1,1,1 > l3_all_w11111.out 2>&1
$PY l3test.py rand 50 2 7,11,13,17,19,23 > l3_rand_7_23.out 2>&1
$PY l3test.py rand 60 3 3,5,7,13,17,19,23 > l3_rand_3_5_7_13_17_19_23.out 2>&1
echo done > chainB1.done
