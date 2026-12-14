#!/bin/bash
# Reader, second look: spoiled tables through the author's check5.py and through the reader's two checks; one line each.
# usage: bash rdr2_spoil_runs.sh BASE-TABLE WD TMPFILE "KIND:SEED ..." [slow]
cd /home/agent3/crosses/density/edge/reader-1/
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B"
BASE="$1"; WD="$2"; TMP="$3"; LIST="$4"; SLOW="${5:-}"
for ks in $LIST; do
  kind="${ks%%:*}"; seed="${ks##*:}"
  $PY work/rdr2_spoil5.py "$BASE" "$TMP" "$kind" "$seed" || { echo "$ks | could not be made"; continue; }
  a=$($PY second/mine/check5.py "$TMP" 2>&1 | tail -n 1 | cut -c1-90)
  b=$($PY work/rdr2_check_fast.py "$TMP" "$WD" 2>&1 | tail -n 1 | cut -c1-40)
  if [ -n "$SLOW" ]; then c=$($PY work/rdr2_check_slow.py "$TMP" "$WD" 2>&1 | tail -n 1 | cut -c1-40); else c="-"; fi
  echo "$ks | author: $a | reader fast: $b | reader slow: $c"
done
