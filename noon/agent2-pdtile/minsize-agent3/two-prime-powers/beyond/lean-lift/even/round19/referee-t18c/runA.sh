#!/bin/bash
cd /home/agent3/lean/lift-check/even/round19/referee-t18c/
timeout 100 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rpairs.py 8 6 40 1 > pairs-86.out 2> pairs-86.err
timeout 260 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rpairs.py 10 6 170 1 > pairs-106.out 2> pairs-106.err
timeout 260 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rpairs.py 8 8 170 1 > pairs-88.out 2> pairs-88.err
date > runA.done
