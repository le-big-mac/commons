#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/r18b/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY second_count.py > second_count.out 2> second_count.err
$PY test_z18.py 18 43 660 > test_z18-18-43.out 2> test_z18-18-43.err
