#!/bin/bash
# Reader, twentieth look: the large temporaries of this look removed (the expander's output and the unpacked small file).
set -euo pipefail
W=/home/agent3/crosses/density/edge/reader-1/work
for f in "$W/rdr20/small/OUT-20.json" "$W/rdr20/small/small-3-d3-boxi-3.json"; do
  test -f "$f"; test "$(realpath "$f")" = "$f"; rm -f -- "$f"; echo "removed $f"
done
du -sh "$W/rdr20"
