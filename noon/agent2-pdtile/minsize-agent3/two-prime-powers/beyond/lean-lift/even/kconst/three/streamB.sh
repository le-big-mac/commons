#!/bin/bash
# hill-climbs that start from the structured decorations (chains, overlays), then random restarts; one process at a time
cd /home/agent3/lean/lift-check/even/kconst/three
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export HILL_SMAX=1500000
run() { nice -n 15 timeout 590 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python hill.py "$@" > "hillB-$1-$2-$4.out" 2>&1; }
# Z_27: chain of pairs, depth 3
run 27 24 200 31 1^2,2^2,3^2,6^2,9^2,18^2
# Z_135: chain of 3 (pairs, depth 3) times pairs for 5
run 135 26 300 32 5^2,10^2,15^2,30^2,45^2,90^2,27^2,54^2,81^2,108^2
# Z_45: chain depth 2 with fours at the deepest level, overlay of 5 on the same elements
run 45 24 240 33 1^2,2^2,3^2,6^2,12^2,24^2,9^2,18^2,27^2,36^2
# Z_15: the product of odd structures (one element in each nonzero class mod 3 and mod 5) with room to grow
run 15 22 200 34 3,5,6,9,10,12
# Z_105: twelve singles (odd product), with room to grow
run 105 24 300 35 15,30,45,60,75,90,21,42,63,84,35,70
# Z_81: chain of pairs depth 4
run 81 28 300 36 1^2,2^2,3^2,6^2,9^2,18^2,27^2,54^2
# Z_315: overlay 3-chain depth 2, 5, 7
run 315 24 300 37 35^2,70^2,105^2,210^2,63^2,126^2,189^2,252^2
