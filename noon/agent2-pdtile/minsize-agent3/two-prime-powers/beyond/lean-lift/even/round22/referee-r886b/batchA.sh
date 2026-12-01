#!/bin/bash
# one process at a time, each through the wrapper
cd /home/agent3/lean/lift-check/even/round22/referee-r886b/ || exit 1
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P rremarks.py > rremarks.out 2> rremarks.err
$P rtab16.py > rtab16.out 2> rtab16.err
$P rdesc.py > rdesc.out 2> rdesc.err
$P rj0.py > rj0.out 2> rj0.err
$P rextra2.py > rextra2.out 2> rextra2.err
$P rcomb.py 150000 5 > rcomb.out 2> rcomb.err
$P rz15.py 40 7 > rz15.out 2> rz15.err
$P rboth14.py 30 8 > rboth14.out 2> rboth14.err
$P rexh.py 8,1,1,1,1,1,1 > rexh-8.out 2> rexh-8.err
$P rexh.py 10,1,1,1,1,1,1 > rexh-10.out 2> rexh-10.err
$P rlift.py 70 9 > rlift.out 2> rlift.err
$P rseed.py 14 100 51 > rseed14.out 2> rseed14.err
$P rseed.py 16 130 52 > rseed16.out 2> rseed16.err
date > batchA-done.txt
