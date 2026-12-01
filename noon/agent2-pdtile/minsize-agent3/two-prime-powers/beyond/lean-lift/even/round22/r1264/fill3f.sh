#!/bin/bash
# R1264: fills part 3 (12) to (14) from the outputs of the runs after the reports (no count typed by hand).
cd /home/agent3/lean/lift-check/even/round22/r1264/ || exit 1
{ echo '| run (output file), third form | generator | pairs (X, Y) checked | seconds |'; echo '|---|---|---|---|'
  tot=0
  for f in after-pairs-tree-91.out after-pairs-treefew-92.out after-pairs-oddfew-93.out after-pairs-climb-94.out; do
    n=$(head -1 $f | sed -E 's/.*held\): ([0-9]+) in ([0-9]+) s.*/\1/'); s=$(head -1 $f | sed -E 's/.*held\): ([0-9]+) in ([0-9]+) s.*/\2/')
    case $f in *treefew*) g='`tree`, moduli 3^K·m with K = 1, 2';; *oddfew*) g='`odd`, moduli 3^K·m with K = 1, 2';; *climb*) g='`climb`';; *) g='`tree`';; esac
    echo "| \`$f\` | $g | $n | $s |"; tot=$((tot + n))
  done
  echo "| all runs of the third form | | $tot | |"; } > runs3f.md
PPLUS=$(grep -h 'P+ in (C2a)' after-pairs-*.out | sed -E 's/.*largest +([0-9]+) .*/\1/' | sort -n | tail -1)
E8=$(grep -h 'E1 class of 8' after-pairs-*.out | sed -E 's/.*largest +([0-9]+) .*/\1/' | sort -n | tail -1)
E6=$(grep -h 'E1 class of 6' after-pairs-*.out | sed -E 's/.*largest +([0-9]+) .*/\1/' | sort -n | tail -1)
W16N=$(head -1 after-w16-95.out | sed -E 's/.*held\): ([0-9]+) in.*/\1/'); W16M=$(grep -h 'largest W+ over all Z' after-w16-95.out | sed -E 's/.*all Z: +([0-9]+) .*/\1/' | sort -n | tail -1)
R22N=$(head -1 after-row22-96.out | sed -E 's/.*held\): ([0-9]+) in.*/\1/')
R22S=$(grep -h '  largest Sp  ' after-row22-96.out | sed -E 's/  largest Sp +([0-9]+) .*/\1/'); R22W=$(grep -h '  largest Wplus' after-row22-96.out | sed -E 's/  largest Wplus +([0-9]+) .*/\1/'); R22O=$(grep -h '  largest out' after-row22-96.out | sed -E 's/  largest out +([0-9]+) .*/\1/')
A3=$(grep -o "bad [0-9]*, outside F_0 [0-9]* = E 100980 + III° [0-9]*" after3.out | head -3 | sed -E 's/bad ([0-9]+), outside F_0 [0-9]+ = E 100980 \+ III° ([0-9]+)/\1 bad signings with |III°| = \2/' | paste -sd';' | sed 's/;/; /g')
for v in "$PPLUS" "$E8" "$E6" "$W16N" "$W16M" "$R22N" "$R22S" "$R22W" "$R22O" "$A3"; do [ -n "$v" ] || { echo "a number is missing"; exit 1; }; done
echo "E1 maxima: $E8 $E6"
awk -v runs=runs3f.md -v pplus="$PPLUS" -v w16="$W16N multisets of sixteen elements, no failure; the largest W⁺ met is $W16M" -v row="$R22N multisets of the row, no failure; largest |S′| $R22S, largest W⁺(A) $R22W, largest number of bad signings outside F_0 $R22O" -v a3="on Z_9, Z_27 and Z_405 in this order: $A3" '
/^@@RUNS@@$/ {while ((getline line < runs) > 0) print line; next}
{gsub(/@@PPLUS@@/, pplus); gsub(/@@W16@@/, w16); gsub(/@@ROW22@@/, row); gsub(/@@AFTER3@@/, a3); print}' part3f.tpl > part3f.md
grep -c '@@' part3f.md
TOT=$(tail -1 runs3f.md | sed -E 's/.*\| \| ([0-9]+) \| \|/\1/')
[ -n "$TOT" ] || { echo "total missing"; exit 1; }
sed -i "s/@@AFTER@@/$TOT pairs (X, Y), $R22N multisets of twenty-two and $W16N of sixteen elements, and the complete families on Z_3, Z_9 and Z_27 again: no failure/" part0.md
grep -c '@@' part0.md
