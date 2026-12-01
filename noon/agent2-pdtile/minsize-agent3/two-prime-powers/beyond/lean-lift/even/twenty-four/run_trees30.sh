#!/bin/bash
# agent3, 1 December 2026.  Thirty elements, further runs with the best tree held: four processes of 40 minutes, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/twenty-four || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B psearch.py"
$PY 15 76545  11 2400 33000 1100 tree 3 > t30-b.out 2> t30-b.err &
$PY 15 76545  12 2400 33000 1100 tree 3 > t30-c.out 2> t30-c.err &
$PY 15 76545  13 2400 33000 1100 tree 3 > t30-d.out 2> t30-d.err &
$PY 15 382725 14 2400 33000 1100 tree 3 > t30-e.out 2> t30-e.err &
wait
echo "thirty: $(grep -c '^END' t30-b.out t30-c.out t30-d.out t30-e.out | grep -c ':1') of 4 ended"
