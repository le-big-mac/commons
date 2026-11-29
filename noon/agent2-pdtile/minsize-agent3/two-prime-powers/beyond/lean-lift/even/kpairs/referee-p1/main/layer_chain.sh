#!/bin/bash
cd /home/agent3/lean/lift-check/even/kpairs/referee-p1/main
for cfg in "5 2 20 20000 51" "5 3 16 10000 52" "7 2 28 6000 53" "7 3 16 4000 54" "11 2 44 2500 55" "13 2 30 1500 56" "5 1 40 20000 57"; do set -- $cfg
  timeout 330 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python layer.py $cfg > layer-p$1-b$2-s$5.out 2>&1
done
date > layer-done.txt
