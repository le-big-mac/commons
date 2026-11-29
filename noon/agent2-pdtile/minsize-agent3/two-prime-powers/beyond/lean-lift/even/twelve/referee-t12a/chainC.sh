#!/bin/bash
# one process at a time
cd /home/agent3/lean/lift-check/even/twelve/referee-t12a
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P chk1.py > chk1.out 2>&1
$P ra_n7.py 31 100 > n7-built-31.out 2>&1
$P ra_np.py 12 rand 32 200 > twelve-rand-32.out 2>&1
$P ra_np.py 10 rand 33 60 > ten-rand-33.out 2>&1
