#!/bin/bash
# one process at a time: the two searches run one after the other
cd /home/agent3/lean/lift-check/even/round22/referee-r18a3/
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B pairsrch.py alpha 250 11 5 5 7 11 > srch-alpha-1.out 2> srch-alpha-1.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B pairsrch.py free 200 12 5 5 7 11 > srch-free-1.out 2> srch-free-1.err
date > chain1.done
