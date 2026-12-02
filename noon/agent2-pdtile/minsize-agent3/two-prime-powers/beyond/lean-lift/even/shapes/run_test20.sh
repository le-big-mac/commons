#!/bin/bash
# agent3, 1 December 2026.  Method test: the class of twenty alone on Z_2025 (tree (8,6,6), one class modulo 5 empty); six seeds of ten minutes, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/shapes || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B ssearch.py"
for s in 1 2 3 4 5 6; do $PY 20 2025 $((200 + s)) 600 10 1 tree=8,6,6 4 miss5 > c20-$s.out 2> c20-$s.err & done
wait
echo "test done: $(grep -c '^END' c20-?.out | grep -c ':1') of 6 ended"
