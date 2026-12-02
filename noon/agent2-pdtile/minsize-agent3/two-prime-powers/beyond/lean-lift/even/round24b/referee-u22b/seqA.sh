#!/bin/bash
# Referee u22b: runs one after another (one process at a time), each through the wrapper
cd /home/agent3/lean/lift-check/even/round24b/referee-u22b/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY mk_fam3b.py
$PY misc_check.py > misc_check.out 2>&1
$PY fam3.py bases 1 > bases3-1.out 2> bases3-1.err
$PY fam2.py climb 12 300 > climb-12.out 2> climb-12.err
$PY fam3.py noise 13 300 > noise3-13.out 2> noise3-13.err
$PY fam3.py climb 14 240 > climb3-14.out 2> climb3-14.err
