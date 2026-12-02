#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266b/
for spec in "1925 11 70" "25025 12 80" "875 13 60" "1225 14 60" "9625 15 60"; do
  set -- $spec
  bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B n18ref.py $1 $2 $3 > n18-$1.out 2> n18-$1.err
done
date +%H:%M > run18.done
