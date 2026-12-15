# compare-2.sh : a test of rings2.py's two cuts where MANY graphs pass.  With "need=" the numbers asked for are small whole numbers
# (for a rational number the sieve's step from B_1 to every B_j holds, so the traces' condition is a necessary one here too).  Three runs
# for each case:
#   A  notrace nomult : the plain sieve                         -> pass count a, and w = those of them with a 1 in the chosen set
#   B  nomult         : the traces used                         -> pass count must be a
#   D                 : the traces used and a 1 put in one set  -> pass count must be w
# A line ends in SAME or DIFFERENT.
# The print-outs of the single runs go to a scratch folder (first argument, or a new one under the system's temporary folder); the lines of this script's own print-out are kept beside it.
cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
O=${1:-$(mktemp -d)}/compare-2; mkdir -p $O
num() { command grep -a "rings of" $1 | tail -1 | sed "s/.*; $2: \([0-9]*\).*/\1/"; }
while read c p k need; do
  n=$c-$p-$k-$(echo $need | tr ',' '_')
  ( ulimit -v 4000000
    timeout 900 nice -n 15 $PY -I rings2.py $c $p $k 3 20 notrace nomult need=$need > $O/A-$n.out 2>&1; echo "exit $?" >> $O/A-$n.out
    timeout 900 nice -n 15 $PY -I rings2.py $c $p $k 3 20 nomult need=$need > $O/B-$n.out 2>&1; echo "exit $?" >> $O/B-$n.out
    timeout 900 nice -n 15 $PY -I rings2.py $c $p $k 3 20 need=$need > $O/D-$n.out 2>&1; echo "exit $?" >> $O/D-$n.out )
  a=$(num $O/A-$n.out "pass the sieve"); w=$(num $O/A-$n.out "of those that pass, with a 1 in the chosen set"); b=$(num $O/B-$n.out "pass the sieve"); d=$(num $O/D-$n.out "pass the sieve")
  g=$(command grep -a "rings of" $O/A-$n.out | tail -1 | sed 's/.*: \([0-9]*\) graphs in all.*/\1/')
  r=$(command grep -a "rings of" $O/B-$n.out | tail -1 | sed 's/.*ruled out by the traces: \([0-9]*\) graphs in \([0-9]*\) patterns; put through the sieve here: \([0-9]*\).*/\1 graphs in \2 patterns, sieved \3/')
  fm=$(command grep -a -c "the traces ask for F" $O/B-$n.out)
  x=$(tail -q -n 1 $O/A-$n.out $O/B-$n.out $O/D-$n.out | tr '\n' ' ')
  if [ "$a" = "$b" ] && [ "$w" = "$d" ] && [ "$x" = "exit 0 exit 0 exit 0 " ] && [ -n "$a" ] && [ -n "$w" ]; then v=SAME; else v=DIFFERENT; fi
  echo "$c rings of $p, $k neighbours, numbers $need | graphs $g | plain sieve: $a pass, $w of them with a 1 | with the traces: $b pass (ruled out: $r; patterns with an F asked for: $fm) | with a 1 put: $d pass | $x| $v"
done <<'EOF'
2 5 4 -1
2 7 6 -1
2 7 3 -1
2 7 4 0
2 7 4 -1,1
2 11 4 -1
2 11 5 0,1
3 5 4 -1,1
3 5 3 0,1
3 5 4 0,-2
3 7 4 -1,1
3 7 4 0,-2
3 7 6 -1,1
3 7 3 -1,0,1
3 7 4 -2,0,1
4 5 3 -1,0,1
4 5 4 -2,0,1
4 5 4 -1,1,2
4 7 3 -1,0,1
4 7 4 -2,0,1
4 7 4 -2,-1,0,1
5 5 4 -2,-1,0,1
5 5 3 -2,-1,0,1
5 5 4 -3,-1,0,2
5 5 2 -2,-1,0,1
5 7 3 -2,-1,0,1
EOF
