#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY systest.py rand 50 6 5,7,11,23 > sys_rand_5_7_11_23.out 2>&1
$PY systest.py rand 50 7 7,11,13,17 > sys_rand_7_11_13_17.out 2>&1
$PY systest.py rand 60 8 5,7,11,13,17,19 > sys_rand_5_7_11_13_17_19.out 2>&1
$PY systest.py rand 60 9 11,13,17,19,23 > sys_rand_11_13_17_19_23.out 2>&1
$PY systest.py rand 60 10 3,11,13,17,19,23 > sys_rand_3_11_13_17_19_23.out 2>&1
$PY systest.py rand 60 11 29,31,37,41,43 > sys_rand_29_31_37_41_43.out 2>&1
$PY systest.py rand 50 12 3,5,7,19,23,29 > sys_rand_3_5_7_19_23_29.out 2>&1
echo done > chainA2.done
