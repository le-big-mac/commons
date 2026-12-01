#!/bin/bash
# agent3, 1 December 2026.  The second wave for twenty-four elements: pairs, the first split (20, 2, 2) held; four processes of 60 minutes, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/twenty || exit 1
O=/home/agent3/lean/lift-check/even/twenty-four
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B annealpairs.py"
$PY 12 201 3600 30000 3204966 10,1,1 8505  > $O/p24-a.out 2> $O/p24-a.err &
$PY 12 202 3600 30000 3204966 10,1,1 25515 > $O/p24-b.out 2> $O/p24-b.err &
$PY 12 203 3600 30000 3204966 10,1,1 76545 > $O/p24-c.out 2> $O/p24-c.err &
$PY 12 204 3600 30000 3204966 10,1,1 25515 > $O/p24-d.out 2> $O/p24-d.err &
wait
echo "second wave done: $(ls $O/p24-?.out | wc -l) output files"
