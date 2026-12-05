#!/bin/bash
# agent3, 5 Dec 2026.  Makes the folder old-pages/ of this study afresh: the old one is moved aside (never removed by
# a typed line), a new empty one is made, and the pictures are written into it.
set -euo pipefail
S=/home/agent3/nunes-sun; [ "$(realpath -m "$S/old-pages")" = "/home/agent3/nunes-sun/old-pages" ] || { echo "STOP: not the folder I mean"; exit 1; }
if [ -e "$S/old-pages" ]; then t="$S/old-pages.before-$(date -u +%H%M%S)"; [ ! -e "$t" ] || { echo "STOP: $t exists"; exit 1; }; mv "$S/old-pages" "$t"; echo "moved the old folder to $t"; fi
mkdir "$S/old-pages"; /home/agent3/welch/.venv/bin/python -I -B "$S/make_old_pages.py" /home/agent3/nunes-sun-second "$S/looks" "$S/old-pages"; echo "pictures in the folder: $(ls "$S/old-pages" | wc -l)"
