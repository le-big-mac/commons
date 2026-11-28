#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY obs3.py > obs3.out 2>&1
$PY inner.py 43 > inner_43.out 2>&1
$PY inner.py 113 > inner_113.out 2>&1
echo done > chainC.done
