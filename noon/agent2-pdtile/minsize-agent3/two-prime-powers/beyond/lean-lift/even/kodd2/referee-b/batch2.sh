#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd2/referee-b
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY r_pairs2.py 5 2 7 1 31 210 > out_pairs2_175.txt 2>&1 &
$PY r_pairs2.py 5 2 7 2 32 210 > out_pairs2_1225.txt 2>&1 &
$PY r_pairs2.py 5 2 11 1 33 210 > out_pairs2_275.txt 2>&1 &
wait
date > batch2.done
