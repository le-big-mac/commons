#!/bin/bash
cd /home/agent3/lean/lift-check/even/rows18/r8/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P pairsref.py named864b.txt > pairsref.out 2> pairsref.err
$P climb864b.py 10,2,2,2,2 11 200 175 > c2-102222.out 2> c2-102222.err
$P climb864b.py 6,6,2,2,2 12 200 175 > c2-66222.out 2> c2-66222.err
$P climb864b.py 8,4,2,2,2 13 200 175 > c2-84222.out 2> c2-84222.err
date -u +"%H:%M:%S UTC" > chainC.done
