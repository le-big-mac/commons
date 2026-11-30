#!/bin/bash
# third round of searches: three processes of twelve minutes, three open rows that were not held before
cd /home/agent3/lean/lift-check/even/round19/t18
P="nice -n 10 bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B srch18.py"
S=720
$P 18 301 $S 12000 57604 split:10,6,2 1 405 2835 > r3-1062.out 2> r3-1062.err &
$P 18 302 $S 12000 57604 split:8,8,2 1 405 2835 > r3-882.out 2> r3-882.err &
$P 18 303 $S 12000 57604 split:15,3:rand 1 405 2835 3465 > r3-153.out 2> r3-153.err &
wait
date -u +%H:%M:%S > run3.done
