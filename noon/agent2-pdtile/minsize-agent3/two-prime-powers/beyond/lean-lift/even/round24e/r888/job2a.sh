#!/bin/bash
# one process after the other, each through the wrapper
cd /home/agent3/lean/lift-check/even/round24e/r888/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY s888.py --check > s888.out 2> s888.err; echo s888 $?
$PY s888g.py > s888g.out 2> s888g.err; echo s888g $?
R888_NO=118 $PY s888.py > s888-118.out 2> s888-118.err; echo s888-118 $?
R888_NO=118 $PY s888g.py > s888g-118.out 2> s888g-118.err; echo s888g-118 $?
$PY built888.py > built888.out 2> built888.err; echo built888 $?
$PY d11.py > d11.out 2> d11.err; echo d11 $?
$PY battery.py 230 5 > battery-5.out 2> battery-5.err; echo battery $?
