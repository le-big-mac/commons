#!/bin/bash
# second round of searches: three processes of fourteen minutes
cd /home/agent3/lean/lift-check/even/round19/t18
P="nice -n 10 bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B srch18.py"
S=840
B18="2835:558,558,646,646,1355,1355,1463,1463,1555,1555,1599,1599,1924,1924,2037,2037,2381,2381"
$P 18 201 $S 4000 57604 seed 0 31185 36855 14175 8505 19845 2835 seed=$B18 tscale=0.1 > r2-seed-cold.out 2> r2-seed-cold.err &
$P 18 202 $S 12000 57604 split:10,4,4 1 405 2835 1215 > r2-1044.out 2> r2-1044.err &
$P 18 203 $S 12000 57604 split:14,2,2 1 405 2835 1215 > r2-1422.out 2> r2-1422.err &
wait
date -u +%H:%M:%S > run2.done
