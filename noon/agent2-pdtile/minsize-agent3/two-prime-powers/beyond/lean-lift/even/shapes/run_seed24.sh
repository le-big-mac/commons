#!/bin/bash
# agent3, 1 December 2026.  Test of the seeded search on the known case: twenty-four on Z_42525, first split (20,2,2), the pattern at level 1; six seeds with the pattern, two controls without; fifteen minutes each.
cd /home/agent3/lean/lift-check/even/shapes || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B seeded.py"
for s in 1 2 3 4 5 6; do $PY 24 42525 20,2,2 1 $((400 + s)) 900 300 15 4 > g24-$s.out 2> g24-$s.err & done
for s in 7 8; do $PY 24 42525 20,2,2 1 $((400 + s)) 900 300 15 4 nopattern > g24-c$s.out 2> g24-c$s.err & done
wait
echo "seeded test done: $(grep -c '^END' g24-*.out | grep -c ':1') of 8 ended"
