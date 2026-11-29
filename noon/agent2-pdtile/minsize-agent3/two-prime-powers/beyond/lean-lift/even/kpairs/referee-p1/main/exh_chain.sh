#!/bin/bash
cd /home/agent3/lean/lift-check/even/kpairs/referee-p1/main
run() { timeout 660 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python kdec.py exh $1 $2 $3 >> kdec-exh-p$1-a$2.out 2>&1; }
for r in 1 2 3 4 5 6 7 8 9 10 11 12 13 14; do run 5 1 $r; done
for r in 1 2 3 4 5 6 7 8 9 10 11 12; do run 7 1 $r; done
for r in 1 2 3 4 5 6 7 8 9 10 11; do run 11 1 $r; done
for r in 1 2 3 4 5 6; do run 5 2 $r; done
for r in 1 2 3 4; do run 7 2 $r; done
for r in 1 2 3; do run 5 3 $r; done
for r in 1 2; do run 11 2 $r; done
run 5 2 7
date > exh-done.txt
