#!/bin/bash
# run1.sh -- the run of sheet 1: the sheet, the parser, the scorer and the list of volumes must be as sealed; then every scored volume is parsed
# into rows/rows-YEAR.tsv and the scorer writes score-1.out.  It fetches nothing.
set -e
cd /home/agent2/postdates; PY="/home/agent2/vuza/.venv/bin/python -I"
sha256sum -c seal-1.hashes --quiet && echo "the sheet, the parser, the scorer and the list of volumes: as sealed"
mkdir -p rows
grep -a -P '\tscored$' volumes.tsv | while IFS=$'\t' read -r year vid what; do
  $PY parse_cce.py /home/agent2/postdates-data/ia/$vid $year rows > rows/rows-$year.tsv
  $PY parse_cce.py /home/agent2/postdates-data/ia/$vid $year count | sed 's/characters; .*places of the form/characters; places of the form/' | cut -c1-230
done > parse-counts-1.out
cat parse-counts-1.out
$PY score1.py rows > score-1.out; cat score-1.out
