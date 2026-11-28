#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY systest.py all 60 1 3,5,11,13 > sys_all_3_5_11_13.out 2>&1
$PY systest.py all 100 1 3,7,13,17 > sys_all_3_7_13_17.out 2>&1
$PY systest.py rand 55 2 3,5,29,31 > sys_rand_3_5_29_31.out 2>&1
$PY systest.py rand 55 3 3,5,7,11,13 > sys_rand_3_5_7_11_13.out 2>&1
$PY systest.py rand 70 4 3,5,7,11,13,17 > sys_rand_3_5_7_11_13_17.out 2>&1
$PY systest.py rand 60 5 3,5,7,11,13,17,19 > sys_rand_3_5_7_11_13_17_19.out 2>&1
echo done > chainA1.done
