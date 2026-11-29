#!/bin/bash
# one process at a time
cd /home/agent3/lean/lift-check/even/nine/n1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test9.py ex 21 780 3 20 > ex21-c.out 2>&1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test9.py eq 51 100 > eq-51.out 2>&1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test9.py unif 52 100 > unif-52.out 2>&1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test9.py sixr 53 60 > sixr-53.out 2>&1
