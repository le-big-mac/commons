#!/bin/bash
# starts when chain1.sh has ended; one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16b
while pgrep -u agent3 -f 'referee-t16b/chain1.sh|bash chain1.sh' > /dev/null; do sleep 3; done
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B chk15.py > chk15.out 2> chk15.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B p66.py 31 150 > p66-31.out 2> p66-31.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B walk.py sp 41 200 15 105 75 165 > walk-sp-41.out 2> walk-sp-41.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B walk.py trade 42 200 105 1155 525 > walk-trade-42.out 2> walk-trade-42.err
