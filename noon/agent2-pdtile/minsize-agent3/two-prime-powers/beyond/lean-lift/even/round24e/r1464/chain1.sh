#!/bin/bash
# the long runs of the pair test, one after another (one process at a time)
cd /home/agent3/lean/lift-check/even/round24e/r1464/
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY t_pairs24.py 71 420 climb > t_pairs24-climb-71.out 2> t_pairs24-climb-71.err
$PY t_pairs24.py 11 300 target > t_pairs24-target-11.out 2> t_pairs24-target-11.err
$PY t_pairs24.py 21 240 tree > t_pairs24-tree-21.out 2> t_pairs24-tree-21.err
$PY t_pairs24.py 51 240 odd > t_pairs24-odd-51.out 2> t_pairs24-odd-51.err
date > chain1.done
