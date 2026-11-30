#!/bin/bash
# starts when chain3.sh has ended; one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16b
while pgrep -u agent3 -f 'bash chain3.sh' > /dev/null; do sleep 3; done
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B pairs945.py > pairs945.out 2> pairs945.err
