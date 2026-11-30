#!/bin/bash
# one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16b
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B pairs105.py > pairs105.out 2> pairs105.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B r1222.py 21 270 > r1222-21.out 2> r1222-21.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B fam.py deep3 22 270 > fam-deep3-22.out 2> fam-deep3-22.err
