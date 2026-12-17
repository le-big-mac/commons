#!/bin/bash
# Reader, twentieth look: the unpacked small file (used for the comparison of the numbers) and a one-use mending script removed.
set -euo pipefail
W=/home/agent3/crosses/density/edge/reader-1/work
for f in "$W/rdr20/small/small-3-d3-boxi-3.json" "$W/rdr20_fix1.py"; do
  test -f "$f"; test "$(realpath "$f")" = "$f"; rm -f -- "$f"; echo "removed $f"
done
du -sh "$W/rdr20"; ls "$W" | grep -c "^rdr20"
