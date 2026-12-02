#!/bin/bash
# chain of single runs, one process at a time
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266a/ || exit 1
run() { name=$1; shift; bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B chk_l12.py "$@" > l12-$name.out 2> l12-$name.err; }
run shapes81 shapes 81 40000 2
run rand243 rand 243 15000 3
run rand405 rand 405 10000 4
run rand945 rand 945 8000 5
run rand2835 rand 2835 5000 6
run n8-405 n8 405 8000 7
run n8-2835 n8 2835 4000 8
run n8-2025 n8 2025 4000 9
run odd243 odd 243 15000 10
run odd945 odd 945 8000 11
run odd8505 odd 8505 2000 12
run rand1215 rand 1215 6000 13
date +%H:%M > runL.done
