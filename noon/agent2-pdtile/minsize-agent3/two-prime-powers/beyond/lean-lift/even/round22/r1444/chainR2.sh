#!/bin/bash
# R1444: after the first run of the row test: the three multisets with 835916 that the searches met, recounted with every clause asserted
# (p22.py also shows its two named multisets again), then the second run of the row test (after fix5.py).  ONE process at a time.
cd /home/agent3/lean/lift-check/even/round22/r1444 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY p22.py 8505:540,1271,1271,1917,2592,4224,5523,7425,7479,8131,8131 8505:447,848,1851,2949,3683,3750,6165,6447,8023,8023,8439 19845:216,829,829,915,1938,2789,5624,7380,7767,17766,18873 > named2.out 2> named2.err; echo "exit $?" >> named2.err
$PY t_row22.py 2 780 mix > t_row22-2-mix.out 2> t_row22-2-mix.err; echo "exit $?" >> t_row22-2-mix.err
echo done > row2.done
