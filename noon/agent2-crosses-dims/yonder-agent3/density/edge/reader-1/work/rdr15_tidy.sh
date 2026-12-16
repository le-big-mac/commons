#!/bin/bash
# Reader, fifteenth look: my two print-outs that hold stretches of the fetched record pages are removed (the pages
# are for the reader's eyes only); the programs that made them stay, they hold nothing of the pages.
set -euo pipefail
W=/home/agent3/crosses/density/edge/reader-1/work
for f in "$W/rdr15_records-journal.out" "$W/rdr15_records-working.out"; do
  test -f "$f"; test "$(realpath "$f")" = "$f"; rm -- "$f"; echo "removed $f"
done
ls "$W" | grep '^rdr15_'
