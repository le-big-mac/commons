#!/bin/bash
# Referee z20a: the last chain of short runs, one after another (one process at a time).
cd /home/agent3/lean/lift-check/even/round24b/referee-z20a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY tab20.py > tab20.out 2>&1
$PY misc2.py > misc2.out 2>&1
$PY edit5.py; $PY b24b.py > b24b.out 2>&1
cd author-copy || exit 1
a=$(date +%s); $PY test_a.py 2 900 > ../rerun-test_a-2.out 2>&1; b=$(date +%s); echo "seconds: $((b-a))" >> ../rerun-test_a-2.out
a=$(date +%s); $PY test_a.py 1 600 > ../rerun-test_a-1.out 2>&1; b=$(date +%s); echo "seconds: $((b-a))" >> ../rerun-test_a-1.out
a=$(date +%s); $PY builds.py seven31778 x > ../rerun-builds-31778.out 2>&1; b=$(date +%s); echo "seconds: $((b-a))" >> ../rerun-builds-31778.out
$PY iitab.py > ../rerun-iitab.out 2>&1
cd ..
$PY edit6.py; $PY split20.py 12 200 > split20-12.out 2>&1
