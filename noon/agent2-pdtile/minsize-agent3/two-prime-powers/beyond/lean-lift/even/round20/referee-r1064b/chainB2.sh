#!/bin/bash
cd /home/agent3/lean/lift-check/even/round20/referee-r1064b/
timeout 100 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_named2.py > o-named2.out 2> o-named2.err
timeout 190 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_p105.py 150 9 > o-p105.out 2> o-p105.err
date > chainB2.done
