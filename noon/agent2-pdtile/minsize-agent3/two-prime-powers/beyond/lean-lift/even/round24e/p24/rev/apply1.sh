set -e
f=part1.md
perl -0pi -e 's/I had the two numbers for sixteen by the same road before the report and did not put them into the text as returned; each of the four numbers/the text as returned named sharper top cases under "not done"; each of the four numbers/' rev/stmt10_11.md
# Statement 4 whole
a=$(grep -n '^\*\*4\. Lemma P1210' $f | cut -d: -f1); b=$(grep -n '^- (iii) if j_C = j_K is finite' $f | cut -d: -f1)
sed -i "${a},${b}d" $f; sed -i "$((a-1))r rev/stmt4.md" $f
# Remarks 10 and 11 at the end
cat rev/stmt10_11.md >> $f
# Given: T14's column and cell; the source of heavy; Statement 2's Given
perl -0pi -e 's/Theorem A14 \(the table by 3-split, its fourth column; b\(14\) = 4046\)/Theorem A14 (the table by 3-split, its column "Bad \\ F_0 at most", the first number of each cell: the theorem\x27s words are "the last column", the table now has a fifth column "largest met", and the cell (6,6,2) reads "604; 596†"; changed after referee p24a\x27s report, its change 5; b(14) = 4046)/' $f
perl -0pi -e 's/T14\x27s Theorem A14 \(the fourth column by 3-split\) and Lemma N14 \(34\)/T14\x27s Theorem A14 (the column "Bad \\ F_0 at most" by 3-split, the first number of each cell) and Lemma N14 (34)/' $f
perl -0pi -e 's/From H24 \(`round24b\/h24\/result.final.md`\): Statement 6 \(17440 if B is not heavy\), for one line of Theorem 6 only\./From H24 (`round24b\/h24\/result.final.md`): Statement 6 ("Let B be a multiset of twenty-four elements on an odd modulus that is not heavy. Then |N′(B)| ≤ 17440"), for one line of Theorem 6 only; "heavy" is N24\x27s word (its part 1, "Setting and words", item (1): "the thirteen heavy lists are the thirteen lists of five even sizes with sum 24", and "B is heavy if it is one full group at a level of 5 with one of them"; source named after referee p24a\x27s report, its change 4)./' $f
# Theorem 6: the source of "not heavy", and what the rows read with the added clauses
perl -0pi -e 's/If B is not heavy the three numbers are 482288, 474944, 479808\./If B is not heavy (N24\x27s word, see the "Given"; H24\x27s Statement 6 is for exactly these multisets) the three numbers are 482288, 474944, 479808. **Read with the clauses ADDED AFTER THE REPORTS** (the three numbers above stay as they are): the row (12,10,2) reads 485304 with clause (ii′) of Statement 4 (16650 to spare); the rows (16,6,2) and (14,8,2) read 492784 and 483832 with Remark 11 (9170 and 18122 to spare)./' $f
# Remark 9: beside (ii')
perl -0pi -e 's/\(Theorem 6 does not use this remark\.\)\n\n\*\*10\./(Theorem 6 does not use this remark. ADDED AFTER THE REPORTS: with clause (ii′) of Statement 4, referee p24b\x27s, the lemma reads 52820 without this remark, and this case has 52144 there; the remark stays as a second road.)\n\n**10./' $f
grep -c "ADDED AFTER THE REPORTS" $f; grep -c "its change 5; b(14) = 4046" $f; grep -c "source named after referee p24a" $f; grep -c "9170 and 18122 to spare" $f; grep -c "the remark stays as a second road" $f
