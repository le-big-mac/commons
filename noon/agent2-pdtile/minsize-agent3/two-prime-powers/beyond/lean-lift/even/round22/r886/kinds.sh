#!/bin/bash
# R886: sums over the runs of test886.py under the final assertions (no computing): multisets, kinds, the cases of (c), the largest values
cd /home/agent3/lean/lift-check/even/round22/r886/ || exit 1
FILES="t886-special-21.out t886-three-22.out t886-h6-23.out t886-both14-25.out t886-mid-24.out t886-both14-26.out t886-special-27.out t886-all-12.out"
echo "runs under the final assertions: $FILES"
echo "multisets in all: $(for f in $FILES; do head -1 $f | sed 's/.* s: \([0-9]*\) multisets.*/\1/'; done | awk '{s+=$1} END {print s}')"
echo "on Z_15 with |S'| equal to the formula: $(cat $FILES | grep "equal to the formula" | awk -F': ' '{s+=$NF} END {print s}')"
echo "memberships of Statement C looked up: $(cat $FILES | grep "held directly" | awk -F': ' '{s+=$NF} END {print s}')"
echo "by kind:"; cat $FILES | grep "^   kind:" | awk -F': ' '{k[$2]+=$3} END {for (x in k) print "   "x": "k[x]}' | sort
echo "the cases of (c) (counted in the runs from t886-mid-24.out on):"; cat $FILES | grep "unions special\|union special" | awk -F': ' '{n=$NF; $NF=""; k[$0]+=n} END {for (x in k) print "  "x": "k[x]}' | sort
for key in "largest |S'|:" "largest |S'| + |N'|:" "largest row:" "largest T_Y:" "largest T_X or T_X':"; do
  echo "largest over all kinds and runs of [$key] $(cat $FILES | grep -F "$key" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
done
echo "largest n1 in the kinds with n1 <= 96: $(cat $FILES | grep -F "largest n1:" | grep "^   n1 <= 96" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
echo "largest |S'| in the kinds with B (6,4,4,4,4): $(cat $FILES | grep -F "largest |S'|:" | grep "B (6,4,4,4,4)" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
echo "largest |S'| + |N'| in the kinds with B (6,4,4,4,4): $(cat $FILES | grep -F "largest |S'| + |N'|:" | grep "B (6,4,4,4,4)" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
echo "largest |S'| in the kinds with n1 <= 96: $(cat $FILES | grep -F "largest |S'|:" | grep "^   n1 <= 96" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
echo "moduli: $(cat $FILES | grep "^   family .* on Z_" | sed 's/.* on \(Z_[0-9]*\):.*/\1/' | sort -u | tr '\n' ' ')"
