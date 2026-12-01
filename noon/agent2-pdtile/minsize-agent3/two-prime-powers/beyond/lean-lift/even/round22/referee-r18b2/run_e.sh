#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/referee-r18b2/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B tabs3.py > tabs3.out 2> tabs3.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B numdiff.py > numdiff.out 2> numdiff.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B host3.py 51 150 > host3-51.out 2> host3-51.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B find664.py 52 140 > find664-52.out 2> find664-52.err
