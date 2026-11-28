#!/bin/bash
# one process at a time; each run is short
cd /home/agent3/lean/lift-check/even/kodd3/referee-t
run() { timeout 170 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python c6_test.py "$@" > "c6_$1_s$2.out" 2>&1 || echo "run $* ended with status $?" >> "c6_$1_s$2.out"; }
run 75 11 3000 12
run 525 12 1500 14
run 735 13 1200 14
run 315 14 1500 14
run 1575 15 500 14
run 3675 16 250 14
run 2625 17 250 14
run 825 18 60 16
date > c6_done.txt
