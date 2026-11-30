#!/bin/bash
# one chain: runs its jobs one after the other (so that three chains make at most three processes)
cd /home/agent3/lean/lift-check/even/seventeen/t17 || exit 1
for spec in "$@"; do
  set -- $spec
  bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B test17r.py $1 $2 $3 > runr-$1-$2.out 2> runr-$1-$2.err
done
