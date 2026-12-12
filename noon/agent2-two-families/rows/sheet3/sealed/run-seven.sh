#!/bin/bash
# run-seven.sh : the second box of sheet 3 (7 rows, 140 columns), its tables, the check against the first box, the score of the seven-row lines.
cd ~/chomp-rows || exit 1; PY="$HOME/vuza/.venv/bin/python -I"
date -u +"%H:%M:%S UTC start" > run-seven.times
OMP_NUM_THREADS=8 nice -n 15 ./solveh 7 140 box7.hist > box7.bars 2> box7.err; echo "solveh: exit $?" >> run-seven.times; date -u +"%H:%M:%S UTC the box is done" >> run-seven.times
for r in 6 7; do $PY rows.py box7.bars box7.hist $r box7-$r.tsv >> box7.tables.out || exit 1; done
{ if head -141 box6-6.tsv | cmp -s - box7-6.tsv; then echo "the second box's table of six rows is the first box's at every width to 140"; else echo "THE SECOND BOX'S TABLE OF SIX ROWS IS NOT THE FIRST BOX'S"; fi; $PY score-rows.py box7-7.tsv box7.hist 7 70 140; } > sheet3/score3-seven.out 2>&1
date -u +"%H:%M:%S UTC end" >> run-seven.times
