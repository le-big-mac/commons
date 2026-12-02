#!/bin/bash
# R20h, after the reports: the runs for the referees' offers, one after the other (one process at a time; each stops by its own limit).
cd /home/agent3/lean/lift-check/even/round24d/r20h/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
run() { name=$1; shift; date -u +"%H:%M:%S start $name" >> runpost.log; $PY "$@" > post-$name.out 2> post-$name.err; echo "exit $? $name" >> runpost.log; date -u +"%H:%M:%S end $name" >> runpost.log; }
run named named3.py
run ref sptest5.py ref 41 230
run in sptest5.py in 42 100
run ten sptest5.py ten 43 90
run eleven sptest5.py eleven 44 60
run u22 sptest5.py u22 45 150
run refk sptest5.py refk 46 110
echo "all done" >> runpost.log
