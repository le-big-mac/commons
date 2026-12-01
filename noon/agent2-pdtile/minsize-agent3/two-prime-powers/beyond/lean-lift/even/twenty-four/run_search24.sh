#!/bin/bash
# agent3, 1 December 2026.  The search for twenty-four elements: eight processes of 75 minutes, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/twenty-four || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B srch24.py"
S=4500
$PY 8505  101 $S l20   800 40 20,2,2 > s24-a.out 2> s24-a.err &
$PY 25515 102 $S l20   800 40 20,2,2 > s24-b.out 2> s24-b.err &
$PY 76545 103 $S l20   800 40 20,2,2 > s24-c.out 2> s24-c.err &
$PY 93555 104 $S l20   800 40 20,2,2 > s24-d.out 2> s24-d.err &
$PY 25515 105 $S l20   800 40 -      > s24-e.out 2> s24-e.err &
$PY 25515 106 $S rec24 800 40 -      > s24-f.out 2> s24-f.err &
$PY 42525 107 $S l20   800 40 20,2,2 > s24-g.out 2> s24-g.err &
$PY 25515 108 $S pairs 800 40 20,2,2 > s24-h.out 2> s24-h.err &
wait
echo "round done: $(ls s24-?.out | wc -l) output files; $(grep -c '^END' s24-?.out | grep -c ':1') ended"
