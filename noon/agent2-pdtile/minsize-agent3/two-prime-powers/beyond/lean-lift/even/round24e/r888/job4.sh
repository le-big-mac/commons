#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/r888/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY patch2.py > patch2.out 2> patch2.err; echo patch2 $?
$PY patch3.py > patch3.out 2> patch3.err; echo patch3 $?
$PY walk24g.py 110 2 > walkG-2.out 2> walkG-2.err; echo walkG $?
$PY assemble.py > assemble.out 2> assemble.err; echo assemble $?
