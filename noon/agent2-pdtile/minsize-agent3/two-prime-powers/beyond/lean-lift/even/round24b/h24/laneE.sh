#!/bin/bash
# H24, after the reports: runs with the programs as they stand now, second lane (one after the other)
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
run() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B testh24.py "$1" "$2" "$3" "$4" $6 > "test3-$3-$4$5.out" 2> "test3-$3-$4$5.err"; }
run 800 61 all 875 -part0 0/2
run 800 62 all 875 -part1 1/2
run 800 63 all 125 "" ""
run 200 64 C 1925 "" ""
run 100 65 exc 175 "" ""
echo lane E done
