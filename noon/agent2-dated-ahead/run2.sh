#!/bin/bash
# run2.sh -- the run of sheet 2: the sheet and the four programs must be as sealed; then the panel's units are taken from every scored volume in
# column order (panel/panel-YEAR.tsv) and the scorer writes score-2.out.  It fetches nothing (the word boxes are on disk; reorder.py has made
# VOLUME/ordered/ for each).
set -e
cd /home/agent2/postdates; PY="/home/agent2/vuza/.venv/bin/python -I"
sha256sum -c seal-2.hashes --quiet && echo "the sheet, the title reader, the column-ordering, the mended parser, the scorer and the list of volumes: as sealed"
mkdir -p panel
grep -a -P '\tscored$' volumes.tsv | while IFS=$'\t' read -r year vid what; do
  $PY titles.py /home/agent2/postdates-data/ia/$vid/ordered $year rows > panel/panel-$year.tsv
  $PY titles.py /home/agent2/postdates-data/ia/$vid/ordered $year count | cut -c1-100
done > panel-counts-2.out
cat panel-counts-2.out
$PY score2.py panel rows2 --table > score-2.out; cat score-2.out
