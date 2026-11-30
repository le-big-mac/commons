#!/bin/bash
# agent3, 30 November 2026.  Stage 1: the first split held, on Z_405 (twice as often) and Z_1215; one process for each of the six
# first splits that the eighteen-element text leaves open, and one for (6,6,6) as the trial of the instrument (my earlier search,
# eighteen/s18-405.out, met 57572 there).  Seven processes of thirty minutes, one thread each, at the lowest priority.
cd /home/agent3/lean/lift-check/even/round19/mine/open18
P="nice -n 19 bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B srchopen.py"
S=1800; k=0
for row in 10,6,2 15,3 8,8,2 14,2,2 10,4,4 8,6,4 6,6,6; do
  k=$((k + 1)); name=$(echo $row | tr -d ,)
  $P 18 $((400 + k)) $S 12000 57604 split:$row 1 405 405 1215 > s1-$name.out 2> s1-$name.err &
done
wait
date -u +%H:%M:%S > stage1.done
