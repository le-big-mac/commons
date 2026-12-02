set -e
cd /home/agent3/lean/lift-check/even/round24d/r20a/
bash assemble.sh
grep -c "@@" result.md || true
sha256sum result.md > result.after-referees.sha256
diff -u result.as-returned.md result.md > result.changes-after-referees.diff || true
wc -l result.changes-after-referees.diff
cat result.after-referees.sha256
sha256sum result.as-returned.md | cut -c1-16
