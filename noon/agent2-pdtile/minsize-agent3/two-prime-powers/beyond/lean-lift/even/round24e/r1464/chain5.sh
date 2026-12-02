#!/bin/bash
# after the referees' reports: the runs of the fifth form of the pair test, one after another (one process at a time)
cd /home/agent3/lean/lift-check/even/round24e/r1464/
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY named3.py > named3.out 2> named3.err
$PY t_pairs24.py 35 150 deep > t_pairs24-deep-35.out 2> t_pairs24-deep-35.err
$PY t_pairs24.py 75 200 climb > t_pairs24-climb-75.out 2> t_pairs24-climb-75.err
$PY deep644.py 36 100 > deep644-36.out 2> deep644-36.err
$PY t_pairs24.py 15 90 target > t_pairs24-target-15.out 2> t_pairs24-target-15.err
$PY t_pairs24.py 25 80 tree > t_pairs24-tree-25.out 2> t_pairs24-tree-25.err
$PY t_pairs24.py 55 50 odd > t_pairs24-odd-55.out 2> t_pairs24-odd-55.err
date > chain5.done
