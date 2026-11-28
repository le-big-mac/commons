#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY l3test.py rand 50 4 1,1,1,1,1,1 > l3_rand_w111111.out 2>&1
$PY l3test.py rand 60 5 1,2,3,4,5,6,7 > l3_rand_w1234567.out 2>&1
$PY l3test.py rand 50 6 3,5,7,9,11,13,15 > l3_rand_w3to15.out 2>&1
$PY l3test.py rand 50 7 2,3,3,4,5,5,7,8 > l3_rand_w8.out 2>&1
echo done > chainE.done
