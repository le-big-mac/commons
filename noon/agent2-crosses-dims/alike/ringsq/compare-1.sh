#!/bin/bash
# compare-1.sh : ringsq.py (exact, modulo a prime, the C program) held against rings2.py (floating point, numpy) pattern by pattern:
# the number of graphs and the number that pass, with the same tree (tree=greedy), no multipliers, no ring sums, and the same ring apart
# as the pattern stands (last = C - 1).  First with whole numbers asked for (need=; rings2.py with sieveall, so that it asks for
# them of B_1 whatever B_0 has), then with the numbers of H layers under the rule of
# rings2.py.  Then the multipliers' cut: the graphs that pass with the cut are as many as those that pass without it and have the least
# set in the cut's slot (both runs with the same ring apart, once the first ring and once the last, so that the slots are the same).
cd ~/crosses-dims/alike/ringsq || exit 1
PY="$HOME/vuza/.venv/bin/python -I"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; R2=$HOME/crosses-dims/alike/rings2.py; bad=0
mkdir -p compare
one() {   # C P K H need-or-none
  c=$1; p=$2; k=$3; h=$4; need=$5; tag="$c-$p-$k-$h-$(echo $need | tr ',-' '_m')"
  if [ "$need" = none ]; then a="nomult notrace"; b="nomult noring oldrule tree=greedy last=$((c - 1))"; else a="nomult notrace sieveall need=$need"; b="nomult noring tree=greedy last=$((c - 1)) need=$need"; fi
  nice -n 15 $PY $R2 $c $p $k $h 5 $a > compare/r2-$tag.out 2>&1 || { echo "rings2.py failed on $tag"; bad=1; }
  nice -n 15 $PY ringsq.py $c $p $k $h $b tag=cmp > compare/rq-$tag.out 2>&1 || { echo "ringsq.py failed on $tag"; bad=1; }
  $PY compare.py compare/r2-$tag.out compare/rq-$tag.out "$c rings of $p, $k neighbours, $( [ "$need" = none ] && echo "$h layers" || echo "numbers $need")" || bad=1
}
one 4 7 3 3 -1; one 4 7 3 3 2; one 4 7 3 3 -1,2; one 3 7 4 3 -1; one 3 7 4 3 0; one 3 7 4 3 1,-2; one 2 11 4 3 -1; one 3 11 4 3 0; one 3 11 4 3 -1; one 4 5 3 3 -1; one 4 5 4 3 0; one 5 5 4 3 -1; one 5 5 4 3 1; one 4 11 3 3 -1; one 4 7 4 3 -2
one 4 7 3 3 none; one 3 7 4 3 none; one 2 17 5 3 none; one 3 11 4 4 none; one 3 7 4 5 none; one 4 7 4 4 none; one 5 5 4 3 none; one 4 11 3 3 none
echo "== the multipliers' cut"
for t in "4 7 3 3 -1 0" "4 7 3 3 -1 3" "4 7 3 3 -1,2 0" "4 7 3 3 -1,2 3" "3 7 4 3 0 0" "3 11 4 3 0 2" "4 5 4 3 0 0" "4 5 4 3 0 3" "4 7 4 3 -2 0" "4 7 4 3 -2 3" "5 5 4 3 -1 0" "5 5 4 3 -1 4" "5 5 4 3 1 0" "5 5 4 3 1 4" "4 11 3 3 -1 0" "4 11 3 3 -1 3"; do
  set -- $t; tag="$1-$2-$3-$4-$(echo $5 | tr ',-' '_m')-last$6"
  nice -n 15 $PY ringsq.py $1 $2 $3 $4 noring need=$5 last=$6 tag=cmpm > compare/rqm-$tag.out 2>&1 || { echo "failed"; bad=1; }
  nice -n 15 $PY ringsq.py $1 $2 $3 $4 noring nomult need=$5 last=$6 tag=cmpn > compare/rqn-$tag.out 2>&1 || { echo "failed"; bad=1; }
  a=$(tail -1 compare/rqm-$tag.out | sed 's/.*pass in floating point too: \([0-9]*\).*/\1/'); b=$(tail -1 compare/rqn-$tag.out | sed "s/.*with the least set in the multipliers' slot: \([0-9]*\).*/\1/"); n=$(tail -1 compare/rqn-$tag.out | sed 's/.*pass in floating point too: \([0-9]*\).*/\1/')
  if [ "$a" = "$b" ] && [ -n "$a" ]; then echo "   $1 rings of $2, $3 neighbours, numbers $5, ring $6 apart: pass with the cut $a; without it $n, of which with the least set $b: AGREE"; else echo "   $t: with the cut $a, without $n, least $b: DIFFERENT"; bad=1; fi
done
[ $bad = 0 ] && echo "ALL AGREE" || echo "SOMETHING DIFFERS"; exit $bad
