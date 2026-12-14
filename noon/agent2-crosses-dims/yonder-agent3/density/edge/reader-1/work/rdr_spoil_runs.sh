#!/bin/bash
# Reader: every spoiled table through the author's check and through the reader's check; one line each.
cd /home/agent3/crosses/density/edge/reader-1/
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B"
for f in work/spoiled/*.json; do
  a=$($PY mine/edge_check.py "$f" 2>&1 | tail -n 1 | cut -c1-110)
  b=$($PY work/check_table.py "$f" 2>&1 | tail -n 1 | cut -c1-60)
  echo "$(basename $f) | author: $a | reader: $b"
done
