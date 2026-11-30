#!/bin/bash
# one process at a time: the row (12,4,4) on Z_15, structures of 7 for the fourteen elements, random heavy lists, deep trees of (12,4,4)
cd /home/agent3/lean/lift-check/even/round20/referee-r1064b/
timeout 330 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_fam.py z15_1244 300 > o-z15-1244.out 2> o-z15-1244.err
timeout 120 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_fam.py n7 80 3 > o-n7.out 2> o-n7.err
timeout 200 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_n7b.py 160 7 > o-n7b.out 2> o-n7b.err
timeout 280 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_fam.py rand105 240 4 > o-rand105.out 2> o-rand105.err
timeout 240 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_tree.py tree1244 180 6 > o-tree1244.out 2> o-tree1244.err
timeout 120 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rf_named2.py > o-named2.out 2> o-named2.err
date > chainB.done
