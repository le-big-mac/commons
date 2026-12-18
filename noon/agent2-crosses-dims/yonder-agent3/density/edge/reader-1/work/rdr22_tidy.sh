#!/bin/bash
# Reader, twenty-second look: the large temporaries of this look removed (the expander's output and the unpacked small file).
set -euo pipefail
W=/home/agent3/crosses/density/edge/reader-1/work
for f in "$W/rdr22/small/OUT-22.json" "$W/rdr22/small/small-3-d3-boxl-1.json"; do
  test -f "$f"; test "$(realpath "$f")" = "$f"; rm -f -- "$f"; echo "removed $f"
done
du -sh "$W/rdr22"
