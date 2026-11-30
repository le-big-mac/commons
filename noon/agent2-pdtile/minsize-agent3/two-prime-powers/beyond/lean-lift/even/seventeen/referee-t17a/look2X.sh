#!/bin/bash
cd /home/agent3/lean/lift-check/even/seventeen/referee-t17a/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY look2.py g932 21 90 > look2/run-g932-21.out 2> look2/run-g932-21.err
$PY look2.py lay12 22 190 > look2/run-lay12-22.out 2> look2/run-lay12-22.err
