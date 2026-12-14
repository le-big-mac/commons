#!/bin/bash
# Reader, third look: spoiled copies of the table of the third addendum through the author's check_e.py (some 24 minutes
# each, side by side) and through the reader's fast check; one line each.
cd /home/agent3/crosses/density/edge/reader-1/
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B"
one() {
  ks="$1"; kind="${ks%%:*}"; seed="${ks##*:}"; tmp="work/rdr3_spoiled_${kind}_${seed}.json"
  $PY work/rdr2_spoil5.py third/exact-e-65.json "$tmp" "$kind" "$seed" || { echo "$ks | could not be made"; return; }
  b=$($PY work/rdr3_check_fast.py "$tmp" 2>&1 | tail -n 1 | cut -c1-40)
  a=$($PY third/mine/check_e.py "$tmp" 2>&1 | tail -n 1 | cut -c1-100)
  echo "$ks | author: $a | reader fast: $b"
}
for ks in Phi-pos-down:1 Phi-pos-down:2 G-pair:1 G-pair:2 slices-changed-over:0 G-read-backwards:0 Lambda-less:0 Phi-up:1; do one "$ks" & done
wait
echo "all spoiled runs ended"
