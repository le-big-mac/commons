#!/bin/bash
# agent3, 30 November 2026.  The pairs search for twenty-two elements on further moduli: four processes, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/twenty || exit 1
O=/home/agent3/lean/lift-check/even/twenty-two
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B annealpairs.py"
$PY 11 51 6000 30000 836512 free 8505 > $O/a22-free-8505.out 2> $O/a22-free-8505.err &
$PY 11 52 6000 30000 836512 free 14175 > $O/a22-free-14175.out 2> $O/a22-free-14175.err &
$PY 11 53 6000 30000 836512 free 31185 > $O/a22-free-31185.out 2> $O/a22-free-31185.err &
$PY 11 54 6000 30000 836512 free 2835 > $O/a22-free-2835-c.out 2> $O/a22-free-2835-c.err &
wait
echo "round done: $(ls $O/a22-*.out | wc -l) output files"
