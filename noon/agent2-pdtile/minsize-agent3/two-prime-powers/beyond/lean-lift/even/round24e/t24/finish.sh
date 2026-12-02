#!/bin/bash
# T24: the last steps, one after another: part 3 and the summary sentences from the outputs, the text, the check of the numbers, the final message
cd /home/agent3/lean/lift-check/even/round24e/t24/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
cmp -s a-tables.out tables24.out && echo "a-tables.out equals tables24.out" || { echo "a-tables.out DIFFERS from tables24.out"; exit 1; }
./run_one.sh a-guess guess259.py; grep -q "exit 0" a-guess.exit || exit 1
$PY make_tail.py || exit 1
$PY make_part3.py || exit 1
./assemble.sh || exit 1
./make_final.sh || exit 1
echo "numbers of the hand-written parts that stand in no output:"; ./verify_numbers.sh | tr '\n' ' '; echo
echo "exit codes of all runs:"; cat a-*.exit | sort | uniq -c; echo "error files that are not empty:"; find . -maxdepth 1 -name '*.err' -size +0 | tr '\n' ' '; echo
