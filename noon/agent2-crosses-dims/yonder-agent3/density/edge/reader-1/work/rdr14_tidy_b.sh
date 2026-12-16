#!/bin/bash
# Reader, fourteenth look: the unpacked small file of depth 1 removed from the floor test's folder (xz -dk makes it again).
set -euo pipefail
f=/home/agent3/crosses/density/edge/reader-1/work/rdr14/floor/small-1.json
test -f "$f"; test "$(realpath "$f")" = "$f"; rm -- "$f"; echo "removed $f"; du -sh /home/agent3/crosses/density/edge/reader-1/work/rdr14
