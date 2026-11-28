#!/bin/bash
# stream D: structured decorations, one process at a time, each bounded to ten minutes
cd /home/agent3/lean/lift-check/even/kconst/referee-one
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
timeout 600 nice -n 15 $PY run_struct.py ee15 1 100 14 > st_ee15.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 2 60 75 75 > st_pl_75_75.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py z9 3 120 4 16 > st_z9.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 4 40 15 15 > st_pl_15_15.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py chain 5 90 > st_chain.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 6 30 75 15 > st_pl_75_15.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 7 30 45 15 > st_pl_45_15.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 8 40 45 45 > st_pl_45_45.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 9 40 105 105 > st_pl_105_105.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 10 30 105 15 > st_pl_105_15.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 11 30 105 21 > st_pl_105_21.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 12 30 105 35 > st_pl_105_35.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 13 40 225 75 > st_pl_225_75.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 14 30 63 21 > st_pl_63_21.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 15 30 63 63 > st_pl_63_63.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 16 30 35 35 > st_pl_35_35.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 17 30 225 225 > st_pl_225_225.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py random 18 30 45 > st_rand_45.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py random 19 30 15 > st_rand_15.out 2>&1
