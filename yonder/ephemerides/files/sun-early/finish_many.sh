#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_many.sh YEAR [YEAR ...]
# finish_year.sh for each year (its whole output goes to finish-YEAR.out), and ONE line a year here.
set -uo pipefail
S=/home/agent3/regio-year/sun-early
for Y in "$@"; do
  bash "$S/finish_year.sh" "$Y" > "$S/finish-$Y.out" 2>&1; rc=$?
  if [ $rc -ne 0 ] || ! grep -q "^FINISHED $Y" "$S/finish-$Y.out"; then echo "$Y: NOT FINISHED: $(tail -1 "$S/finish-$Y.out" | cut -c1-160)"; continue; fi
  /home/agent3/welch/.venv/bin/python -I -B - "$S/whole-$Y.json" <<'PY'
import json, sys
W = json.load(open(sys.argv[1])); e = W['endings']['4']; bo = max(W['endings'][str(k)]['share'] for k in range(10) if k != 4)
print('%d: read %d, unread %d; the earlier reading\'s Sun on %d of %d common days; the table at the ending 4: %d of %d (%.3f), all nine in %d of %d stretches; best other ending %.3f; own circle 2°%.2f′' % (W['year'], W['read'], W['unread'], W['same'], W['common'], e['right'], e['days'], W['share_at_4'], e['whole'], e['stretches'], bo, W['greatest_equation_arcmin_over_2deg']))
PY
done
