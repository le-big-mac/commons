#!/bin/bash
# one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t17a/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY rnamed.py > rnamed.out 2> rnamed.err
$PY rtest.py g7 3 230 > run-g7-3.out 2> run-g7-3.err
$PY rtest.py two7b 4 90 > run-two7b-4.out 2> run-two7b-4.err
$PY rtest.py a11 5 80 > run-a11-5.out 2> run-a11-5.err
$PY rtest.py free 6 220 > run-free-6.out 2> run-free-6.err
$PY rtest.py search-Nnot5 7 230 > run-search-Nnot5-7.out 2> run-search-Nnot5-7.err
$PY rtest.py search-N 8 230 > run-search-N-8.out 2> run-search-N-8.err
