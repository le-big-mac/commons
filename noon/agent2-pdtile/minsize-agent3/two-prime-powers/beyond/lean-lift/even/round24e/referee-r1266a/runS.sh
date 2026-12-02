#!/bin/bash
# second look: chain of single runs, one process at a time
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266a/ || exit 1
W="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$W top18.py 125 2000 61 > top18-125.out 2> top18-125.err
$W top18.py 875 1500 62 > top18-875.out 2> top18-875.err
$W top18.py 1925 1200 63 > top18-1925.out 2> top18-1925.err
$W top18.py 1225 1000 64 > top18-1225.out 2> top18-1225.err
$W top18.py 2275 800 65 > top18-2275.out 2> top18-2275.err
$W top18.py 625 1500 66 > top18-625.out 2> top18-625.err
date +%H:%M > runS.done
