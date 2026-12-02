#!/bin/bash
# H24: after the last run: the summary, the text, the look-up of the quotations and of the numbers (one process at a time)
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
for f in $(cat runs.txt); do test -s "$f" || { echo "missing or empty: $f"; exit 1; }; test -s "${f%.out}.err" && { echo "errors in ${f%.out}.err"; exit 1; }; done
$PY summary.py $(cat runs.txt) > part3-summary.md 2> summary.err || { echo "summary failed"; tail -3 summary.err; exit 1; }
$PY assemble.py $(cat runs.txt) || { echo "assemble failed"; exit 1; }
$PY verify_quotes.py > verify_quotes.out 2> verify_quotes.err || { echo "quotations: look"; tail -3 verify_quotes.err; }
grep -c 'in its source: True' verify_quotes.out; grep 'in its source: False\|NOTE' verify_quotes.out; tail -1 verify_quotes.out
$PY verify_numbers.py > verify_numbers.out 2> verify_numbers.err; cat verify_numbers.out; tail -2 verify_numbers.err
grep -c '@@' result.md
wc -w -c result.md
