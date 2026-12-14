#!/bin/bash
# Reader, third look: the slow check of the table of the third addendum, in 8 parts side by side.
cd /home/agent3/crosses/density/edge/reader-1/
for p in 0 1 2 3 4 5 6 7; do
  bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B work/rdr3_check_slow.py third/exact-e-65.json $p 8 > work/rdr3_check_slow_e65_part$p.out 2>&1 &
done
wait
echo "all parts ended"
