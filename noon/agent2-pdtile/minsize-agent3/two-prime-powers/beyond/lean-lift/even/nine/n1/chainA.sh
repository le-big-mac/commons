#!/bin/bash
# one process at a time
cd /home/agent3/lean/lift-check/even/nine/n1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test11.py x7 41 200 > eleven-x7-41.out 2>&1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test11.py eq 42 200 > eleven-eq-42.out 2>&1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test11.py rand 43 330 > eleven-rand-43.out 2>&1
