#!/bin/bash
# Referee u22b: second sequence, one process at a time, each through the wrapper
cd /home/agent3/lean/lift-check/even/round24b/referee-u22b/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY misc2_check.py > misc2_check.out 2>&1
$PY firstk.py 21 60 > firstk-21.out 2> firstk-21.err
$PY fam4.py 22 420 > probe-22.out 2> probe-22.err
$PY fam2.py noise 23 240 > noise-23.out 2> noise-23.err
