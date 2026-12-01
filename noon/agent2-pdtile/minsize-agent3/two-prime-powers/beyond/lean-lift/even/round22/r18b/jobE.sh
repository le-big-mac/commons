#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/r18b/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY test_z18.py 14 45 100 > test_z18-14-45.out 2> test_z18-14-45.err
$PY test22b.py heavy 52 240 > test22b-heavy-52.out 2> test22b-heavy-52.err
