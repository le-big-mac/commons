#!/bin/bash
# Referee u22b: third sequence, one process at a time, each through the wrapper
cd /home/agent3/lean/lift-check/even/round24b/referee-u22b/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY planted.py > planted.out 2>&1
$PY climb14.py 31 270 > climb14-31.out 2> climb14-31.err
