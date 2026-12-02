#!/bin/bash
# one process at a time, each run short; outputs beside the programs
cd /home/agent3/lean/lift-check/even/round24e/r10104/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY t_top10.py 15 110 > tp-topplus-15.out 2> tp-topplus-15.err
$PY t_plus10.py tree35 15 70 > tp-tree35plus-15.out 2> tp-tree35plus-15.err
$PY t_plus10.py tree5 15 70 > tp-tree5plus-15.out 2> tp-tree5plus-15.err
$PY t_plus10.py forced7 15 50 > tp-forced7plus-15.out 2> tp-forced7plus-15.err
date > chain4.done
