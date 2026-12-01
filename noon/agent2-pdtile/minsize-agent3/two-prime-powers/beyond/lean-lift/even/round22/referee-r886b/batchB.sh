#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/referee-r886b/ || exit 1
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P rexh.py 6,3,1,1,1,1,1 > rexh-63.out 2> rexh-63.err
$P rexh.py 5,4,1,1,1,1,1 > rexh-54.out 2> rexh-54.err
$P rexh.py 8,3,1,1,1,1,1 > rexh-83.out 2> rexh-83.err
$P rexh.py 6,5,1,1,1,1,1 > rexh-65.out 2> rexh-65.err
$P rexh.py 6,3,3,1,1,1,1 20000 3 > rexh-633.out 2> rexh-633.err
$P rexh.py 4,3,3,1,1,1,1 30000 4 > rexh-433.out 2> rexh-433.err
$P rexh.py 7,4,1,1,1,1,1 20000 5 > rexh-74.out 2> rexh-74.err
$P rseed78.py > rseed78.out 2> rseed78.err
date > batchB-done.txt
