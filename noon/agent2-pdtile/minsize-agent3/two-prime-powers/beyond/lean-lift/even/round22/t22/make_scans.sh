#!/bin/bash
# T22: the lines of the scans for part 3 (verbatim from the outputs of nbhd22.py, the multisets cut)
cd /home/agent3/lean/lift-check/even/round22/t22/ || exit 1
for f in "$@"; do
  printf -- '   - `%s`: ' "$f"
  sed -n '1,4p' "$f" | sed -e 's/, eleven pairs \[[0-9, ]*\]//' -e 's/;  */; /g' | tr '\n' '|' | sed -e 's/|$//' -e 's/|/. /g'
  echo
  grep '^   pair' "$f" | sed -e 's/: \[[0-9, ]*\]$//' -e 's/^   pair/     - pair/'
done
