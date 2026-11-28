#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY systest.py all 30 1 3,5 > sys_all_3_5.out 2>&1
$PY systest.py all 30 1 5,7,11 > sys_all_5_7_11.out 2>&1
$PY systest.py all 30 1 3,5,11 > sys_all_3_5_11.out 2>&1
$PY l3test.py rand 60 8 11,13,17,19,23,29,31 > l3_rand_11_31.out 2>&1
$PY l3test.py rand 70 9 3,5,7,11,13,17,19,23 > l3_rand_3_23.out 2>&1
$PY systest.py rand 50 12 3,5,7,19,23,29 > sys_rand_3_5_7_19_23_29b.out 2>&1
echo done > chainF.done
