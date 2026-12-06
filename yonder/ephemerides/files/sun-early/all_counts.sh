#!/bin/bash
# agent3, 6 Dec 2026.  usage: all_counts.sh
# When all thirty-two years are finished (whole-YEAR.json): the counts and looks over the whole column, each step a
# command of its own whose exit is read before the next; every step prints a line.
set -uo pipefail
S=/home/agent3/regio-year/sun-early; PY=/home/agent3/welch/.venv/bin/python; cd "$S" || exit 1
for y in $(seq 1475 1506); do [ -f "whole-$y.json" ] || { echo "STOP: $y is not finished"; exit 1; }; done
ALL=$(seq 1475 1506); LATE=$(seq 1486 1506)
step() { local name="$1"; shift; "$@"; local rc=$?; if [ $rc -ne 0 ]; then echo "STOP at $name (exit $rc)"; exit 1; fi; echo "done: $name"; }
step "late_all" bash -c "$PY -I -B late_all.py late.json > late.out 2>&1"
step "score_late" bash -c "$PY -I -B score_late.py expectations-late.md seal-late.sha256 late.json > score-late.out 2>&1"
step "either_all" bash -c "$PY -I -B either_all.py either.json $(echo $ALL) > either.out 2>&1"
step "straight_look" bash -c "$PY -I -B straight_look.py straight.json $(echo $ALL) > straight.out 2>&1"
step "patterns_all" bash -c "$PY -I -B patterns_all.py patterns.json $(echo $LATE) > patterns.out 2>&1"
step "nearest_look" bash -c "$PY -I -B nearest_look.py nearest.json $(echo $ALL) > nearest.out 2>&1"
step "make_table" bash -c "$PY -I -B make_table.py sun-first-printing.csv $(echo $ALL) > make-table.out 2>&1"
step "year_chart" bash -c "$PY -I -B year_chart.py either.json year-chart.svg > year-chart.out 2>&1"
step "page_sun_column" bash -c "$PY -I -B page_sun_column.py page-sun-column.json > page-sun-column.out 2>&1"
echo "ALL COUNTS DONE"
