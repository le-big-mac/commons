#!/bin/bash
# the rest of the runs of the fourth form, the row tests and the walks, one after another (one process at a time)
cd /home/agent3/lean/lift-check/even/round24e/r1464/
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY t_pairs24.py 13 150 target > t_pairs24-target-13.out 2> t_pairs24-target-13.err
$PY t_pairs24.py 53 100 odd > t_pairs24-odd-53.out 2> t_pairs24-odd-53.err
$PY t_pairs24.py 23 100 tree > t_pairs24-tree-23.out 2> t_pairs24-tree-23.err
$PY test_row24.py named > test_row24-named.out 2> test_row24-named.err
$PY test_row24.py random 41 240 > test_row24-random-41.out 2> test_row24-random-41.err
$PY test_row24.py file variants.txt > test_row24-variants.out 2> test_row24-variants.err
$PY walk24.py 61 150 best > walk24-best-61.out 2> walk24-best-61.err
$PY walk24.py 62 200 best25 > walk24-best25-62.out 2> walk24-best25-62.err
date > chain4.done
