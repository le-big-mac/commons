#!/bin/bash
# the runs of the fourth form of the pair test, of the row test and of the walks, one after another (one process at a time)
# RECORD: I ended this chain by its process number after its first two runs (deep-33 and climb-73, which are reported) to count named2.py at once; its third run had run for a few seconds and its output was removed; chain4.sh has the rest.
cd /home/agent3/lean/lift-check/even/round24e/r1464/
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY t_pairs24.py 33 300 deep > t_pairs24-deep-33.out 2> t_pairs24-deep-33.err
$PY t_pairs24.py 73 240 climb > t_pairs24-climb-73.out 2> t_pairs24-climb-73.err
$PY t_pairs24.py 13 180 target > t_pairs24-target-13.out 2> t_pairs24-target-13.err
$PY t_pairs24.py 53 120 odd > t_pairs24-odd-53.out 2> t_pairs24-odd-53.err
$PY t_pairs24.py 23 120 tree > t_pairs24-tree-23.out 2> t_pairs24-tree-23.err
$PY test_row24.py named > test_row24-named.out 2> test_row24-named.err
$PY test_row24.py random 41 300 > test_row24-random-41.out 2> test_row24-random-41.err
$PY test_row24.py file variants.txt > test_row24-variants.out 2> test_row24-variants.err
$PY walk24.py 61 200 best > walk24-best-61.out 2> walk24-best-61.err
$PY walk24.py 62 240 best25 > walk24-best25-62.out 2> walk24-best25-62.err
date > chain3.done
