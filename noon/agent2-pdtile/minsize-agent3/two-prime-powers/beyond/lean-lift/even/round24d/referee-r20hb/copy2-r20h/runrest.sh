#!/bin/bash
# R20h: the runs after the chain, one after the other (one process at a time).
cd /home/agent3/lean/lift-check/even/round24d/r20h/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
run() { name=$1; shift; date -u +"%H:%M:%S start $name" >> runall.log; $PY "$@" > run-$name.out 2> run-$name.err; echo "exit $? $name" >> runall.log; date -u +"%H:%M:%S end $name" >> runall.log; }
run ten17 sptest3.py ten17 31 600
run same25 sptest3.py same25 32 200
date -u +"%H:%M:%S start s5check" >> runall.log; $PY s5check.py 33 > s5check.out 2> s5check.err; echo "exit $? s5check" >> runall.log; date -u +"%H:%M:%S end s5check" >> runall.log
echo "rest done" >> runall.log
