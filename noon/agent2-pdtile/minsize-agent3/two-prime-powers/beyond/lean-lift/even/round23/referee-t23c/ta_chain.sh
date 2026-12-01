#!/bin/bash
# one process at a time
cd /home/agent3/lean/lift-check/even/round23/referee-t23c/
for spec in "a 3 100000 130" "b 3 100000 130" "c 3 100000 60" "d 3 100000 80" "e 3 100000 50" "f 3 100000 120" "g 3 100000 150"; do
  set -- $spec
  bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B ta_run.py $1 $2 $3 $4 > ta_run_$1.out 2> ta_run_$1.err
done
date > ta_chain.done
