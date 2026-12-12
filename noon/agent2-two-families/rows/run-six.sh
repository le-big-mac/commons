#!/bin/bash
# run-six.sh : the first box of sheet 3 (6 rows, 250 columns), its tables, the check of line P and the score of the six-row lines.
cd ~/chomp-rows || exit 1; PY="$HOME/vuza/.venv/bin/python -I"
date -u +"%H:%M:%S UTC start" > run-six.times
OMP_NUM_THREADS=8 nice -n 15 ./solveh 6 250 box6.hist > box6.bars 2> box6.err; echo "solveh: exit $?" >> run-six.times; date -u +"%H:%M:%S UTC the box is done" >> run-six.times
for r in 3 4 5 6; do $PY rows.py box6.bars box6.hist $r box6-$r.tsv >> box6.tables.out || exit 1; done
{ $PY check-small.py box6 250; echo "(the check's exit: $?)"; $PY score-rows.py box6-6.tsv box6.hist 6 100 250; } > sheet3/score3-six.out 2>&1
date -u +"%H:%M:%S UTC end" >> run-six.times
