#!/bin/bash
# H24, after the reports: two more runs with the programs as they stand now
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B testh24.py 70 71 rand 275 > test3-rand-275.out 2> test3-rand-275.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B testh24.py 120 72 clow 175 > test3-clow-175.out 2> test3-clow-175.err
echo lane F done
