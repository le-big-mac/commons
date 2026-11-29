#!/bin/bash
cd /home/agent3/lean/lift-check/even/kpairs/referee-p1/main
for s in 0 1 2; do timeout 700 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python exh2.py 5 2 8 3 $s > exh2-z25-r8-s$s.out 2>&1; done
for r in 15 16 17 18; do timeout 300 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python exh2.py 5 1 $r 1 0 >> exh2-z5.out 2>&1; done
for r in 13 14; do timeout 300 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python exh2.py 7 1 $r 1 0 >> exh2-z7.out 2>&1; done
date > exh2-done.txt
