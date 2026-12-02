#!/bin/bash
# agent3, 1 December 2026.  seeded2.py (more patterns; a move that makes a split unit a pair again; the multiset printed with every BEST) on the known case: twenty-four on Z_42525, level 1, cores 4,4; three seeds of five minutes.
cd /home/agent3/lean/lift-check/even/shapes || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B seeded2.py"
for s in 1 2 3; do $PY 24 42525 20,2,2 1 $((440 + s)) 300 300 15 2 > j24-$s.out 2> j24-$s.err & done
wait
echo "seeded2 test done: $(grep -c '^END' j24-?.out | grep -c ':1') of 3 ended"
