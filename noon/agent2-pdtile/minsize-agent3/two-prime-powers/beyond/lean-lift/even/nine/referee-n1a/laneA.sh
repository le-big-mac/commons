#!/bin/bash
# lane A: one process at a time, started when the first climbing run of nine elements has ended
cd /home/agent3/lean/lift-check/even/nine/referee-n1a
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
while pgrep -f "run_climb.py 9 540 11" >/dev/null; do sleep 2; done
timeout 715 $PY run_check.py ex 660 0 15 11 0 980628 > ex15-eleven-a.out 2>&1
timeout 715 $PY run_check.py pat9 280 31 > pat9-31.out 2>&1
timeout 715 $PY run_check.py rand9 240 32 > rand9-32.out 2>&1
timeout 715 $PY run_check.py ex 660 0 21 9 0 1554052 > ex21-nine-a.out 2>&1
echo laneA done
