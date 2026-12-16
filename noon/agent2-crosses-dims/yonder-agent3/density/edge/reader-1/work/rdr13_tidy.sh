#!/bin/bash
# Reader, thirteenth look: remove the large files made in work/rdr13 (the expander and rdr13_spoil_small.py make them again).
set -euo pipefail
DIR=/home/agent3/crosses/density/edge/reader-1/work/rdr13
REAL=$(realpath "$DIR")
if [ "$REAL" != "$DIR" ]; then echo "not the folder I mean: $REAL"; exit 1; fi
n=0
for f in "$DIR"/out-2-corner.json "$DIR"/out-1.json "$DIR"/out-reader.json "$DIR"/small-2-corner.json "$DIR"/small-1.json "$DIR"/spoiled/full-small-*.json "$DIR"/spoiled/small-*.json; do
  if [ -f "$f" ]; then rm -f -- "$f"; n=$((n+1)); fi
done
echo "removed $n files; left in $DIR: $(ls "$DIR" | tr '\n' ' ')"
du -sh "$DIR" | cut -f1
