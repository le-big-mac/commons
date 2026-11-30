#!/bin/bash
# waits for my first two searches, then two lanes, each one process at a time
cd /home/agent3/lean/lift-check/even/round19/referee-t18c/
while pgrep -u agent3 -f 'python -B rsearch[.]py (14,2,2|10,4,4) pairs 4 600' > /dev/null; do sleep 2; done
date > chain.started
bash runA.sh &
bash runB.sh &
wait
bash run37.sh 5 &
bash runC.sh &
wait
timeout 400 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py 14,2,2 free 4 200 33 bad '[244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]' > s2-1422free.out 2> s2-1422free.err
date > chain.done
