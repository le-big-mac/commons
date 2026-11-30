#!/bin/bash
# one process at a time: constants, deep trees of the row (10,6,4), then a seeded search
cd /home/agent3/lean/lift-check/even/round20/referee-r1064b/
timeout 120 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_hc.py > o-hc.out 2> o-hc.err
timeout 300 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_tree.py tree1064 240 5 > o-tree1064.out 2> o-tree1064.err
cd search
timeout 480 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B mix20.py 10 0 9002 420 6000 213785 seed 1 3675 18375 25725 735 seed=15:10,5,1,1,11,12,3,3,9,9 > srchB.out 2> srchB.err
date > ../chainA.done
