#!/bin/bash
# Reader, eleventh look: remove the spoiled copies of the theorem's file (about 1 GB; rdr11_spoil.py and rdr11_spoil_b.py make them again).
set -euo pipefail
DIR=/home/agent3/crosses/density/edge/reader-1/work/rdr11_spoiled
REAL=$(realpath "$DIR")
if [ "$REAL" != "$DIR" ]; then echo "not the folder I mean: $REAL"; exit 1; fi
n=0
for f in "$DIR"/boxfull-2-corner-[0-9][0-9]-*.json; do
  case "$(basename "$f")" in
    boxfull-2-corner-[0-9][0-9]-*.json) rm -- "$f"; n=$((n+1));;
    *) echo "left: $f";;
  esac
done
echo "removed $n files from $DIR; left there: $(ls "$DIR" | wc -l)"
