#!/bin/bash
# R1266, after the reports: the test of the added lemma, and every run of t_s.py made again with the program as it stands
# (the same arguments and seeds as before); one after the other, one process at a time, each run under fifteen minutes
cd /home/agent3/lean/lift-check/even/round24e/r1266/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P t_top.py 25 6000 101 > top-25.out 2> top-25.err
$P t_top.py 125 6000 102 > top-125.out 2> top-125.err
$P t_top.py 175 6000 103 > top-175.out 2> top-175.err
$P t_top.py 875 4000 104 > top-875.out 2> top-875.err
$P t_top.py 275 3000 105 > top-275.out 2> top-275.err
date -u +%H:%M > runH.mid
$P t_s.py file 8505 0 0 named8505.txt > s-named8505.out 2> s-named8505.err
$P t_s.py file 42525 0 0 named42525.txt > s-named42525.out 2> s-named42525.err
$P t_s.py file 59535 0 0 named59535.txt > s-named59535.out 2> s-named59535.err
$P t_s.py file 467775 0 0 named467775.txt > s-named467775.out 2> s-named467775.err
$P t_s.py all5 15 -1 0 > s-all5-heavy.out 2> s-all5-heavy.err
$P t_s.py all5 15 3 0 > s-all5-third.out 2> s-all5-third.err
$P t_s.py rand 105 300 51 > s-rand105.out 2> s-rand105.err
$P t_s.py rand 75 300 52 > s-rand75.out 2> s-rand75.err
$P t_s.py rand 525 150 53 > s-rand525.out 2> s-rand525.err
$P t_s.py rand 1155 150 54 > s-rand1155.out 2> s-rand1155.err
$P t_s.py rand 8505 150 55 > s-rand8505.out 2> s-rand8505.err
$P t_s.py rand 2835 150 56 > s-rand2835.out 2> s-rand2835.err
date -u +%H:%M > runH.done
