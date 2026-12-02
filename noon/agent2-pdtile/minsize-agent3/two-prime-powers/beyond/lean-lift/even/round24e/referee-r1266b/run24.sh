#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266b/
for spec in "1575 21 170" "525 22 100" "4725 23 120" "17325 24 150" "675 25 60" "3465 26 60"; do
  set -- $spec
  bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B s24ref.py $1 $2 $3 > s24-$1.out 2> s24-$1.err
done
date +%H:%M > run24.done
