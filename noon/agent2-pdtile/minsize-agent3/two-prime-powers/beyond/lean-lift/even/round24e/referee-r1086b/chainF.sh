#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/referee-r1086b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P triple86.py > triple86.out 2> triple86.err
$P slices12.py 5 > slices12-5.out 2> slices12-5.err
$P slices12.py 7 > slices12-7.out 2> slices12-7.err
date -u +%H:%M:%S > chainF.done
