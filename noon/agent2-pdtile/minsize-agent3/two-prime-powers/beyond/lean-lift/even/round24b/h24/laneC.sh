#!/bin/bash
# H24: every structure of the table once, in two parts, one after the other
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B testh24.py 870 41 all 875 0/2 > test2-all0-875.out 2> test2-all0-875.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B testh24.py 870 42 all 875 1/2 > test2-all1-875.out 2> test2-all1-875.err
echo lane C done
