#!/bin/bash
# R1266: runs on single elements and on eighteen elements, one after the other (one process at a time; each run under fifteen minutes)
cd /home/agent3/lean/lift-check/even/round24e/r1266/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P t_n18.py 35 3000 61 > n18-35.out 2> n18-35.err
$P t_n18.py 175 4000 62 > n18-175.out 2> n18-175.err
$P t_n18.py 385 2000 63 > n18-385.out 2> n18-385.err
$P t_n18.py 125 3000 64 > n18-125.out 2> n18-125.err
$P t_s1.py 15 100 81 > s1-15.out 2> s1-15.err
$P t_s1.py 105 50 82 > s1-105.out 2> s1-105.err
$P t_s1.py 75 50 83 > s1-75.out 2> s1-75.err
date -u +%H:%M > runF.done
