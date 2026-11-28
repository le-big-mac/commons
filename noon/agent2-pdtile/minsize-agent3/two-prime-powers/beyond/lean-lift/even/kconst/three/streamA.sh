#!/bin/bash
# random-start hill-climbs, one after the other (one process at a time), each bounded by its own seconds argument
cd /home/agent3/lean/lift-check/even/kconst/three
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
run() { nice -n 15 timeout 590 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python hill.py "$@" > "hillA-$1-$2-$4.out" 2>&1; }
run 45 20 240 11
run 105 20 240 12
run 135 24 240 13
run 315 22 240 14
run 225 20 240 15
run 63 20 240 16
run 75 20 240 17
run 165 20 240 18
run 945 24 300 19
run 1155 20 300 20
