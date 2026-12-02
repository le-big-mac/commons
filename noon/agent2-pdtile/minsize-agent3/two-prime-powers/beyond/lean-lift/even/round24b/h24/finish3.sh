#!/bin/bash
# H24, after the second looks: the summary of the new run, the text, the look-ups, the diff and the hash (one process at a time)
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
for f in $(cat runs4.txt); do test -s "$f" || { echo "missing or empty: $f"; exit 1; }; test -s "${f%.out}.err" && { echo "errors in ${f%.out}.err"; exit 1; }; done
$PY summary4.py $(cat runs4.txt) > part3-summary4.md 2> summary4.err || { echo "summary4 failed"; tail -3 summary4.err; exit 1; }
$PY assemble.py $(cat runs.txt) || { echo "assemble failed"; exit 1; }
$PY verify_quotes.py > verify_quotes.out 2> verify_quotes.err || { echo "quotations: look"; tail -3 verify_quotes.err; }
grep -c 'in its source: True' verify_quotes.out; grep -A1 'in its source: False' verify_quotes.out | cut -c1-200; grep -B1 'NOTE' verify_quotes.out | cut -c1-160; tail -1 verify_quotes.out
$PY verify_numbers.py > verify_numbers.out 2> verify_numbers.err; cat verify_numbers.out; tail -2 verify_numbers.err
grep -c '@@' result.md
diff result.as-at-second-look.md result.md > result.changes-after-second-looks.diff; echo "diff lines: $(grep -c '' result.changes-after-second-looks.diff)"
sha256sum result.md > result.final.sha256; cat result.final.sha256
wc -w -c result.md
