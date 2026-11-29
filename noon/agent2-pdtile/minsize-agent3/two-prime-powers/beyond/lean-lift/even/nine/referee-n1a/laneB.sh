#!/bin/bash
# lane B: started when the first climbing run of eleven elements has ended
cd /home/agent3/lean/lift-check/even/nine/referee-n1a
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
while pgrep -f "run_climb.py 11 540 12" >/dev/null; do sleep 2; done
timeout 715 $PY run_check.py ex 660 0 15 11 980628 1961256 > ex15-eleven-b.out 2>&1
timeout 715 $PY run_check.py lem6 200 41 > lem6-41.out 2>&1
timeout 715 $PY run_check.py unif9 120 42 > unif9-42.out 2>&1
timeout 715 $PY run_check.py unif11 120 43 > unif11-43.out 2>&1
timeout 715 $PY run_check.py ex 660 0 21 9 1554052 3108105 > ex21-nine-b.out 2>&1
echo laneB done
