#!/bin/bash
# the second batch of tests, one process at a time
cd /home/agent3/lean/lift-check/even/keven/e3
for w in "crit 2 1500" "S 2 3000" "M 2 1500" "P 2 1500" "R 2 300"; do
  set -- $w
  ( time bash ~/bin/cap2g.sh timeout 600 ~/welch/.venv/bin/python tests.py $1 $2 $3 ) > test-$1-$2.out 2>&1
done
echo finished > run_tests2.done
