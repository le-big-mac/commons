#!/bin/bash
# T24: puts the counts of a-exact.out into the hand-written parts (Remark L996', Remark R1842' (iv), parts 6 and 7); stops if a count is missing
cd /home/agent3/lean/lift-check/even/round24e/t24/
V=$(grep -o 'the family with 11 and 13 on Z_15015: .*|II| = [0-9]*' a-exact.out | grep -o '[0-9]*$')
F=$(grep -o 'the sum of C(9, (9 + |sum|)/2) over them: [0-9]*' a-exact.out | grep -o '[0-9]*$')
D=$(grep -o 'the exact |II| is [0-9]*, [0-9]* less' a-exact.out | sed 's/.*, \([0-9]*\) less/\1/')
W=$(grep -o 'three times W18.s class of eighteen.*outside N. too: [0-9]*' a-exact.out | grep -o '[0-9]*$')
echo "V=$V F=$F D=$D W=$W"
[ -n "$V" ] && [ -n "$F" ] && [ -n "$D" ] && [ "$W" = 101616 ] || { echo "a count is missing or not as expected"; exit 1; }
n=$(grep -n '^\*\*6\. Remark L996′' part1a.md | cut -d: -f1); [ -n "$n" ] || exit 1
sed "s/@@V@@/$V/g; s/@@F@@/$F/g; s/@@D@@/$D/g" l996p.txt > l996p.filled.txt
{ head -n $((n-1)) part1a.md; cat l996p.filled.txt; tail -n +$((n+1)) part1a.md; } > part1a.new.md && mv part1a.new.md part1a.md
sed -i 's/and 101184 = 12·|Z(X)|; the column III of the Rules, 107808, is attained beside E\./and 101184 = 12·|Z(X)|; the number of (iii), 101616 = 12·8468, occurs as that piece (three times W18\x27s class with four equal and two equal elements, on Z_1215), and so does the column III of the Rules, 107808, beside E (Remark X24 (ii))./' part1a.md
sed -i "s/(4) The largest |II| of the row (9,9,6) (between 141120 and 186268) and a count of II_≠ near its 34816: not looked for beyond the climbs\./(4) The largest |II| of the row (9,9,6) (between $V and 186268) and a count of II_≠ near its 34816: not looked for beyond the climbs and the two families./" part7.md
sed -i "s/The exact counts reach 141120 of 186268, all in II_= (of 151452)/The exact counts reach $V of 186268, all in II_= (of 151452; the exact form of (b) has $F for that multiset)/" part6.md
grep -c "between $V and 186268" part1a.md part7.md; grep -c '101616 = 12·8468, occurs as that piece' part1a.md; grep -c "The exact counts reach $V of 186268" part6.md
