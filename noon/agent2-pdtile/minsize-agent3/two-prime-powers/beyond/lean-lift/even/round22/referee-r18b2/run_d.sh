#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/referee-r18b2/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rowtest3.py six 42 170 > rowtest3-six-42.out 2> rowtest3-six-42.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rowtest3.py nbr 43 130 > rowtest3-nbr-43.out 2> rowtest3-nbr-43.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rowtest3.py big 44 80 > rowtest3-big-44.out 2> rowtest3-big-44.err
