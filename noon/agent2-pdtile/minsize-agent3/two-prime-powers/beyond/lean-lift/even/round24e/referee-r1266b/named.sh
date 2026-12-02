#!/bin/bash
# recount of every multiset of the author's named*.txt (part 3 (6)) by remb.py, one after the other
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
: > named-recount.out; : > named-recount.err
for n in 8505 42525 59535 467775; do
  grep '|' ../r1266/named$n.txt | grep -v '^#' | while IFS= read -r line; do
    label="${line%|*}"; lst="$(echo "${line##*|}" | tr -d ' ')"
    echo "Z_$n: $label" >> named-recount.out
    $P remb.py $n "$lst" 2>> named-recount.err | grep -E "bad signings|\|E\| =|n_XY" >> named-recount.out
  done
done
# the two built multisets of the referee (Z_75)
echo "Z_75: built, B (16,2,2,2,2), both unions (10,2,2,2,2) with the class of ten (2^5) at 25" >> named-recount.out
$P remb.py 75 0,51,27,3,54,9,64,19,49,14,44,74 2>> named-recount.err | grep -E "classes modulo 5|bad signings|\|E\| =|n_XY|FF" >> named-recount.out
echo "Z_75: built, no union large: both unions one full group (4,4,4,2,2) at 25 with two elements beside it" >> named-recount.out
$P remb.py 75 0,0,30,15,45,51,55,10,10,5,35,35 2>> named-recount.err | grep -E "classes modulo 5|bad signings|\|E\| =|n_XY|FF" >> named-recount.out
