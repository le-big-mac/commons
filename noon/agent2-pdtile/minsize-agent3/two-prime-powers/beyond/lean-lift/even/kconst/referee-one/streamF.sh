#!/bin/bash
# stream F: Lemma R in the graph form and for larger g (ranks modulo two primes); hand-built cases for Lemma P' with p = 11
# one process at a time, each bounded to ten minutes
cd /home/agent3/lean/lift-check/even/kconst/referee-one
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
timeout 600 nice -n 15 $PY bip_check.py > bip_check.out 2>&1
timeout 600 nice -n 15 $PY extra_cases.py > extra_cases.out 2>&1
timeout 600 nice -n 15 $PY rankR_mod.py 105 41 20 > rankRmod_105.out 2>&1
timeout 600 nice -n 15 $PY rankR_mod.py 1155 42 100 > rankRmod_1155.out 2>&1
timeout 600 nice -n 15 $PY rankR_mod.py 385 43 40 > rankRmod_385.out 2>&1
timeout 600 nice -n 15 $PY rankR_mod.py 165 44 30 > rankRmod_165.out 2>&1
