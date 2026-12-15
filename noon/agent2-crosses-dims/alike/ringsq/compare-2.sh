#!/bin/bash
# compare-2.sh : ringsq.py held against rings2.py as in compare-1.sh, on cases with SIX rings (the number of rings of the case of 102
# points; five inner slots, a table of 5 by 5 for the other rings): six rings of 5 and of 7 points with three neighbours, whole numbers
# asked for and the numbers of three layers (the old rule in both programs).  And one case with seven rings.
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
one 6 5 3 3 -1; one 6 5 3 3 2; one 6 5 3 3 0,1; one 6 5 3 3 none; one 6 7 3 3 -1; one 6 7 3 3 -1,2; one 6 7 3 3 none; one 6 5 4 3 -1
[ $bad = 0 ] && echo "ALL AGREE" || echo "SOMETHING DIFFERS"; exit $bad
