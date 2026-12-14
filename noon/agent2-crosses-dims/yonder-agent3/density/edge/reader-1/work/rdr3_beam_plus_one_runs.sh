#!/bin/bash
cd /home/agent3/crosses/density/edge/reader-1/
i=0
for args in "8 10 5 58" "8 10 6 69" "10 10 3 43" "10 10 4 58" "9 10 3 39" "8 11 3 38" "9 10 4 52" "8 12 3 42"; do
  i=$((i+1))
  bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B work/rdr3_beam_plus_one.py 600 $args > work/rdr3_beam_plus_one_b$i.out 2>&1 &
done
wait
cat work/rdr3_beam_plus_one_b?.out
