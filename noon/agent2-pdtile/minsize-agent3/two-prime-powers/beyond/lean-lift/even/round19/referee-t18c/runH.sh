#!/bin/bash
# after the chain: the first splits of the loop again, with the corrected cooling (they ran hot the first time)
cd /home/agent3/lean/lift-check/even/round19/referee-t18c/
until [ -e chain.done ]; do /usr/bin/sleep 2; done
: > loop37b.out
for sp in 17,1 16,2 15,3 14,4 13,5 12,6 11,7 10,8; do
  mode=free
  case "$sp" in 16,2|14,4|12,6|10,8) mode=pairs;; esac
  timeout 60 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py $sp $mode 4 15 6 bad >> loop37b.out 2>> loop37b.err
done
date > runH.done
