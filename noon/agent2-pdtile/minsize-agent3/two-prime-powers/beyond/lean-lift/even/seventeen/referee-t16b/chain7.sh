#!/bin/bash
# starts when chain5.sh has ended; one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16b
while pgrep -u agent3 -f 'bash chain5.sh' > /dev/null; do sleep 3; done
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B chk_named.py > chk_named.out 2> chk_named.err
