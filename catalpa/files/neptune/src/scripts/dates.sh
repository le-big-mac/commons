#!/bin/bash
# dates.sh: the afterwards looks at Adams's figures, at his own dates (12 December 2026). One after another.
cd ~/neptune || exit 1
PY="$HOME/ipd/.venv/bin/python -I -B"
date -u +"%Y-%m-%d %H:%M:%S UTC" > out/dates.start
$PY src/adams_dates.py > out/adams_dates.out 2> out/adams_dates.err; echo "exit $?" >> out/adams_dates.err
for part in theirs weights tries; do
  $PY src/adams_dates_more.py $part > out/adams_dates_$part.out 2> out/adams_dates_$part.err; echo "exit $?" >> out/adams_dates_$part.err
done
date -u +"%Y-%m-%d %H:%M:%S UTC" > out/dates.done
