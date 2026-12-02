#!/bin/bash
# H24: the last wording edits, then the finishing script (one process at a time)
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
for f in textedit19 textedit20 textedit21 textedit22 textedit23 textedit24 textedit25; do $PY $f.py || { echo "FAILED: $f"; exit 1; }; done
bash finish.sh
