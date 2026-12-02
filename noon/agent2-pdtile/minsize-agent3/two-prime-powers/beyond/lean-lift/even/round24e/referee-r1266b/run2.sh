#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P sing.py > sing.out 2> sing.err
$P s24one.py 1575 31 110 one > s24one-1575.out 2> s24one-1575.err
$P s24one.py 525 32 80 one > s24one-525.out 2> s24one-525.err
$P s24one.py 4725 33 80 oneany > s24one-4725.out 2> s24one-4725.err
$P hc18.py 175 41 80 > hc18-175.out 2> hc18-175.err
$P hc18.py 1925 42 80 > hc18-1925.out 2> hc18-1925.err
$P hc18.py 875 43 70 > hc18-875.out 2> hc18-875.err
$P hc18.py 1225 44 70 > hc18-1225.out 2> hc18-1225.err
date +%H:%M > run2.done
