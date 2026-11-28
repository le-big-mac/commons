#!/bin/bash
# stream A: exhaustive runs, one process at a time, each bounded to ten minutes
cd /home/agent3/lean/lift-check/even/kconst/referee-one
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
timeout 600 nice -n 15 $PY run_exh.py 15 5 9 nozero 540 > exh_15_5_9.out 2>&1
timeout 600 nice -n 15 $PY run_exh.py 9 0 11 zero 540 > exh_9_z_0_11.out 2>&1
