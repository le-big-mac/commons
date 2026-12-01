#!/bin/bash
# the referee's runs of the second look after the search on sixteen elements, one after the other
cd /home/agent3/lean/lift-check/even/round22/referee-r1264a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY ref_look2.py 1 > look2-1.out 2>&1
$PY ref_look2.py 2 > look2-2.out 2>&1
$PY ref_look2.py 3 > look2-3.out 2>&1
$PY ref_row2.py 200 > row2.out 2>&1
echo done > look2.done
