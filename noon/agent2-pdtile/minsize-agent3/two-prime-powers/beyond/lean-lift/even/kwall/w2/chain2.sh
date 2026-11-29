#!/bin/bash
cd /home/agent3/lean/lift-check/even/kwall/w2 || exit 1
timeout 600 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python climb.py $1 $2 $3 > climb-$1-$2.out 2>&1
