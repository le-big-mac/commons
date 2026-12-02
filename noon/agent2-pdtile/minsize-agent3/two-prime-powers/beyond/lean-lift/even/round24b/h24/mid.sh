#!/bin/bash
# H24: the edits prepared while the lanes ran, one after the other; stops at the first that fails
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
for f in edit16 edit17 edit18 textedit10b edit19 edit20 textedit11 textedit12 textedit13 textedit14 textedit15 textedit16 textedit17 textedit18 edit21; do $PY $f.py || { echo "FAILED: $f"; exit 1; }; done
$PY tabh24.py > tabh24.out 2> tabh24.err; echo "table: exit $?"; tail -2 tabh24.out; tail -3 tabh24.err
$PY built4.py 3 1 > built4.out 2> built4.err; echo "built: exit $?"; cut -c1-150 built4.out; tail -2 built4.err
