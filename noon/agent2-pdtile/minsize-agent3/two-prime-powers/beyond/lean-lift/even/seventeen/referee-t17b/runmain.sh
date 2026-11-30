#!/bin/bash
# the four families one after another: one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t17b
for spec in "fam 101 200" "cor5 102 200" "target 103 150" "near 104 250"; do
  set -- $spec
  bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B main17.py $1 $2 $3 > run-$1-$2.out 2> run-$1-$2.err
done
date > runmain.done
