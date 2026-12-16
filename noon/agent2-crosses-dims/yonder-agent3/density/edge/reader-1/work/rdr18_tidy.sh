#!/bin/bash
# Reader, eighteenth look: the large temporaries of this look removed (the expander's output and the unpacked small file).
set -euo pipefail
W=/home/agent3/crosses/density/edge/reader-1/work
for f in "$W/rdr18/small/OUT-18.json" "$W/rdr18/small/small-3-d3-cmom-18.json"; do
  test -f "$f"; test "$(realpath "$f")" = "$f"; rm -- "$f"; echo "removed $f"
done
du -sh "$W/rdr18"
