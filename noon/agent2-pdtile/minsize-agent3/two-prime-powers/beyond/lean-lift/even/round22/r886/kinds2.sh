#!/bin/bash
# R886, after the reports: sums over the runs of test886.py made under the assertions added after the reports (no computing)
cd /home/agent3/lean/lift-check/even/round22/r886/ || exit 1
FILES="t886r-all-13.out t886r-special-28.out t886r-both14-29.out t886r-three-30.out t886r-h6-31.out t886r-mid-32.out t886r-y6-33.out t886r-h6-34.out"
echo "runs under the assertions added after the reports: $FILES"
for f in $FILES; do head -1 $f; done
echo "multisets in all: $(for f in $FILES; do head -1 $f | sed 's/.* s: \([0-9]*\) multisets.*/\1/'; done | awk '{s+=$1} END {print s}')"
echo "memberships of Statement C looked up: $(cat $FILES | grep "held directly" | awk -F': ' '{s+=$NF} END {print s}')"
echo "counters summed:"; cat $FILES | grep -E "S886\+|unions special|union special|U16 \(iii" | awk -F': ' '{n=$NF; $NF=""; k[$0]+=n} END {for (x in k) print "  "x": "k[x]}' | sort
for key in "largest |S'|:" "largest |S'| + |N'|:" "largest row:" "largest T_Y:"; do
  echo "largest over all kinds and runs of [$key] $(cat $FILES | grep -F "$key" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
done
for d in 0 1 2 3; do echo "largest |III minus F_0| with v_3(n) - j_0 = $d: $(cat $FILES | grep -F "largest |III minus F_0| with v_3(n) - j_0 = $d:" | awk -F': ' '{print $NF}' | sort -n | tail -1)"; done
echo "largest |S'| with B (6,4,4,4,4) and Y its class of six: $(cat $FILES | grep -F "with Y its class of six: largest |S'|" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
echo "largest |S'| in the kinds with n1 <= 96: $(cat $FILES | grep -F "largest |S'|:" | grep "^   n1 <= 96" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
