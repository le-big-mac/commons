#!/bin/bash
# after the four families: (D2), (D3) against direct counts of the sixteen elements, then the search; one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t17b
while [ ! -e runmain.done ]; do sleep 3; done
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B d2test.py 105 120 > run-d2test-105.out 2> run-d2test-105.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B nbr.py 106 170 70 110 > run-nbr-106.out 2> run-nbr-106.err
date > run2.done
