#!/bin/bash
# after the reports: one process at a time
cd /home/agent3/lean/lift-check/even/round22/r18b/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY test22c.py h8m 62 270 > test22c-h8m-62.out 2> test22c-h8m-62.err
$PY test_lv.py 65 140 > test_lv-65.out 2> test_lv-65.err
$PY test22c.py heavy 64 150 > test22c-heavy-64.out 2> test22c-heavy-64.err
$PY test22c.py mix 63 130 > test22c-mix-63.out 2> test22c-mix-63.err
$PY test_k20c.py 66 100 > test_k20c-66.out 2> test_k20c-66.err
