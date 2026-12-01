#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/r18a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY namedB.py c1422 230 > fam-named-c1422.out 2> fam-named-c1422.err
$PY namedB.py c666 230 > fam-named-c666.out 2> fam-named-c666.err
