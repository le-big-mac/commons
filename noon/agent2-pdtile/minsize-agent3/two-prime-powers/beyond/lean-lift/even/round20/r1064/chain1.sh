#!/bin/bash
# one process at a time: the two test runs of the row (12,4,4)
cd /home/agent3/lean/lift-check/even/round20/r1064/
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B t_1244.py 61 150 heavy 105 1155 1365 735 > t_1244-heavy-61.out 2> t_1244-heavy-61.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B t_1244.py 62 200 tree > t_1244-tree-62.out 2> t_1244-tree-62.err
date > chain1.done
