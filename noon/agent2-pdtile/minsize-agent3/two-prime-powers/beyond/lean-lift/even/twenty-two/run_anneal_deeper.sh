#!/bin/bash
# agent3, 30 November 2026.  The pairs search on moduli with higher powers of 3: four processes, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/twenty || exit 1
O=/home/agent3/lean/lift-check/even/twenty-two
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B annealpairs.py"
$PY 11 61 6000 30000 836928 free 25515 > $O/a22-free-25515.out 2> $O/a22-free-25515.err &
$PY 11 62 6000 30000 836928 free 42525 > $O/a22-free-42525.out 2> $O/a22-free-42525.err &
$PY 12 71 6000 30000 3204966 free 8505 > $O/a24-free-8505.out 2> $O/a24-free-8505.err &
$PY 12 72 6000 30000 3204966 free 25515 > $O/a24-free-25515.out 2> $O/a24-free-25515.err &
wait
echo "round done: $(ls $O/a22-free-25515.out $O/a22-free-42525.out $O/a24-free-8505.out $O/a24-free-25515.out | wc -l) output files"
