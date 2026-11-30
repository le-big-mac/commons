#!/bin/bash
cd /home/agent3/lean/lift-check/even/round19/referee-t18c/
timeout 200 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py 10,6,2 pairs 4 110 21 III > iii-1062.out 2> iii-1062.err
timeout 200 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py 8,8,2 pairs 4 110 22 III > iii-882.out 2> iii-882.err
timeout 200 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py 15,3 free 4 130 23 III > iii-153.out 2> iii-153.err
date > runB.done
