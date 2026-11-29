#!/bin/bash
# lane C: started when the Lemma 7 family has ended
cd /home/agent3/lean/lift-check/even/nine/referee-n1a
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
while pgrep -f "run_check.py lem7 560 21" >/dev/null; do sleep 2; done
timeout 715 $PY run_check.py pat11 330 51 > pat11-51.out 2>&1
timeout 715 $PY run_check.py str11 330 52 > str11-52.out 2>&1
timeout 715 $PY run_check.py rand11 300 53 > rand11-53.out 2>&1
timeout 715 $PY run_small.py 160 54 > small-54.out 2>&1
timeout 715 $PY run_w1.py > w1.out 2>&1
timeout 715 $PY run_check.py ex 300 0 9 9 > ex9-nine.out 2>&1
timeout 715 $PY run_check.py ex 300 0 9 11 > ex9-eleven.out 2>&1
echo laneC done
