#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P top5.py 25 51 45 > top5-25.out 2> top5-25.err
$P top5.py 125 52 45 > top5-125.out 2> top5-125.err
$P hc18b.py 1225 61 75 > hc18b-1225.out 2> hc18b-1225.err
$P hc18b.py 1925 62 75 > hc18b-1925.out 2> hc18b-1925.err
$P hc18b.py 875 63 60 > hc18b-875.out 2> hc18b-875.err
$P all5ref.py 2 0 > all5ref-0.out 2> all5ref-0.err
$P all5ref.py 2 1 > all5ref-1.out 2> all5ref-1.err
date +%H:%M > run3.done
