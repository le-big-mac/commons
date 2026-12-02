#!/bin/bash
# R1266: runs of t_l12.py, one after the other (one process at a time)
cd /home/agent3/lean/lift-check/even/round24e/r1266/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P t_l12.py tree 243 20000 11 > l12-tree243.out 2> l12-tree243.err
$P t_l12.py pairs 243 5000 12 > l12-pairs243.out 2> l12-pairs243.err
$P t_l12.py tree 405 10000 13 > l12-tree405.out 2> l12-tree405.err
$P t_l12.py tree 945 10000 14 > l12-tree945.out 2> l12-tree945.err
$P t_l12.py tree 2835 6000 15 > l12-tree2835.out 2> l12-tree2835.err
$P t_l12.py free 27 20000 16 > l12-free27.out 2> l12-free27.err
$P t_l12.py free 45 10000 17 > l12-free45.out 2> l12-free45.err
$P t_l12.py free 315 6000 18 > l12-free315.out 2> l12-free315.err
$P t_l12.py five 243 20000 19 > l5-tree243.out 2> l5-tree243.err
$P t_l12.py five 945 20000 20 > l5-tree945.out 2> l5-tree945.err
$P t_l12.py free 9 20000 21 > l12-free9.out 2> l12-free9.err
date -u +%H:%M > runA.done
