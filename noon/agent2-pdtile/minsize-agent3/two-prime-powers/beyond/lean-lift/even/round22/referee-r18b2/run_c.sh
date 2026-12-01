#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/referee-r18b2/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B named18.py > named18.out 2> named18.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B find636.py 31 240 > find636-31.out 2> find636-31.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B big25.py 33 150 > big25-33.out 2> big25-33.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B climb18.py 32 200 > climb18-32.out 2> climb18-32.err
