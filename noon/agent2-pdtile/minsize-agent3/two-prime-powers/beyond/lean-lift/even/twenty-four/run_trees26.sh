#!/bin/bash
# agent3, 1 December 2026.  Twenty-six to thirty-two elements: the search with the tree of the powers of 3 held; five processes, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/twenty-four || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B psearch.py"
$PY 13 25515 1  900   2300   75 tree        3 > t26-a.out 2> t26-a.err &
$PY 13 25515 2  900   2300   75 tree=18,4,4 3 > t26-b.out 2> t26-b.err &
$PY 14 25515 3 1500   8700  290 tree        3 > t28-a.out 2> t28-a.err &
$PY 15 76545 4 2700  33000 1100 tree        3 > t30-a.out 2> t30-a.err &
$PY 16 76545 5 5400 125000 4200 tree        3 > t32-a.out 2> t32-a.err &
wait
echo "trees done: $(grep -c '^END' t26-a.out t26-b.out t28-a.out t30-a.out t32-a.out | grep -c ':1') of 5 ended"
