#!/bin/bash
# runs test kinds one after another, inside this folder; usage: chain.sh "kind seed count" ...
cd /home/agent3/lean/lift-check/even/kwall/w2 || exit 1
for job in "$@"; do
  set -- $job
  timeout 840 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python test_w2.py $1 $2 $3 > test-$1-$2.out 2>&1
done
