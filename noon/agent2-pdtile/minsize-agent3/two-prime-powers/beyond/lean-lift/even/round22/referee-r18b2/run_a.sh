#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/referee-r18b2/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B hosttest.py 5 110 > hosttest-5.out 2> hosttest-5.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B alone.py 14 6 80 > alone-14-6.out 2> alone-14-6.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B alone.py 18 7 150 four > alone-18-four-7.out 2> alone-18-four-7.err
