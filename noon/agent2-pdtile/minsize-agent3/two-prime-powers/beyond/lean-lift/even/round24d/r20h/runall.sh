#!/bin/bash
# R20h: the test runs, one after the other (one process at a time); each stops by its own time limit, far below fifteen minutes.
cd /home/agent3/lean/lift-check/even/round24d/r20h/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
run() { name=$1; shift; date -u +"%H:%M:%S start $name" >> runall.log; $PY "$@" > run-$name.out 2> run-$name.err; echo "exit $? $name" >> runall.log; date -u +"%H:%M:%S end $name" >> runall.log; }
run in sptest.py in 11 100000 300
run recvar recvar.py 12 700
run noncong sptest.py noncong 13 100000 250
run same sptest.py same 14 100000 200
run ten sptest.py ten 15 100000 150
run eleven sptest.py eleven 16 100000 150
run nine sptest2.py nine 17 100000 200
run level2 sptest2.py level2 18 100000 200
run notheavy sptest2.py notheavy 19 100000 200
run seventeen sptest2.py seventeen 20 100000 600
run mixed sptest2.py mixed 21 100000 300
run cross sptest2.py cross 22 100000 250
echo "all done" >> runall.log
