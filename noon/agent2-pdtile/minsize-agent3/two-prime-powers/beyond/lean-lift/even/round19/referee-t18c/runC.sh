#!/bin/bash
cd /home/agent3/lean/lift-check/even/round19/referee-t18c/
timeout 300 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rlift.py > lift1422.out 2> lift1422.err
timeout 300 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rtest.py named ../t18/extra_rows.txt > named.out 2> named.err
timeout 300 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rtest.py named mine-named.txt > mine-named.out 2> mine-named.err
timeout 400 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rtest.py fifteen 1 150 > fifteen.out 2> fifteen.err
timeout 700 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rtest.py rows 1 36 > rows-1.out 2> rows-1.err
date > runC.done
timeout 400 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py 8,6,4 pairs 4 250 31 bad > s2-864.out 2> s2-864.err
timeout 400 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rsearch.py 10,4,4 free 4 230 32 bad > s2-1044free.out 2> s2-1044free.err
date > runD.done
