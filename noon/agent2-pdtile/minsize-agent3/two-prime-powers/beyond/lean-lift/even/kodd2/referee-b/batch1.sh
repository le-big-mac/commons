#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd2/referee-b
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY r_pairs.py 5 2 7 1 11 240 > out_pairs_175.txt 2>&1 &
$PY r_pairs.py 5 3 7 1 12 240 > out_pairs_875.txt 2>&1 &
$PY r_pairs.py 5 1 7 2 13 240 > out_pairs_245.txt 2>&1 &
wait
$PY r_pairs.py 5 2 7 2 14 240 > out_pairs_1225.txt 2>&1 &
$PY r_pairs.py 5 2 11 1 15 240 > out_pairs_275.txt 2>&1 &
$PY r_pairs.py 5 1 7 3 16 240 > out_pairs_1715.txt 2>&1 &
wait
$PY r_pairs.py 7 2 11 1 17 200 > out_pairs_539.txt 2>&1 &
$PY r_yplus.py grid 5 11 21 200 > out_y_55.txt 2>&1 &
$PY r_yplus.py grid 7 11 22 200 > out_y_77.txt 2>&1 &
wait
$PY r_yplus.py grid 5 13 23 150 > out_y_65.txt 2>&1 &
$PY r_yplus.py k2 5 11 24 150 > out_k2_275.txt 2>&1 &
$PY r_yplus.py grid 5 7 25 150 > out_y_35.txt 2>&1 &
wait
$PY r_yplus.py k2 5 7 26 120 > out_k2_175.txt 2>&1 &
$PY r_yplus.py k2 7 5 27 120 > out_k2_245.txt 2>&1 &
$PY r_yplus.py grid 7 13 28 120 > out_y_91.txt 2>&1 &
wait
date > batch1.done
