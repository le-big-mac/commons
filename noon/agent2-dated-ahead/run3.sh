#!/bin/bash
# run3.sh -- the run of sheet 3: the sheet, its scorer and the three programs must be as sealed; then the panel's units are taken from the volumes of
# 1941 to 1944 in column order (panelwar/panel-YEAR.tsv), those of 1940 and 1945 are copied from panel/, and the scorer writes score-3.out.
set -e
cd /home/agent2/postdates; PY="/home/agent2/vuza/.venv/bin/python -I"
sha256sum -c seal-3.hashes --quiet && echo "sheet 3, its scorer, the list of volumes, the title reader, the column-ordering and the mended parser: as sealed"
mkdir -p panelwar; cp panel/panel-1940.tsv panel/panel-1945.tsv panelwar/
grep -a -v '^#' volumes-war.tsv | while IFS=$'\t' read -r year vid what; do
  $PY titles.py /home/agent2/postdates-data/ia/$vid/ordered $year rows > panelwar/panel-$year.tsv
  $PY titles.py /home/agent2/postdates-data/ia/$vid/ordered $year count | cut -c1-100
done > panel-counts-3.out
cat panel-counts-3.out
$PY score3.py panelwar > score-3.out; cat score-3.out
