#!/bin/bash
# sequential: one process at a time
cd /home/agent3/lean/lift-check/even/kwall/referee-w1/abcd
for spec in "exh 27 6" "exh 15 8" "exh 9 8" "exh 9 10" "exh 45 6" \
   "rnd 75 6 3000 2" "rnd 225 6 3000 2" "rnd 135 6 3000 2" "rnd 315 6 3000 2" "rnd 105 6 2000 2" "rnd 375 6 2000 2" \
   "rnd 45 8 2000 2" "rnd 135 8 2000 2" "rnd 75 8 2000 2" "rnd 315 8 1000 2" "rnd 225 8 1000 2" \
   "rnd 45 10 1500 2" "rnd 135 10 600 2" "rnd 75 10 1000 2" "rnd 225 10 400 2" "rnd 315 10 300 2" \
   "rnd 45 12 400 2" "rnd 135 12 150 2" "rnd 225 12 100 2" "rnd 27 12 300 2" "rnd 9 14 300 2" "rnd 45 14 100 2" "rnd 27 16 60 2" "rnd 9 16 100 2"; do
  timeout 700 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python t_single.py $spec
done > single.out 2>&1
echo done > single.done
