#!/bin/bash
# one process at a time: the exhaustive runs on prime moduli and Z_25
cd /home/agent3/lean/lift-check/even/twelve/referee-t12a
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P ra_np.py 10 prime 5 > ten-p5.out 2>&1
$P ra_np.py 10 prime 7 > ten-p7.out 2>&1
$P ra_np.py 10 prime 11 > ten-p11.out 2>&1
$P ra_np.py 10 prime 13 > ten-p13.out 2>&1
$P ra_np.py 12 prime 5 > twelve-p5.out 2>&1
$P ra_np.py 12 prime 7 > twelve-p7.out 2>&1
$P ra_np.py 12 prime 11 > twelve-p11.out 2>&1
$P ra_np.py 10 z25 0 1 300 > ten-z25.out 2>&1
$P ra_np.py 12 prime 13 > twelve-p13.out 2>&1
