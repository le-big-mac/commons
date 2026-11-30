#!/bin/bash
cd /home/agent3/lean/lift-check/even/rows18/r8/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P named864.py named864b.txt > named864b.out 2> named864b.err
$P planted.py > planted.out 2> planted.err
$P climb864.py 10,2,2,2,2 1 250 175 > c-102222.out 2> c-102222.err
$P climb864.py 6,6,2,2,2 2 220 175 > c-66222.out 2> c-66222.err
$P climb864.py 8,4,2,2,2 3 220 175 > c-84222.out 2> c-84222.err
$P after864.py test rand 3 170 > a-rand.out 2> a-rand.err
date -u +"%H:%M:%S UTC" > chainB.done
