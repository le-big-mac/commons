#!/bin/bash
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16b
while pgrep -u agent3 -f 'python -B p66b.py' > /dev/null; do sleep 2; done
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B walk2.py total 91 110 315 135 405 > walk2-total-91.out 2> walk2-total-91.err
