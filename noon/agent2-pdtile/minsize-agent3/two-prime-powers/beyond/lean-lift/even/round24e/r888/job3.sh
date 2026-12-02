#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/r888/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY patch_last.py > patch_last.out 2> patch_last.err; echo patch_last $?
$PY cnt365.py > cnt365.out 2> cnt365.err; echo cnt365 $?
$PY built888.py > built888.out 2> built888.err; echo built888 $?
$PY d11.py > d11.out 2> d11.err; echo d11 $?
$PY walk24f.py 90 2 > walkF-2.out 2> walkF-2.err; echo walkF $?
$PY battery.py 230 5 > battery-5.out 2> battery-5.err; echo battery $?
