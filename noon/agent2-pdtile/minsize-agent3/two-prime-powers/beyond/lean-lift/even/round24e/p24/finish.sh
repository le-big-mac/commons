# AFTER THE REPORTS: two outputs made again with the programs as they are now, the ages table, the text, its hash and
# the diff against the copy as returned.  Run after chain4.sh has ended (one process at a time).
set -e
cd /home/agent3/lean/lift-check/even/round24e/p24/
test -e chain4.done
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
if test ! -e named-rows.as-returned.out; then mv named-rows.out named-rows.as-returned.out; mv named-rows.err named-rows.as-returned.err; fi
if test ! -e chk_first_form.as-returned.out; then mv chk_first_form.out chk_first_form.as-returned.out; mv chk_first_form.err chk_first_form.as-returned.err; fi
$PY named24p.py rows > named-rows.out 2> named-rows.err
$PY chk_first_form.py > chk_first_form.out 2> chk_first_form.err
diff named-rows.out named-rows.as-returned.out && echo "named-rows: the same, line for line"
diff chk_first_form.out chk_first_form.as-returned.out && echo "chk_first_form: the same, line for line"
bash ages.sh > ages.out 2> ages.err; test ! -s ages.err
bash make_result.sh
if grep -n "@@" result.md; then echo "A MARK IS LEFT"; exit 1; fi
sha256sum result.md > result.after-referees.sha256
diff result.as-returned.md result.md > result.changes-after-referees.diff || true
sha256sum result.as-returned.md result.md | cut -c1-90; wc -c result.md result.changes-after-referees.diff
