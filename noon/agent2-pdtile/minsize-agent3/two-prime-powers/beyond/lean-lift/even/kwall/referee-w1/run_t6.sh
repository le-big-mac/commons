#!/bin/bash
# stream $1 = a or b ; each run under the cap, one after another
cd /home/agent3/lean/lift-check/even/kwall/referee-w1
if [ "$1" = a ]; then
  for n in 16 18 20 22; do
    case $n in 16) c=1000;; 18) c=600;; 20) c=300;; 22) c=150;; esac
    for k in ns5 two heavy; do
      timeout 700 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python gen2.py $k $n $c $((n*7+1)) > t6-$k-$n.out 2>&1
    done
  done
else
  for n in 16 18 20 22; do
    case $n in 16) c=1000;; 18) c=600;; 20) c=300;; 22) c=150;; esac
    for k in ns7 deep2; do
      timeout 700 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python gen2.py $k $n $c $((n*11+2)) > t6-$k-$n.out 2>&1
    done
  done
  timeout 700 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python gen2.py deep3 22 150 5 > t6-deep3-22.out 2>&1
fi
date > t6-stream-$1.done
