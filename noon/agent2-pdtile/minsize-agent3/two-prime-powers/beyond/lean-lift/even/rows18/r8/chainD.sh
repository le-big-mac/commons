#!/bin/bash
cd /home/agent3/lean/lift-check/even/rows18/r8/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P climb864b.py 6,6,2,2,2 21 190 35 > c3-66222.out 2> c3-66222.err
$P climb864b.py 8,4,2,2,2 22 190 35 > c3-84222.out 2> c3-84222.err
date -u +"%H:%M:%S UTC" > chainD.done
