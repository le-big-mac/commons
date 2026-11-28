#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY obs3b.py 3,5,7,11,13,17,19 11-17,13-19 > obs3b_7primes.out 2>&1
$PY inner.py 199 > inner_199.out 2>&1
$PY bigx.py 41 200 1 > bigx_41.out 2>&1
$PY bigx.py 47 200 2 > bigx_47.out 2>&1
echo done > chainD.done
