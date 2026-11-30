#!/bin/bash
# eight searches of one hundred minutes, one thread each, at the lowest priority, each through the cap script
cd /home/agent3/lean/lift-check/even/eighteen
P="nice -n 19 bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B srchm.py"
S=6000
$P 20 231 $S 12000 218838 pairs 405 > t20-405-a.out 2> t20-405-a.err &
$P 20 232 $S 12000 218838 pairs 405 > t20-405-b.out 2> t20-405-b.err &
$P 20 233 $S 12000 218838 pairs 135 > t20-135.out 2> t20-135.err &
$P 20 234 $S 12000 218838 pairs 945 > t20-945.out 2> t20-945.err &
$P 22 241 $S 10000 835224 pairs 405 > t22-405.out 2> t22-405.err &
$P 22 242 $S 10000 835224 pairs 135 > t22-135.out 2> t22-135.err &
$P 18 251 $S 30000 57604 pairs 2835 > t18-2835.out 2> t18-2835.err &
$P 18 252 $S 30000 57604 pairs 405 1215 > t18-405-1215.out 2> t18-405-1215.err &
wait
date -u +%H:%M:%S > run20.done
