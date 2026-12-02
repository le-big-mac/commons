set -e
a=$(grep -n '^\*\*Proof of Lemma SP\.\*\*' part2.md | cut -d: -f1)
b=$(grep -n '^\*\*Proof of Theorem R24\.\*\*' part2.md | cut -d: -f1)
head -n $((a-1)) part2.md > part2.new
cat proofV22.md >> part2.new
sed -n "${a},$((b-1))p" part2.md >> part2.new
cat proofY20.md >> part2.new
tail -n +$b part2.md >> part2.new
mv part2.new part2.md
grep -n '^\*\*Proof of' part2.md | cut -c1-50
