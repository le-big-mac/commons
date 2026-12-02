#!/bin/bash
# R1266: runs of t_s.py in mode rand, one after the other (one process at a time; each run under fifteen minutes)
cd /home/agent3/lean/lift-check/even/round24e/r1266/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P t_s.py rand 105 300 51 > s-rand105.out 2> s-rand105.err
$P t_s.py rand 75 300 52 > s-rand75.out 2> s-rand75.err
$P t_s.py rand 525 150 53 > s-rand525.out 2> s-rand525.err
$P t_s.py rand 1155 150 54 > s-rand1155.out 2> s-rand1155.err
$P t_s.py rand 8505 150 55 > s-rand8505.out 2> s-rand8505.err
$P t_s.py rand 2835 150 56 > s-rand2835.out 2> s-rand2835.err
$P t_s.py file 8505 0 0 named8505.txt > s-named8505.out 2> s-named8505.err
date -u +%H:%M > runE.done
