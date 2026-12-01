#!/bin/bash
# agent3, 1 December 2026.  The third wave for twenty-four elements: pairs on Z_8505 with ten first splits held in turn; eleven processes of 75 minutes, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/twenty || exit 1
O=/home/agent3/lean/lift-check/even/twenty-four
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B annealpairs.py"
i=300
for sp in 10,1,1 10,1,1 8,2,2 6,3,3 7,3,2 5,4,3 9,2,1 6,4,2 4,4,4 5,5,2 8,3,1; do
  i=$((i+1)); name=$(echo $sp | tr ',' '-')
  $PY 12 $i 4500 30000 3204000 $sp 8505 > $O/q24-$i-$name.out 2> $O/q24-$i-$name.err &
done
wait
echo "third wave done: $(ls $O/q24-*.out | wc -l) output files"
