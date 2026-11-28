#!/bin/bash
# stream E: further runs, one process at a time, each bounded to ten minutes
cd /home/agent3/lean/lift-check/even/kconst/referee-one
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
timeout 600 nice -n 15 $PY run_struct.py planted 21 50 21 21 20 > st_pl_21_21.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 22 60 75 75 > st_pl_75_75_b.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 23 40 147 147 20 > st_pl_147_147.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 24 40 33 33 24 > st_pl_33_33.out 2>&1
timeout 600 nice -n 15 $PY run_struct.py planted 25 40 375 75 > st_pl_375_75.out 2>&1
timeout 600 nice -n 15 $PY run_exh.py 63 0 3 nozero 60 > exh_63_0_3.out 2>&1
timeout 600 nice -n 15 $PY run_exh.py 75 0 3 nozero 70 > exh_75_0_3.out 2>&1
timeout 600 nice -n 15 $PY run_exh.py 105 0 3 nozero 100 > exh_105_0_3.out 2>&1
timeout 600 nice -n 15 $PY rankR.py struct 33 100000 31 25 > rankR_struct33.out 2>&1
timeout 600 nice -n 15 $PY rankR.py struct 55 100000 32 25 > rankR_struct55.out 2>&1
timeout 600 nice -n 15 $PY rankR.py struct 77 100000 33 25 > rankR_struct77.out 2>&1
