#!/bin/bash
# R1266: further runs of t_iii.py, one after the other (one process at a time)
cd /home/agent3/lean/lift-check/even/round24e/r1266/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P t_iii.py named 1215 0 1 > iii-named1215.out 2> iii-named1215.err
$P t_iii.py treeodd 243 3000 41 > iii-treeodd243.out 2> iii-treeodd243.err
$P t_iii.py treeodd 81 3000 42 > iii-treeodd81.out 2> iii-treeodd81.err
$P t_iii.py treeodd 945 1000 43 > iii-treeodd945.out 2> iii-treeodd945.err
$P t_iii.py climblow 1215 1500 0 > iii-climblow1215-0.out 2> iii-climblow1215-0.err
$P t_iii.py climblow 1215 1500 1 > iii-climblow1215-1.out 2> iii-climblow1215-1.err
$P t_iii.py climblow 1215 1500 2 > iii-climblow1215-2.out 2> iii-climblow1215-2.err
date -u +%H:%M > runC.done
