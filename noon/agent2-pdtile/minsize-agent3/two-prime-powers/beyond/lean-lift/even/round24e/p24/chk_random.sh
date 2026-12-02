# the sentence of part 3 "the largest counts of the random runs are below those of the named and the seeded runs", looked up
set -e
eval $(bash maxes.sh)
rmax() { cat "$@" | grep -o "the largest count met [0-9]*" | awk '{print $5}' | sort -n | tail -1; }
r166=$(rmax t-p166-1.out t-p166-21.out); r148=$(rmax t-p148-2.out t-p148-22.out); r1210=$(rmax t-p1210-3.out t-p1210-23.out)
echo "random runs: $r166 $r148 $r1210; all runs: $M166 $M148 $M1210"
test $r166 -lt $M166; test $r148 -lt $M148; test $r1210 -lt $M1210
echo "the largest counts of the random runs are below the largest of all runs (asserted)"
