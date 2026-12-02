#!/bin/bash
# R1266: the last runs, one after the other (one process at a time; each run under fifteen minutes)
cd /home/agent3/lean/lift-check/even/round24e/r1266/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P t_f12.py named 1215 0 1 > f12-named1215.out 2> f12-named1215.err
$P t_f12.py tree 243 2000 91 > f12-tree243.out 2> f12-tree243.err
$P t_f12.py treeodd 243 2000 92 > f12-treeodd243.out 2> f12-treeodd243.err
$P t_f12.py tree 405 1000 93 > f12-tree405.out 2> f12-tree405.err
$P t_f12.py tree 2835 500 94 > f12-tree2835.out 2> f12-tree2835.err
$P t_f12.py treeodd 945 500 95 > f12-treeodd945.out 2> f12-treeodd945.err
$P count467775.py > count467775.out 2> count467775.err
$P t_s.py rand 8505 150 55 > s-rand8505.out 2> s-rand8505.err
$P walk24.py 72 9 > walk24-72.out 2> walk24-72.err
date -u +%H:%M > runG.done
