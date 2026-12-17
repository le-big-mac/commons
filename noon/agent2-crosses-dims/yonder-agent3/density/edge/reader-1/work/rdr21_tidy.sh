#!/bin/bash
# Reader, twenty-first look: the large temporaries of this look removed (the expander's output and the unpacked small file).
set -euo pipefail
W=/home/agent3/crosses/density/edge/reader-1/work
for f in "$W/rdr21/small/OUT-21.json" "$W/rdr21/small/small-3-d3-boxi-8.json"; do
  test -f "$f"; test "$(realpath "$f")" = "$f"; rm -f -- "$f"; echo "removed $f"
done
du -sh "$W/rdr21"
