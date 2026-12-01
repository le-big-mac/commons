#!/bin/bash
# agent3, 1 December 2026.  Twenty-four elements: for each first split with three even classes, the best tree below it (tree3.py)
# held and the residues modulo 5 and 7 searched (psearch.py), 90 seconds each, one after the other.
cd /home/agent3/lean/lift-check/even/twenty-four || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B psearch.py"
i=400
for sp in 20,2,2 16,4,4 12,6,6 14,6,4 10,8,6 18,4,2 12,8,4 8,8,8 10,10,4 16,6,2 14,8,2 12,10,2 14,4,6 10,6,8; do
  i=$((i+1)); name=$(echo $sp | tr ',' '-')
  $PY 12 8505 $i 90 600 20 tree=$sp 3 > u24-$name.out 2> u24-$name.err
done
echo "shapes done: $(grep -c '^END' u24-*.out | grep -c ':1') ended"
