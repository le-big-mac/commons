#!/bin/bash
# the referee's remaining runs, one after the other (one process at a time; each run below twelve minutes)
cd /home/agent3/lean/lift-check/even/round22/referee-r1264a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY ref_20.py > twenty.out 2>&1
$PY ref_p86.py 60 > p86.out 2>&1
$PY ref_822.py 11 330 > r822-11.out 2>&1
$PY ref_22.py rand 7 200 > rand22-7.out 2>&1
$PY ref_climb.py 5 280 > climb-5.out 2>&1
echo done > chain.done
