#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY l3id.py 40 1 3,5,7,11,13,17,19 > l3id_3_19.out 2>&1
$PY l3id.py 40 2 1,2,3,4,5,6,7 > l3id_w1234567.out 2>&1
echo done > runH.done
