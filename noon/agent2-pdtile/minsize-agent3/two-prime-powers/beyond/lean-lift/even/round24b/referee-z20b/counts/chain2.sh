#!/bin/bash
# one run after another (one process at a time), each through the wrapper
cd /home/agent3/lean/lift-check/even/round24b/referee-z20b/counts/
py() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B "$@"; }
run() { py walk.py "$@" > "walk-$1-$2-$4.out" 2>&1; }
py mkstart.py > mkstart.out 2>&1
py plant.py 5 0,0,297,297,504,504,738,738,756,756,325,325,730,730,1135,1135 planted106.txt > plant106.out 2>&1
py walk2.py p106 120 1 planted106.txt needN > walk2-p106-needN-1.out 2>&1
run c12 945 60 1
run c12 2835 40 3
run c16 2835 100 1
py walk2.py c16k 60 1 start664-405.txt > walk2-c16k-405-1.out 2>&1
py walk2.py c16k 60 2 start664-2835.txt > walk2-c16k-2835-2.out 2>&1
run c14 2835 80 1
run t866 14175 200 1
run p106 93555 90 2
echo done > chain2.done
