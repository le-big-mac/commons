#!/bin/bash
# agent3, 1 December 2026.  The last sweep: twenty-six to thirty-two elements on moduli with 5^2, the best tree held; eleven processes, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/twenty-four || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B psearch.py"
for s in 31 32 33; do $PY 13 127575 $s  420   2300   75 tree 3 > w26-$s.out 2> w26-$s.err & done
for s in 41 42 43; do $PY 14 127575 $s  720   8700  290 tree 3 > w28-$s.out 2> w28-$s.err & done
for s in 51 52 53; do $PY 15 382725 $s 2400  33000 1100 tree 3 > w30-$s.out 2> w30-$s.err & done
for s in 61 62;    do $PY 16 382725 $s 6000 125000 4200 tree 3 > w32-$s.out 2> w32-$s.err & done
wait
echo "sweep done: $(grep -c '^END' w2?-*.out w3?-*.out | grep -c ':1') of 11 ended"
