# the account for the coordinator (the final message), put together from the parts of the text
set -e
{
cat rev/account_head.md
echo; echo "## 4. Statement 4 whole, as it now stands"; echo
a=$(grep -n '^\*\*4\. Lemma P1210' part1.md | cut -d: -f1); b=$(grep -n '^\*\*5\. Statement C' part1.md | cut -d: -f1)
sed -n "${a},$((b-2))p" part1.md
echo; echo "## 5. The new credit paragraph of Lemma M12, whole (part 5; the head of the lemma's proof in part 2 has the same in short)"; echo
grep '^- \*\*Lemma M12\*\* (this paragraph changed' part45.md
cat rev/account_tail.md
echo; echo "## 7. The new part 0, whole"; echo
cat part0.md
echo; echo "The hash of \`result.md\` after the changes: $(cut -c1-64 result.after-referees.sha256); the copy as returned: $(sha256sum result.as-returned.md | cut -c1-64), untouched. Nothing of mine is left running."
} > account.md
grep -c "@@" account.md || true; wc -c account.md
