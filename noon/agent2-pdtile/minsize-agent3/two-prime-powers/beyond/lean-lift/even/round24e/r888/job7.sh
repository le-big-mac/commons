#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/r888/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY rev_patch3.py > rev_patch3.out 2> rev_patch3.err; echo rev_patch3 $?
$PY built888.py > built888.out 2> built888.err; echo built888 $?
$PY d11.py > d11.out 2> d11.err; echo d11 $?
$PY battery.py 220 5 > battery-5.out 2> battery-5.err; echo battery $?
