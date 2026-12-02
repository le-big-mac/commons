# THE LAST REPLACEMENTS: the text put together again, its hash, and the diff against the copy as at the second look
set -e
cd /home/agent3/lean/lift-check/even/round24e/p24/
bash ages.sh > ages.out 2> ages.err; test ! -s ages.err
bash make_result.sh
if grep -n "@@" result.md; then echo "A MARK IS LEFT"; exit 1; fi
sha256sum result.md > result.final.sha256
diff result.as-at-second-look.md result.md > result.changes-after-second-looks.diff || true
sha256sum result.as-returned.md result.as-at-second-look.md result.md | cut -c1-96; wc -c result.md result.changes-after-second-looks.diff
