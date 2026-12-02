#!/bin/bash
# H24: the runs of the final programs, first lane (one after the other; never more than one process here)
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
run() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B testh24.py "$1" "$2" "$3" "$4" > "test2-$3-$4.out" 2> "test2-$3-$4.err"; }
run 240 21 exc 175
run 360 22 M 875
run 300 23 Eplus 1925
run 300 24 C 1925
run 240 25 top 1925
run 300 26 walk 1925
run 200 27 rand 1925
echo lane A done
