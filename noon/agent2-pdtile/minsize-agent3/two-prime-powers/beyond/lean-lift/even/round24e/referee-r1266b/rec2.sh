#!/bin/bash
# second look: recounts of the multisets that the revised text names (statement 4, statement 10), by remb.py
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
: > rec2.out; : > rec2.err
run() { echo "== Z_$1: $3" >> rec2.out; $P remb.py $1 "$2" 2>> rec2.err | grep -E "split level|classes modulo 5|bad signings|\|E\| =|overlaps|III outside|n_XY|FF|ASSERTED" >> rec2.out; }
run 1215 972,732,249,978,15,996,730,1000,55,245,1055,650 "the first referee's twelve pairs, X (8,2,2): III deg 63776 by the text"
run 1215 0,0,981,252,18,504,730,1000,55,245,1055,650 "Remark E2': III deg 64096, III outside F_0 67296 by the text"
run 27 0,0,9,9,18,18,1,10,19,2,11,20 "Remark O (i): 128 signings of E in III deg by the text"
run 15 0,6,12,3,9,9,4,4,4,14,14,14 "Remark O (ii), the author's multiset: S' 6640, N' 22880, 3200 in both by the text"
run 75 0,6,12,3,9,9,4,4,4,14,14,14 "Remark O (ii), the author's multiset on Z_75"
run 75 0,51,27,3,54,9,64,19,49,14,44,74 "Remark O (ii), the second referee's multiset of the first look (named.sh, named-recount.out)"
