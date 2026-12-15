#!/bin/bash
# compare-3.sh : the C program held against numpy ON THE SLOTS OF THE CASE OF 102 POINTS ITSELF (six rings of 17, five neighbours): for
# the smallest patterns of sizes of that case, ringsq.py once with ringsq.c (modulo the prime) and once with the option brute (numpy,
# floating point, the whole 6 by 6 determinants), with the same lists of sets.  Whole numbers asked for (so that graphs pass), singly and
# in pairs; then the three numbers of three layers.  The numbers of graphs that pass must be the same pattern by pattern.
cd ~/crosses-dims/alike/ringsq || exit 1
PY="$HOME/vuza/.venv/bin/python -I"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; bad=0; mkdir -p compare
PATS=${1:-621,459,575,620,638,574}
for need in -1 2 0 -1,2 1,-2 three; do
  tag=$(echo $need | tr ',-' '_m'); if [ "$need" = three ]; then o="noring"; else o="noring need=$need"; fi
  nice -n 15 $PY ringsq.py 6 17 5 3 $o pattern=$PATS tag=c3 > compare/c3-c-$tag.out 2>&1 || { echo "the C run failed ($need)"; bad=1; }
  nice -n 15 $PY ringsq.py 6 17 5 3 $o pattern=$PATS brute tag=c3b > compare/c3-brute-$tag.out 2>&1 || { echo "the numpy run failed ($need)"; bad=1; }
  a=$(/usr/bin/grep -a "^   [0-9]*: inside" compare/c3-c-$tag.out | sed 's/^ *\([0-9]*\): .*put through: \([0-9]*\); pass modulo Q: \([0-9]*\); of these pass in floating point too: \([0-9]*\).*/\1 \2 \4/')
  b=$(/usr/bin/grep -a "^   [0-9]*: inside" compare/c3-brute-$tag.out | sed 's/^ *\([0-9]*\): .*put through: \([0-9]*\); pass by numpy (brute): \([0-9]*\); of these pass in floating point too: \([0-9]*\).*/\1 \2 \4/')
  n=$(echo "$a" | wc -l); g=$(echo "$a" | awk '{s += $2} END {print s}'); p=$(echo "$a" | awk '{s += $3} END {print s}'); q=$(/usr/bin/grep -a "^   [0-9]*: inside" compare/c3-c-$tag.out | sed 's/.*pass modulo Q: \([0-9]*\);.*/\1/' | awk '{s += $1} END {print s}')
  if [ "$a" = "$b" ] && [ -n "$a" ]; then echo "   numbers $need: $n patterns, $g graphs; pass (C, modulo the prime: $q; of these in floating point too: $p); pass (numpy): the same pattern by pattern: AGREE"; else echo "   numbers $need: DIFFERENT"; echo "$a" | head -8; echo "$b" | head -8; bad=1; fi
done
[ $bad = 0 ] && echo "ALL AGREE" || echo "SOMETHING DIFFERS"; exit $bad
