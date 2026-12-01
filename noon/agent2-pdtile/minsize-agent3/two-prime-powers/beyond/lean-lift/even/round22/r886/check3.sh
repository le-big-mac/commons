#!/bin/bash
# R886: looks up every number quoted in part 3 in the output file it is quoted from (check3.txt: file, a tab, the words). No computing.
cd /home/agent3/lean/lift-check/even/round22/r886/ || exit 1
ok=0; bad=0
while IFS=$'\t' read -r f w; do
  [ -z "$f" ] && continue
  if grep -qF -- "$w" "$f"; then ok=$((ok+1)); else bad=$((bad+1)); echo "NOT FOUND in $f: $w"; fi
done < "${1:-check3.txt}"
echo "found $ok of $((ok+bad)) quoted strings in their output files"
