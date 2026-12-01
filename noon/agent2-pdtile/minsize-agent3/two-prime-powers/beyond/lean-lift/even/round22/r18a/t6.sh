#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/r18a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY namedB.py c1044 230 > fam-named-c1044.out 2> fam-named-c1044.err
$PY namedB.py c864 230 > fam-named-c864.out 2> fam-named-c864.err
