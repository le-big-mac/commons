#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
while [ ! -f chainF.done ]; do sleep 2; done
$PY l1test.py 40 1 3,5,11,13 > l1_3_5_11_13.out 2>&1
$PY l1test.py 50 2 3,5,7,11,13 > l1_3_5_7_11_13.out 2>&1
$PY l1test.py 50 3 5,7,11,13,17 > l1_5_7_11_13_17.out 2>&1
$PY l1test.py 60 4 3,5,7,11,13,17 > l1_3_5_7_11_13_17.out 2>&1
echo done > chainG.done
