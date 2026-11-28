#!/bin/bash
# stream B: exhaustive runs, one process at a time, each bounded to ten minutes
cd /home/agent3/lean/lift-check/even/kconst/referee-one
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
timeout 600 nice -n 15 $PY run_exh.py 21 0 6 nozero 300 > exh_21_0_6.out 2>&1
timeout 600 nice -n 15 $PY run_exh.py 35 0 4 nozero 120 > exh_35_0_4.out 2>&1
timeout 600 nice -n 15 $PY run_exh.py 45 0 4 nozero 150 > exh_45_0_4.out 2>&1
timeout 600 nice -n 15 $PY run_exh.py 27 0 5 nozero 150 > exh_27_0_5.out 2>&1
