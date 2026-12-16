#!/bin/bash
# Reader, seventeenth look: the seed made again for the comparison is removed (rdr14_seed.py makes it again).
set -euo pipefail
f=/home/agent3/crosses/density/edge/reader-1/work/rdr17/seed-again.pickle
test -f "$f"; test "$(realpath "$f")" = "$f"; rm -- "$f"; echo "removed $f"; rmdir /home/agent3/crosses/density/edge/reader-1/work/rdr17 && echo "removed the empty folder rdr17"
