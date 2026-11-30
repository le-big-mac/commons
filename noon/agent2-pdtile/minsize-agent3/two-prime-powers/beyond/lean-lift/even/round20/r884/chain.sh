#!/bin/bash
# R884: runs one after another (one process at a time)
cd /home/agent3/lean/lift-check/even/round20/r884/ || exit 1
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$P cand12.py 1 > cand12.out 2> cand12.err
$P edit_p.py > edit_p.out 2>&1
$P test_p88.py 4 100 > test_p88-4.out 2> test_p88-4.err
$P srch_rows.py 12 4 4 1 200 > srch_rows-1244.out 2> srch_rows-1244.err
$P srch_rows.py 10 6 4 1 200 > srch_rows-1064.out 2> srch_rows-1064.err
$P srch_rows.py 8 6 6 1 200 > srch_rows-866.out 2> srch_rows-866.err
