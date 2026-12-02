#!/bin/bash
# H24, after the reports: runs with the programs as they stand now, first lane (one after the other)
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
run() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B testh24.py "$1" "$2" "$3" "$4" $6 > "test3-$3-$4$5.out" 2> "test3-$3-$4$5.err"; }
run 800 51 all 1375 -part0 0/2
run 800 52 all 1375 -part1 1/2
run 200 53 C 875 "" ""
run 80 54 top 275 "" ""
run 100 55 c5 175 "" ""
echo lane D done
