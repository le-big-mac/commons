#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY l3id.py 40 3 1,1,1,1,1,1 > l3id_w111111.out 2>&1
$PY l3id.py 40 4 5,7,11,13,17,19,23 > l3id_5_23.out 2>&1
echo done > runI.done
