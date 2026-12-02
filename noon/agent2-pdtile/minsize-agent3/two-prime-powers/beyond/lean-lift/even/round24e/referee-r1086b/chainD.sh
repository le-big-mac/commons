#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/referee-r1086b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
B="56620,56620,69310,69310,76330,76330,81650,81650,88128,88128,110090,110090,226479,226479,230202,230202,239375,239375,299376,299376,333155,333155,374226,374226"
$P verify7.py 467775 $B 21 > verify7-a.out 2> verify7-a.err
B2=$(echo $B | tr ',' '\n' | awk '{print $1 % 8505}' | paste -sd,)
$P verify7.py 8505 $B2 21 > verify7-b.out 2> verify7-b.err
$P s7lists.py > s7lists.out 2> s7lists.err
date -u +%H:%M:%S > chainD.done
