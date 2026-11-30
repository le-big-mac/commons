#!/bin/bash
# first round of searches: three processes of fourteen minutes, one thread each, through the cap script
cd /home/agent3/lean/lift-check/even/round19/t18
P="nice -n 10 bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B srch18.py"
S=840
B18="2835:558,558,646,646,1355,1355,1463,1463,1555,1555,1599,1599,1924,1924,2037,2037,2381,2381"
$P 18 101 $S 5000 57604 seed 0 31185 36855 14175 8505 19845 seed=$B18 > r1-seed.out 2> r1-seed.err &
$P 18 102 $S 12000 57604 pairs 0 1485 1755 675 4725 6615 1215 3465 > r1-pairs.out 2> r1-pairs.err &
$P 18 103 $S 12000 57604 split:8,6,4 1 405 2835 > r1-864.out 2> r1-864.err &
wait
date -u +%H:%M:%S > run1.done
