#!/bin/bash
# one process at a time
cd /home/agent3/lean/lift-check/even/twelve/referee-t12a
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P ra_np.py 12 z35 0 3 690 full7 448 > twelve-z35-0b.out 2>&1
$P ra_np.py 12 z35 1 3 690 full7 453 > twelve-z35-1b.out 2>&1
$P ra_eight.py all 9 > eight-9.out 2>&1
$P ra_eight.py all 15 > eight-15.out 2>&1
$P ra_eight.py all 21 > eight-21.out 2>&1
$P ra_eight.py rand 3 60 > eight-rand-3.out 2>&1
