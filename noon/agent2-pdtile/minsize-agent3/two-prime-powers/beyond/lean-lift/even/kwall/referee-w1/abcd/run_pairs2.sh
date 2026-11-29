#!/bin/bash
cd /home/agent3/lean/lift-check/even/kwall/referee-w1/abcd
for seed in 2 3; do
for spec in "45 6 6" "45 6 8" "45 8 8" "45 4 6" "45 2 10" "45 6 10" "45 8 10" "45 10 10" "45 10 12" "45 12 12" "45 4 12" "45 2 12" \
            "135 6 6" "135 8 8" "135 6 10" "135 10 10" "135 10 12" "27 6 6" "27 6 8" "27 10 10" "81 6 6" "81 10 10" \
            "315 6 6" "315 6 8" "315 6 10" "315 10 10" "75 6 10" "75 10 10" "75 10 12" "225 6 6" "225 6 10" "225 10 10" "225 10 12" "15 6 10" "15 10 10" "15 10 12" "105 10 10" "405 6 6" "405 6 10"; do
  timeout 700 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python t_pairs.py $spec 80 $seed
done; done > pairs2.out 2>&1
echo done > pairs2.done
