#!/bin/bash
# after runF: short searches on the columns II (rules R5, R6) and III (rules R2, R3, R6) of rows with odd classes;
# one process at a time; every local best is recounted exactly and held against its row (rcheck)
cd /home/agent3/lean/lift-check/even/round19/referee-t18c/
until [ -e runF.done ]; do /usr/bin/sleep 2; done
: > probes.out
for sp in 16,1,1 14,3,1 13,4,1 12,5,1 11,6,1 10,7,1 9,8,1 7,7,4 11,4,3 9,5,4 8,5,5 7,6,5 12,3,3 10,5,3 9,6,3 8,7,3; do
  timeout 60 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py $sp free 4 12 41 II >> probes.out 2>> probes.err
done
for sp in 13,5 11,7 9,9 7,7,4 8,5,5 7,6,5 9,5,4 11,5,2 13,3,2 9,7,2; do
  timeout 60 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py $sp free 4 12 42 III >> probes.out 2>> probes.err
done
for sp in 16,2 14,4 12,6 10,8; do
  timeout 60 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py $sp pairs 4 12 43 III >> probes.out 2>> probes.err
done
date > runG.done
