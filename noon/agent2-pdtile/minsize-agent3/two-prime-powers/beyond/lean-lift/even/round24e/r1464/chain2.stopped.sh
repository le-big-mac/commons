#!/bin/bash
# RECORD, not to be run: the second chain as it was started.  I ended it by its process number during its first run (the deep
# run 31 of the third form of t_pairs24.py, which went on to its end and is reported); none of its later lines ran.  The file
# itself was removed by me by mistake and is written again here from what I had typed.
cd /home/agent3/lean/lift-check/even/round24e/r1464/
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY t_pairs24.py 31 420 deep > t_pairs24-deep-31.out 2> t_pairs24-deep-31.err
$PY t_pairs24.py 72 240 climb > t_pairs24-climb-72.out 2> t_pairs24-climb-72.err
$PY t_pairs24.py 12 200 target > t_pairs24-target-12.out 2> t_pairs24-target-12.err
$PY t_pairs24.py 52 150 odd > t_pairs24-odd-52.out 2> t_pairs24-odd-52.err
$PY t_pairs24.py 22 150 tree > t_pairs24-tree-22.out 2> t_pairs24-tree-22.err
$PY test_row24.py random 41 300 > test_row24-random-41.out 2> test_row24-random-41.err
$PY test_row24.py file variants.txt > test_row24-variants.out 2> test_row24-variants.err
$PY walk24.py 61 200 best > walk24-best-61.out 2> walk24-best-61.err
$PY walk24.py 62 240 best25 > walk24-best25-62.out 2> walk24-best25-62.err
date > chain2.done
