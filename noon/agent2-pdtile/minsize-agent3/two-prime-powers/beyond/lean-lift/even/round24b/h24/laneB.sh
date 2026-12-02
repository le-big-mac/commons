#!/bin/bash
# H24: the runs of the final programs, second lane (one after the other; never more than one process here)
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
run() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B testh24.py "$1" "$2" "$3" "$4" > "test2-$3-$4.out" 2> "test2-$3-$4.err"; }
run 240 31 M 1225
run 300 32 Eplus 875
run 150 33 V 875
run 150 35 c5 875
run 100 36 top 175
run 100 37 top 275
run 150 38 rand 2275
echo lane B done
