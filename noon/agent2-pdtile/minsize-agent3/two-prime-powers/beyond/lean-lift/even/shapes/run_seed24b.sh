#!/bin/bash
# agent3, 1 December 2026.  Re-test of the seeded search with the pattern free to move through the leaves: twenty-four on Z_42525, first split (20,2,2), level 1; six seeds of five minutes.
cd /home/agent3/lean/lift-check/even/shapes || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B seeded.py"
for s in 1 2 3 4 5 6; do $PY 24 42525 20,2,2 1 $((420 + s)) 300 300 15 2 > h24-$s.out 2> h24-$s.err & done
wait
echo "re-test done: $(grep -c '^END' h24-?.out | grep -c ':1') of 6 ended"
