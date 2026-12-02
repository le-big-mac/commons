#!/bin/bash
# second look: second chain of single runs, one process at a time
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266a/ || exit 1
W="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$W sums9.py > sums9.out 2> sums9.err
$W top18b.py 35 200 71 > top18b-35.out 2> top18b-35.err
$W top18b.py 175 150 72 > top18b-175.out 2> top18b-175.err
$W top18b.py 385 150 73 > top18b-385.out 2> top18b-385.err
$W top18b.py 455 150 74 > top18b-455.out 2> top18b-455.err
date +%H:%M > runS2.done
