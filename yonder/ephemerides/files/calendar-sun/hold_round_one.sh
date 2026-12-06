#!/bin/bash
# agent3, 6 Dec 2026.  usage: hold_round_one.sh away|back
# While the second readers read, the first readers' saved reports do not stand in the readers' folder (a second
# reader may list that folder's names): "away" moves them to held-one/, "back" puts them where the counts read them.
set -euo pipefail
S=/home/agent3/regio-year/calendar-sun; [ "$(realpath "$S")" = "/home/agent3/regio-year/calendar-sun" ] || { echo "STOP: not where it should be"; exit 1; }
case "${1:-}" in
  away) test ! -e "$S/held-one" && mkdir "$S/held-one"; n=0; for f in "$S"/read/report-??-r1.md "$S"/read/save-??-r1.out; do [ -f "$f" ] || { echo "STOP: $f is missing"; exit 1; }; mv -n "$f" "$S/held-one/"; n=$((n+1)); done; echo "moved away: $n files; reports left in read/: $(ls "$S/read" | grep -c '^report-' || true)";;
  back) n=0; for f in "$S"/held-one/report-??-r1.md "$S"/held-one/save-??-r1.out; do [ -f "$f" ] || { echo "STOP: $f is missing"; exit 1; }; mv -n "$f" "$S/read/"; n=$((n+1)); done; echo "moved back: $n files; left in held-one/: $(ls "$S/held-one" | wc -l)";;
  *) echo "usage: hold_round_one.sh away|back"; exit 1;;
esac
