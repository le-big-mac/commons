set -e
a=$(grep -n '^\*\*9\. Theorem R24' part1.md | cut -d: -f1)
b=$(grep -n '^\*\*10\. Lemma III⁺' part1.md | cut -d: -f1)
head -n $((a-1)) part1.md > part1.new
cat newthm.md >> part1.new
echo >> part1.new
tail -n +$b part1.md >> part1.new
sed -i -e 's/^\*\*8\. Lemma X7/**9. Lemma X7/' -e 's/^\*\*7\. Lemma S14/**8. Lemma S14/' -e 's/^\*\*6\. Lemma P7/**7. Lemma P7/' -e 's/^\*\*5\. Lemma W⁺/**6. Lemma W⁺/' -e 's/^\*\*10\. Lemma III⁺/**12. Lemma III⁺/' -e 's/^\*\*11\. Remark R24″/**13. Remark R24″/' part1.new
sed -i -e 's/\*Given: Theorem R24 with its proof, so (Z1) for "case (α)"; Lemmas I24, SP, Q, S14, X7, W⁺, III⁺;/*Given: Theorem R24 with its proof, so (Z1) or Lemma Y20 for "case (α)"; Lemmas I24, SP, Q, S14, X7, W⁺, III⁺;/' -e 's/So, given (Z1), on every modulus that is not a multiple of 467775/So on every modulus that is not a multiple of 467775/' part1.new
mv part1.new part1.md
grep -n '^\*\*[0-9]*\. ' part1.md | cut -c1-60
grep -c "Z1) or Lemma Y20 for" part1.md
