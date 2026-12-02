#!/bin/bash
# R1266: runs of t_iii.py, one after the other (one process at a time)
cd /home/agent3/lean/lift-check/even/round24e/r1266/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P t_iii.py named 243 0 1 > iii-named243.out 2> iii-named243.err
$P t_iii.py named 8505 0 1 > iii-named8505.out 2> iii-named8505.err
$P t_iii.py tree 243 3000 31 > iii-tree243.out 2> iii-tree243.err
$P t_iii.py tree 405 1500 32 > iii-tree405.out 2> iii-tree405.err
$P t_iii.py tree 2835 800 33 > iii-tree2835.out 2> iii-tree2835.err
$P t_iii.py climb 243 3000 34 > iii-climb243.out 2> iii-climb243.err
$P t_iii.py climb 1215 1500 35 > iii-climb1215.out 2> iii-climb1215.err
$P t_iii.py climb 8505 600 36 > iii-climb8505.out 2> iii-climb8505.err
$P t_iii.py tree 81 3000 37 > iii-tree81.out 2> iii-tree81.err
date -u +%H:%M > runB.done
