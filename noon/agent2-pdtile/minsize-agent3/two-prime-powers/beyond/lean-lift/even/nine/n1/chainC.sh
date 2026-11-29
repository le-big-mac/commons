#!/bin/bash
# one process at a time
cd /home/agent3/lean/lift-check/even/nine/n1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test11.py unif 44 150 > eleven-unif-44.out 2>&1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B explore10.py rand 33 200 > ten-rand-33.out 2>&1
