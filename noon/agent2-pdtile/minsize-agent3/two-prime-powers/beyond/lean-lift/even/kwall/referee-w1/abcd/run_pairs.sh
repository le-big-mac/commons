#!/bin/bash
# sequential: one process at a time
cd /home/agent3/lean/lift-check/even/kwall/referee-w1/abcd
for spec in "45 6 6" "45 6 8" "45 8 8" "45 4 6" "45 2 6" "45 2 10" "45 6 10" "45 8 10" "45 10 10" "45 10 12" "45 12 12" \
            "135 6 6" "135 6 8" "135 8 8" "135 6 10" "135 8 10" "135 10 10" "9 6 6" "9 10 10" "27 6 6" "27 8 8" "27 6 10" \
            "315 6 6" "315 6 10" "315 10 10" "75 10 10" "225 6 10" "225 10 10" "225 10 12" "15 6 6" "15 10 10" "81 6 6" "81 8 10"; do
  timeout 700 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python t_pairs.py $spec 60 1
done > pairs.out 2>&1
echo done > pairs.done
