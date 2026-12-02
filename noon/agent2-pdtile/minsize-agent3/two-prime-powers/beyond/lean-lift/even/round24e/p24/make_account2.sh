# the account of the last replacements (the final message), put together from the parts of the text
set -e
{
cat rev2/account_head.md
sed -n 1p part0.md
echo; echo "## 4. Theorem 6 whole, with its \"Given\", as they now stand"; echo
a=$(grep -n '^\*\*6\. Theorem' part1.md | cut -d: -f1); b=$(grep -n '^\*\*7\. Remark' part1.md | cut -d: -f1)
sed -n "${a},$((b-2))p" part1.md
cat rev2/account_mid.md
cat part0.md
echo; echo "The hash of the final \`result.md\`: $(cut -c1-64 result.final.sha256). The copies as returned and as at the second look are untouched ($(sha256sum result.as-returned.md | cut -c1-16)…, $(sha256sum result.as-at-second-look.md | cut -c1-16)…). This account is also \`p24/account-last.md\`. Nothing of mine is left running."
} > account-last.md
grep -c "@@" account-last.md || true; wc -c account-last.md
