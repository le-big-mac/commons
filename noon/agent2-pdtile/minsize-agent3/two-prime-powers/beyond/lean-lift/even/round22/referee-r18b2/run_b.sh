#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/referee-r18b2/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rowtest.py nbr 21 200 > rowtest-nbr-21.out 2> rowtest-nbr-21.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rowtest.py big 22 130 > rowtest-big-22.out 2> rowtest-big-22.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rowtest.py loose 23 90 > rowtest-loose-23.out 2> rowtest-loose-23.err
