# compare-3.sh : a third test of rings2.py's two cuts: on KNOWN graphs whose matrices B_j (j not 0) all have the same few eigenvalues, so
# that with these as the needed numbers the graph MUST pass, with as many numbers as rings (the traces' first condition) and with one fewer
# (the second, with its F).  "sieveall": the numbers are asked of B_1 whether or not the table of sizes has them.
#   the Petersen graph (2 rings of 5; 1, -2), the Heawood graph (2 rings of 7; +-sqrt 2), the line graph of the Petersen graph (3 rings of 5;
#   2, -1, -2), the Desargues graph (4 rings of 5; 2, 1, -1, -2), the Coxeter graph (4 rings of 7; 2, -1, -1 +- sqrt 2), and two Cayley graphs
#   of the group of order 55 with six neighbours (5 rings of 11; five numbers from cayley55.py; only patterns of at most 2,000,000 graphs).
# Three runs for each case, as in compare-2.sh: A plain sieve; B with the traces (must count the same); D with a 1 put (must count A's
# graphs that have a 1).  A line ends in SAME or DIFFERENT; and "pass" must not be 0 in the lines of a known graph's full set of numbers.
# The print-outs of the single runs go to a scratch folder (first argument, or a new one under the system's temporary folder); the lines of this script's own print-out are kept beside it.
cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
O=${1:-$(mktemp -d)}/compare-3; mkdir -p $O
num() { command grep -a "rings of" $1 | tail -1 | sed "s/.*; $2: \([0-9]*\).*/\1/"; }
S2=1.4142135623730951; A1=0.41421356237309515; A2=-2.414213562373095
N5=$($PY -I rings2-tests/cayley55.py 2 | sed -n 's/^need5=//p'); M5=$($PY -I rings2-tests/cayley55.py 4 | sed -n 's/^need5=//p')
N4=$(echo $N5 | cut -d, -f1-4); N4b=$(echo $N5 | cut -d, -f2-5); N4c=$(echo $N5 | cut -d, -f1,2,4,5); M4=$(echo $M5 | cut -d, -f1-4); M4b=$(echo $M5 | cut -d, -f1,3,4,5)
i=0
while read name c p k opt need; do
  i=$((i+1)); n=$i-$c-$p-$k; need=$(eval echo $need)
  ( ulimit -v 4000000
    timeout 1500 nice -n 15 $PY -I rings2.py $c $p $k 3 20 notrace nomult $opt need=$need > $O/A-$n.out 2>&1; echo "exit $?" >> $O/A-$n.out
    timeout 1500 nice -n 15 $PY -I rings2.py $c $p $k 3 20 nomult $opt need=$need > $O/B-$n.out 2>&1; echo "exit $?" >> $O/B-$n.out
    timeout 1500 nice -n 15 $PY -I rings2.py $c $p $k 3 20 $opt need=$need > $O/D-$n.out 2>&1; echo "exit $?" >> $O/D-$n.out )
  a=$(num $O/A-$n.out "pass the sieve"); w=$(num $O/A-$n.out "of those that pass, with a 1 in the chosen set"); b=$(num $O/B-$n.out "pass the sieve"); d=$(num $O/D-$n.out "pass the sieve")
  sa=$(num $O/A-$n.out "put through the sieve here"); sb=$(num $O/B-$n.out "put through the sieve here"); sd=$(num $O/D-$n.out "put through the sieve here")
  r=$(command grep -a "rings of" $O/B-$n.out | tail -1 | sed 's/.*ruled out by the traces: \([0-9]*\) graphs in \([0-9]*\) patterns.*/\1 graphs in \2 patterns/')
  fm=$(command grep -a -c "the traces ask for F" $O/B-$n.out)
  x=$(tail -q -n 1 $O/A-$n.out $O/B-$n.out $O/D-$n.out | tr '\n' ' ')
  if [ "$a" = "$b" ] && [ "$w" = "$d" ] && [ "$x" = "exit 0 exit 0 exit 0 " ] && [ -n "$a" ] && [ -n "$w" ]; then v=SAME; else v=DIFFERENT; fi
  echo "$name: $c rings of $p, $k neighbours, $(echo $need | tr ',' '\n' | wc -l) numbers | plain sieve: $sa graphs, $a pass, $w of them with a 1 | with the traces: $sb graphs, $b pass (ruled out: $r; patterns with an F asked for: $fm) | with a 1 put: $sd graphs, $d pass | $x| $v"
done <<'EOF'
Petersen 2 5 3 sieveall 1,-2
Petersen 2 5 3 sieveall 1
Petersen 2 5 3 sieveall -2
Heawood 2 7 3 sieveall $S2,-$S2
Heawood 2 7 3 sieveall $S2
line-graph-of-Petersen 3 5 4 sieveall 2,-1,-2
line-graph-of-Petersen 3 5 4 sieveall 2,-1
line-graph-of-Petersen 3 5 4 sieveall 2,-2
line-graph-of-Petersen 3 5 4 sieveall -1,-2
Desargues 4 5 3 sieveall 2,1,-1,-2
Desargues 4 5 3 sieveall 2,1,-1
Desargues 4 5 3 sieveall 2,1,-2
Desargues 4 5 3 sieveall 1,-1,-2
Coxeter 4 7 3 sieveall 2,-1,$A1,$A2
Coxeter 4 7 3 sieveall 2,-1,$A1
Coxeter 4 7 3 sieveall 2,$A1,$A2
Coxeter 4 7 3 sieveall -1,$A1,$A2
Cayley-55-with-2 5 11 6 maxfull=2000000 $N5
Cayley-55-with-2 5 11 6 maxfull=2000000 $N4
Cayley-55-with-2 5 11 6 maxfull=2000000 $N4b
Cayley-55-with-2 5 11 6 maxfull=2000000 $N4c
Cayley-55-with-4 5 11 6 maxfull=2000000 $M5
Cayley-55-with-4 5 11 6 maxfull=2000000 $M4
Cayley-55-with-4 5 11 6 maxfull=2000000 $M4b
EOF
