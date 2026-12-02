#!/bin/bash
# R1266: runs of t_s.py, one after the other (one process at a time; each run under fifteen minutes)
cd /home/agent3/lean/lift-check/even/round24e/r1266/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P t_s.py all5 15 -1 0 > s-all5-heavy.out 2> s-all5-heavy.err
date -u +%H:%M > runD.mid
$P t_s.py all5 15 3 0 > s-all5-third.out 2> s-all5-third.err
date -u +%H:%M > runD.done
