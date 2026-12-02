#!/bin/bash
# agent3, 1 December 2026.  Framed method test: the class of twenty alone on Z_2025, tree (8,6,6), one class modulo 5 empty, the list at 5 held at (6,6,4,4); six seeds of ten minutes.
cd /home/agent3/lean/lift-check/even/shapes || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B ssearch.py"
for s in 1 2 3 4 5 6; do $PY 20 2025 $((220 + s)) 600 10 1 tree=8,6,6 4 miss5 list5=6,6,4,4 > d20-$s.out 2> d20-$s.err & done
wait
echo "framed test done: $(grep -c '^END' d20-?.out | grep -c ':1') of 6 ended"
