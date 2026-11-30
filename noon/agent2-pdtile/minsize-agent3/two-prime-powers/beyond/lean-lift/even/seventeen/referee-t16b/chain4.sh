#!/bin/bash
# starts when chain2.sh has ended; one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16b
while pgrep -u agent3 -f 'referee-t16b/chain2.sh|bash chain2.sh' > /dev/null; do sleep 3; done
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B walk.py total 43 240 945 315 > walk-total-43.out 2> walk-total-43.err
