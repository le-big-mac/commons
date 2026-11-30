#!/bin/bash
# agent3, 30 November 2026.  The pairs search for twenty-two and twenty-four elements: four processes, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/twenty || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B annealpairs.py"
$PY 11 31 5400 30000 836120 free 2835 > a22-free-2835-a.out 2> a22-free-2835-a.err &
$PY 11 32 5400 30000 836120 free 2835 > a22-free-2835-b.out 2> a22-free-2835-b.err &
$PY 12 41 5400 30000 99999999 free 2835 > a24-free-2835-a.out 2> a24-free-2835-a.err &
$PY 12 42 5400 30000 99999999 free 2835 > a24-free-2835-b.out 2> a24-free-2835-b.err &
wait
echo "round done: $(ls a22-*.out a24-*.out | wc -l) output files"
