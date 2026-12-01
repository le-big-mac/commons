#!/bin/bash
# one process at a time: the named multisets, the built family f4, fourteen elements
cd /home/agent3/lean/lift-check/even/round22/r18b/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY test22b.py named 1 5 > named-record.out 2> named-record.err
$PY test22b.py named8 1 5 > named8.out 2> named8.err
$PY test22b.py f4 41 300 > test22b-f4-41.out 2> test22b-f4-41.err
$PY test_z18.py 14 44 120 > test_z18-14-44.out 2> test_z18-14-44.err
