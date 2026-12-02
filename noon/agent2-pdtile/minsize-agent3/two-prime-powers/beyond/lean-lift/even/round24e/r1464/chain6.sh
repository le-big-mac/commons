#!/bin/bash
# after the referees' reports: the hand counts and the runs of the third form of the row test, one after another (one process at a time)
cd /home/agent3/lean/lift-check/even/round24e/r1464/
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY patch_row3.py > patch_row3.out 2> patch_row3.err || exit 1
$PY hc24b.py > hc24b.out 2> hc24b.err
$PY test_row24.py after > test_row24-after.out 2> test_row24-after.err
$PY test_row24.py named > test_row24-named-3.out 2> test_row24-named-3.err
$PY test_row24.py file variants.txt > test_row24-variants-3.out 2> test_row24-variants-3.err
$PY test_row24.py file variants2.txt > test_row24-variants2-3.out 2> test_row24-variants2-3.err
$PY test_row24.py random 43 150 > test_row24-random-43.out 2> test_row24-random-43.err
date > chain6.done
