# compare-1.sh : rings.py against rings2.py (with "nomult": no 1 put in a set, so that the counts must agree EXACTLY) on small cases,
# among them the control (four rings of 7 with three neighbours: the Coxeter graph).  NO case here has a graph that passes while the traces
# are in use (I had hoped for that from circuits: 3 and 5 rings of 7, and 3, 4, 5 rings of 11, with two neighbours; but a circuit has no
# packing in three layers or more): that is what compare-2.sh and compare-3.sh are for.  Then rings2.py as it
# runs (a 1 put): it must find a graph that passes wherever rings.py finds one.
# The print-outs of the single runs go to a scratch folder (first argument, or a new one under the system's temporary folder); the lines of this script's own print-out are kept beside it.
cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
O=${1:-$(mktemp -d)}/compare-1; mkdir -p $O
for c in "3 7 2 3" "5 7 2 3" "4 7 3 3" "3 7 4 3" "4 7 4 3" "3 11 2 4" "4 11 2 4" "5 11 2 4" "3 11 4 4" "4 11 3 4" "5 11 3 4" "3 13 4 3" "4 11 4 4" "3 11 6 4"; do
  n=$(echo $c | tr ' ' '-')
  ( ulimit -v 4000000; timeout 500 nice -n 15 $PY -I rings.py $c 20 > $O/r1-$n.out 2>&1; echo "exit $?" >> $O/r1-$n.out
    timeout 500 nice -n 15 $PY -I rings2.py $c 20 nomult > $O/r2n-$n.out 2>&1; echo "exit $?" >> $O/r2n-$n.out
    timeout 500 nice -n 15 $PY -I rings2.py $c 20 > $O/r2-$n.out 2>&1; echo "exit $?" >> $O/r2-$n.out )
  a=$(command grep -a "rings of" $O/r1-$n.out | tail -1 | sed 's/.*graphs in all; pass the sieve: \([0-9]*\); with a packing: \([0-9]*\); none: \([0-9]*\); not decided: \([0-9]*\).*/\1 \2 \3 \4/')
  b=$(command grep -a "rings of" $O/r2n-$n.out | tail -1 | sed 's/.*; pass the sieve: \([0-9]*\); with a packing: \([0-9]*\); none: \([0-9]*\); not decided: \([0-9]*\).*/\1 \2 \3 \4/')
  d=$(command grep -a "rings of" $O/r2-$n.out | tail -1 | sed 's/.*; pass the sieve: \([0-9]*\); with a packing: \([0-9]*\); none: \([0-9]*\); not decided: \([0-9]*\).*/\1 \2 \3 \4/')
  r=$(command grep -a "rings of" $O/r2n-$n.out | tail -1 | sed 's/.*ruled out by the traces: \([0-9]*\) graphs in \([0-9]*\) patterns; put through the sieve here: \([0-9]*\).*/\1 in \2 patterns, sieved \3/')
  t=$(command grep -a "rings of" $O/r1-$n.out | tail -1 | sed 's/.*: \([0-9]*\) graphs in all.*/\1/')
  echo "$c | graphs $t | rings.py (pass, packing, none, undecided): $a | rings2 nomult: $b | ruled out by traces: $r | rings2 with a 1 put: $d | exits $(tail -q -n 1 $O/r1-$n.out $O/r2n-$n.out $O/r2-$n.out | tr '\n' ' ')"
done
