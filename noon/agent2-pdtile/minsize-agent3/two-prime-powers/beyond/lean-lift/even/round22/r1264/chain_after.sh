#!/bin/bash
# R1264, after the reports: the runs of the third form, ONE process at a time, one after the other.
cd /home/agent3/lean/lift-check/even/round22/r1264/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY exhaust.py z3all > after-exhaust-z3all.out 2> after-exhaust-z3all.err
$PY exhaust.py z9all > after-exhaust-z9all.out 2> after-exhaust-z9all.err
$PY exhaust.py z27pairs > after-exhaust-z27pairs.out 2> after-exhaust-z27pairs.err
$PY t_pairs22.py 91 150 tree > after-pairs-tree-91.out 2> after-pairs-tree-91.err
$PY t_pairs22.py 92 90 tree few > after-pairs-treefew-92.out 2> after-pairs-treefew-92.err
$PY t_pairs22.py 93 60 odd few > after-pairs-oddfew-93.out 2> after-pairs-oddfew-93.err
$PY t_pairs22.py 94 120 climb > after-pairs-climb-94.out 2> after-pairs-climb-94.err
$PY t_w16.py 95 100 > after-w16-95.out 2> after-w16-95.err
$PY test_row22.py 96 150 > after-row22-96.out 2> after-row22-96.err
date > chain_after.done
