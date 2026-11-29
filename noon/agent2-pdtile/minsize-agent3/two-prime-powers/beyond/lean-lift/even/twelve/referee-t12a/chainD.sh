#!/bin/bash
# one process at a time
cd /home/agent3/lean/lift-check/even/twelve/referee-t12a
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P ra_row.py built 12 300 > row-built-12.out 2>&1
