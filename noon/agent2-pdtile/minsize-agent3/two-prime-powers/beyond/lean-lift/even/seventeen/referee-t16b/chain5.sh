#!/bin/bash
# starts when chain4.sh has ended; one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16b
while pgrep -u agent3 -f 'bash chain4.sh' > /dev/null; do sleep 3; done
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B walk1222.py 51 270 > walk1222-51.out 2> walk1222-51.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B p66.py 32 150 > p66-32.out 2> p66-32.err
