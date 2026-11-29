#!/bin/bash
# run A (the lift to Z_945, three processes) and run B (six searches of fifteen minutes); one thread each, lowest priority
cd /home/agent3/lean/lift-check/even/sixteen
P="nice -n 19 bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
for k in 0 1 2; do $P lift7.py $k 3 > lift7-$k.out 2> lift7-$k.err & done
$P srch16.py 171 900 pairs 135 > srchB-135-a.out 2> srchB-135-a.err &
$P srch16.py 172 900 pairs 135 > srchB-135-b.out 2> srchB-135-b.err &
$P srch16.py 173 900 pairs 405 1215 > srchB-405-1215.out 2> srchB-405-1215.err &
$P srch16.py 174 900 pairs 945 > srchB-945-a.out 2> srchB-945-a.err &
$P srch16.py 175 900 pairs 945 > srchB-945-b.out 2> srchB-945-b.err &
$P srch16.py 176 900 pairs 225 675 > srchB-225-675.out 2> srchB-225-675.err &
wait
date -u +%H:%M:%S > run16b.done
