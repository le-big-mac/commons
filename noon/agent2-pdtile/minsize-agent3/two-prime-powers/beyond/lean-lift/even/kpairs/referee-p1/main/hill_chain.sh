#!/bin/bash
cd /home/agent3/lean/lift-check/even/kpairs/referee-p1/main
timeout 400 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python hillref.py $1 $2 $3 $4 $5 $6 > hillref-p$1-a$2-s$5.out 2>&1
