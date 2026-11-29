#!/bin/bash
# one process at a time
cd /home/agent3/lean/lift-check/even/nine/n1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test10b.py ex 9 300 > tenb-ex9.out 2>&1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test10b.py unif 62 200 > tenb-unif-62.out 2>&1
