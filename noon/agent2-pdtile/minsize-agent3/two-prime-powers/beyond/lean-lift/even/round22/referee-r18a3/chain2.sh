#!/bin/bash
# one process at a time: the runs follow one another
cd /home/agent3/lean/lift-check/even/round22/referee-r18a3/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY fam.py 380 21 5 5 7 11 > fam-1.out 2> fam-1.err
$PY l5.py 110 31 4 25 7 > l5-1.out 2> l5-1.err
$PY l5.py 110 32 3 125 7 > l5-2.out 2> l5-2.err
$PY nbr.py 200 41 > nbr-1.out 2> nbr-1.err
$PY fam.py 220 22 5 25 7 > fam-2.out 2> fam-2.err
date > chain2.done
