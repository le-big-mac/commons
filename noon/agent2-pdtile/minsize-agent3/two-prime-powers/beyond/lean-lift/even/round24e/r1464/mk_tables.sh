#!/bin/bash
# the tables of part 3, made from the output files (no number is typed)
cd /home/agent3/lean/lift-check/even/round24e/r1464/
F12="t_pairs24-quick-target.out t_pairs24-quick-tree.out t_pairs24-quick-odd.out t_pairs24-climb-71.out t_pairs24-target-11.out t_pairs24-tree-21.out t_pairs24-odd-51.out"
F3="t_pairs24-quick-deep.out t_pairs24-deep-31.out"
F4="t_pairs24-quick4-deep.out t_pairs24-deep-33.out t_pairs24-climb-73.out t_pairs24-target-13.out t_pairs24-odd-53.out t_pairs24-tree-23.out deep644-34.out"
F5="t_pairs24-deep-35.out t_pairs24-climb-75.out deep644-36.out t_pairs24-target-15.out t_pairs24-tree-25.out t_pairs24-odd-55.out"
form() { if grep -q "fifth form" "$1"; then echo fifth; elif grep -q "fourth form" "$1"; then echo fourth; else case "$1" in *quick-deep*|*deep-31*) echo third;; *odd-51*) echo second;; *) echo first;; esac; fi; }
{
echo '| run (output file) | form of the program | generator | pairs (X, Y) checked | seconds | largest \|𝒫\| met |'
echo '|---|---|---|---|---|---|'
for f in $F12 $F3 $F4 $F5; do
  [ -s "$f" ] || continue
  g=$(echo "$f" | sed 's/t_pairs24-//; s/quick4-//; s/quick-//; s/-[0-9]*\.out//; s/\.out//')
  n=$(sed -n '1s/.*held): \([0-9]*\) in \([0-9]*\) s.*/\1 | \2/p' "$f")
  mx=$(grep 'largest |PP| met' "$f" | sed 's/.*largest |PP| met *\([0-9]*\).*/\1/' | sort -n | tail -1)
  echo "| \`$f\` | $(form $f) | $g | $n | $mx |"
done
} > tableA.md
{
echo '| case (fourth form of the program; the runs and the named pairs) | pairs checked | largest \|𝒫\| met | the frame there | the number of its case there |'
echo '|---|---|---|---|---|'
cat $F4 t_pairs24-named-4.out named2.out 2>/dev/null | grep '^  case ' | \
 sed 's/^  case \(.*[^ ]\) *checked *\([0-9]*\)  largest |PP| met *\([0-9]*\) (the model.s larger set there *\([0-9]*\))  frame there *\([0-9]*\)  number of the case *\([0-9]*\)  on Z_.*/\1\t\2\t\3\t\5\t\6/' | \
 awk -F'\t' '{ n[$1] += $2; if (!($1 in mx) || $3 + 0 > mx[$1] + 0) { mx[$1] = $3; fr[$1] = $4; nu[$1] = $5 } } END { for (k in n) printf "| %s | %d | %d | %d | %d |\n", k, n[k], mx[k], fr[k], nu[k] }' | sort -t'|' -k4,4nr
} > tableB.md
sumfirst() { cat "$@" 2>/dev/null | sed -n 's/^pairs (X, Y) checked (all assertions held): \([0-9]*\) in.*/\1/p' | awk '{ s += $1 } END { print s + 0 }'; }
sumfirst $F12 > total12.txt; sumfirst $F3 > total3.txt; sumfirst $F4 > total4.txt; sumfirst $F5 > total5.txt
cat *.err | wc -c > errbytes.txt
echo "tables made: first and second form $(cat total12.txt) pairs, third form $(cat total3.txt), fourth form $(cat total4.txt); bytes in all error files: $(cat errbytes.txt)"
{
echo '| case (fifth form of the program: the runs after the reports and the named pairs) | pairs checked | largest \|𝒫\| met | the frame there | the number of its case or sub-case in the program (as in the fourth form, but for the split of sub-case (iii) of (8,4,2): Lemma P⁺ (O3)) |'
echo '|---|---|---|---|---|'
cat $F5 t_pairs24-named-5.out named2-5.out named3.out 2>/dev/null | grep '^  case ' | \
 sed 's/^  case \(.*[^ ]\) *checked *\([0-9]*\)  largest |PP| met *\([0-9]*\) (the model.s larger set there *\([0-9]*\))  frame there *\([0-9]*\)  number of the case *\([0-9]*\)  on Z_.*/\1\t\2\t\3\t\5\t\6/' | \
 awk -F'\t' '{ n[$1] += $2; if (!($1 in mx) || $3 + 0 > mx[$1] + 0) { mx[$1] = $3; fr[$1] = $4; nu[$1] = $5 } } END { for (k in n) printf "| %s | %d | %d | %d | %d |\n", k, n[k], mx[k], fr[k], nu[k] }' | sort -t'|' -k4,4nr | head -24
} > tableC.md
cat $F5 t_pairs24-named-5.out named2-5.out named3.out 2>/dev/null | grep '^  fifth form: ' | sed 's/^  fifth form: \(.*[^ ]\) *largest met *\([0-9]*\) (the number of the texts *\([0-9]*\)).*/\1\t\2\t\3/' | awk -F'\t' '{ if (!($1 in mx) || $2 + 0 > mx[$1] + 0) { mx[$1] = $2; nu[$1] = $3 } } END { for (k in mx) printf "%s: largest met %d (the texts'"'"' number: %d)\n", k, mx[k], nu[k] }' | sort > fifthmax.txt
echo "fifth form: $(cat total5.txt) pairs; $(cat fifthmax.txt | tr '\n' ';')"
