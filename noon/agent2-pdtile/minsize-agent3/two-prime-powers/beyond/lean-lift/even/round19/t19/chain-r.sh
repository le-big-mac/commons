#!/bin/bash
# after the referees' reports: three runs one after the other (one process at a time)
cd "$(dirname "$0")"
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY named19b.py > named19b.out 2> named19b.err
$PY test_mm19.py 51 150 > test-mm19-51.out 2> test-mm19-51.err
$PY test_m19r.py 41 330 top > test-m19r-41top.out 2> test-m19r-41top.err
