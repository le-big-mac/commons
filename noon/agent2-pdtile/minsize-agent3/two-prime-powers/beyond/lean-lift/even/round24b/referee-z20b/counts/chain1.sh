#!/bin/bash
# one run after another (one process at a time), each through the wrapper
cd /home/agent3/lean/lift-check/even/round24b/referee-z20b/counts/
run() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B walk.py "$@" > "walk-$1-$2-$4.out" 2>&1; }
run p106 8505 150 1
run p106 93555 150 2
run p106 6075 100 3
run c12 945 60 1
run c12 675 40 2
run c12 2835 60 3
run c16 2835 120 1
run c16 14175 120 2
run c14 2835 90 1
run c14 945 60 2
run t866 14175 240 1
echo done > chain1.done
