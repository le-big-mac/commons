#!/bin/bash
# the tests of result.md, one after the other (one process at a time), each under ten minutes
cd /home/agent3/lean/lift-check/even/kconst/three
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
run() { nice -n 15 timeout 590 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python test3.py "$@" > "test3-$1-$2-$3.out" 2>&1; }
run z9 0 9
run z27 0 4
run rnd 1 2500
run shaped 2 500
run rnd 3 2500
run shaped 4 500
