#!/bin/bash
# the referee's last short runs, one after the other
cd /home/agent3/lean/lift-check/even/round22/referee-r1264a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY ref_float.py > float.out 2>&1
$PY ref_e1.py > e1.out 2>&1
$PY ref_pairs.py named > named-pairs.out 2>&1
$PY ref_consts.py > consts.out 2>&1
echo done > final.done
