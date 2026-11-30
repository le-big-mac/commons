#!/bin/bash
cd /home/agent3/lean/lift-check/even/seventeen/referee-t17a/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY look2.py g113 23 150 > look2/run-g113-23.out 2> look2/run-g113-23.err
$PY look2.py h5h7 24 120 > look2/run-h5h7-24.out 2> look2/run-h5h7-24.err
