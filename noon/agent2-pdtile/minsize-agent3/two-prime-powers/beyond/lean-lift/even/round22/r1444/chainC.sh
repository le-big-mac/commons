#!/bin/bash
# R1444: third chain, ONE process at a time: a text patch, the sums, the six built cases of Lemma W7, the third test of Statement Z14.
cd /home/agent3/lean/lift-check/even/round22/r1444 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY fix6.py > fix6.out 2>&1
$PY sums.py > sums.out 2> sums.err; echo "exit $?" >> sums.err
$PY w7cases.py > w7cases.out 2> w7cases.err; echo "exit $?" >> w7cases.err
$PY t_z14c.py 3 100 > t_z14c-3.out 2> t_z14c-3.err; echo "exit $?" >> t_z14c-3.err
echo done > chainC.done
