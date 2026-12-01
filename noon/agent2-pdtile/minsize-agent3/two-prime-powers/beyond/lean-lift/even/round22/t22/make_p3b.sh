#!/bin/bash
# T22: the tables of the runs of test_rows22.py for part 3 (verbatim rows of the outputs)
cd /home/agent3/lean/lift-check/even/round22/t22/ || exit 1
SEL='^| (18,2,2)\|^| (16,4,2)\|^| (14,4,4)\|^| (12,6,4)\|^| (10,8,4)\|^| (10,6,6)\|^| (8,8,6)'
nz() { grep '^| (' "$1" | awk -F'|' '{ split($4, a, "/"); if (a[1]+0 > 0) { gsub(/ /, "", $2); gsub(/ /, "", $4); printf "%s%s: %s", (k++ ? "; " : ""), $2, $4 } } END { if (!k) printf "none" }'; }
{
echo 'The run `lem` (the six first splits that close by a lemma of this text, and (16,4,2); built multisets and neighbours of the planner'"'"'s best multisets), its whole table:'
echo
grep '^| first split\|^|---\|^| (' t-rows-lem.out
echo
printf 'The run `even` (first splits with classes of even sizes only; pairs with residues from small palettes), the rows of (16,4,2) and of the six open rows (the whole table is in `t-rows-even.out`):\n\n'
grep '^| first split\|^|---' t-rows-even.out
grep "$SEL" t-rows-even.out
echo
printf 'The runs `built` and `all` have %s and %s first splits with at least one multiset counted (all but (22)). In them the column "II other" was met above 0 only in these rows (met/column): `built`: %s; `all`: %s. So for a first split with a single element ((R5)) or of mixed parity ((R6)) no random multiset of mine has a signing in II; the two built multisets of `named_rows22.py` (above) are the only probes of those two columns.\n' "$(grep -c '^| (' t-rows-built.out)" "$(grep -c '^| (' t-rows-all.out)" "$(nz t-rows-built.out)" "$(nz t-rows-all.out)"
} > p3_rows.md
wc -l p3_rows.md
