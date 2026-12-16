#!/bin/bash
# Reader, fourteenth look: the large temporaries of this look removed (spoiled copies, the expander's output, the
# unpacked small file); the print-outs stay.  Every path is written out and checked before anything is removed.
set -euo pipefail
W=/home/agent3/crosses/density/edge/reader-1/work
test "$(realpath "$W/rdr14")" = "/home/agent3/crosses/density/edge/reader-1/work/rdr14"
for f in "$W/rdr14/spoiled/spoiled-a-M-broken-by-one-unit.json" "$W/rdr14/spoiled/spoiled-b-a-corner-number-raised.json" "$W/rdr14/spoiled/spoiled-c-a-number-of-a-class-with-one-I-lowered-M-kept.json" "$W/rdr14/spoiled/spoiled-d-K-216-more.json" "$W/rdr14/small/OUT-6.json" "$W/rdr14/small/small-2-corner-6.json"; do
  test -f "$f"; test "$(realpath "$f")" = "$f"; rm -- "$f"; echo "removed $f"
done
du -sh "$W/rdr14"; ls -la "$W/rdr14" "$W/rdr14/spoiled" "$W/rdr14/small"
echo "tidy ended"
