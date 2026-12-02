#!/bin/bash
# agent3, 1 December 2026.  Third test of the seeded search (the pattern moves through the leaves and pairs stay pairs): twenty-four on Z_42525, first split (20,2,2), level 1; six seeds of five minutes; and beside them the same six seeds with the pattern fixed.
cd /home/agent3/lean/lift-check/even/shapes || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B seeded.py"
for s in 1 2 3 4 5 6; do $PY 24 42525 20,2,2 1 $((430 + s)) 300 300 15 2 > i24-$s.out 2> i24-$s.err & done
wait
echo "third test done: $(grep -c '^END' i24-?.out | grep -c ':1') of 6 ended"
