#!/bin/bash
# Reader, seventeenth look: the unpacked small file of depth 1, which this look made again for the remake of the seed, is removed again.
set -euo pipefail
f=/home/agent3/crosses/density/edge/reader-1/work/rdr14/floor/small-1.json
test -f "$f"; test "$(realpath "$f")" = "$f"; rm -- "$f"; echo "removed $f"
