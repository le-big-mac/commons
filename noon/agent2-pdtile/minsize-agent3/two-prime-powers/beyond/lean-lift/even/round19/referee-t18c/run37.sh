#!/bin/bash
# one process at a time: a short annealing on the number of bad signings inside each of the 37 first splits (held),
# every local best recounted exactly and held against the columns of its row (rcheck)
cd /home/agent3/lean/lift-check/even/round19/referee-t18c/
: > loop37.out
for sp in 18 17,1 16,2 15,3 14,4 13,5 12,6 11,7 10,8 9,9 16,1,1 15,2,1 14,3,1 14,2,2 13,4,1 13,3,2 12,5,1 12,4,2 12,3,3 11,6,1 11,5,2 11,4,3 10,7,1 10,6,2 10,5,3 10,4,4 9,8,1 9,7,2 9,6,3 9,5,4 8,8,2 8,7,3 8,6,4 8,5,5 7,7,4 7,6,5 6,6,6; do
  mode=free
  case "$sp" in 16,2|14,4|12,6|10,8|14,2,2|12,4,2|10,6,2|10,4,4|8,8,2|8,6,4|6,6,6) mode=pairs;; esac
  timeout 60 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py $sp $mode 4 15 $1 bad >> loop37.out 2>> loop37.err
done
date > loop37.done
