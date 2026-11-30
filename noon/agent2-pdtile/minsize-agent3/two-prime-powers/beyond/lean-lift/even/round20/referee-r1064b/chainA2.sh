#!/bin/bash
# one process at a time: random types on Z_15 that are not made of pairs, then a third search seeded with the best multiset of level 1
cd /home/agent3/lean/lift-check/even/round20/referee-r1064b/
timeout 150 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_h.py 110 31 > o-h.out 2> o-h.err
timeout 260 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_fam.py z15odd 220 21 > o-z15odd.out 2> o-z15odd.err
cd search
timeout 460 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B mix20.py 10 0 9003 360 6000 213785 seed 1 3675 18375 25725 seed=525:10,20,55,249,252,365,366,400,423,474 > srchC.out 2> srchC.err
date > ../chainA2.done
