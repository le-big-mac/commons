#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/referee-r1086b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P s7max.py 2 > s7max.out 2> s7max.err
$P rowtest2.py 301 150 > row-inclass.out 2> row-inclass.err
$P rowtest.py eleven 104 120 > row-eleven2.out 2> row-eleven2.err
$P s5check.py 302 60 24 > s5check.out 2> s5check.err
date -u +%H:%M:%S > chainC.done
