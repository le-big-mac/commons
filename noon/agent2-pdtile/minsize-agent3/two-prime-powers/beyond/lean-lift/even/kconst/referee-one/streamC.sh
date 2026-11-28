#!/bin/bash
# stream C: Lemma R, one process at a time, each bounded to ten minutes
cd /home/agent3/lean/lift-check/even/kconst/referee-one
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
timeout 600 nice -n 15 $PY rankR.py small > rankR_small.out 2>&1
timeout 600 nice -n 15 $PY rankR.py orb21 > rankR_orb21.out 2>&1
timeout 600 nice -n 15 $PY rankR.py struct 35 100000 11 80 > rankR_struct35.out 2>&1
timeout 600 nice -n 15 $PY rankR.py small35 35 4 > rankR_compl35.out 2>&1
timeout 600 nice -n 15 $PY rankR.py struct 105 100000 12 110 > rankR_struct105.out 2>&1
timeout 600 nice -n 15 $PY rankR.py struct 165 100000 13 80 > rankR_struct165.out 2>&1
timeout 600 nice -n 15 $PY rankR.py struct 1155 100000 14 60 > rankR_struct1155.out 2>&1
