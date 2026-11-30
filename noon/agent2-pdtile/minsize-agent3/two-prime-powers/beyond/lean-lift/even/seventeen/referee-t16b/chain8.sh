#!/bin/bash
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16b
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B fam2.py deep3 81 100 > fam2-deep3-81.out 2> fam2-deep3-81.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B fam2.py q11 82 40 > fam2-q11-82.out 2> fam2-q11-82.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B fam2.py deep5 83 40 > fam2-deep5-83.out 2> fam2-deep5-83.err
