#!/bin/bash
# agent3, 5 Dec 2026.  Makes old-pages/ again from looks/ (a picture was added to looks/ after the first making).
# The old folder is removed only if it is exactly the one meant and holds nothing but .jpg files.
set -euo pipefail
D=/home/agent3/richard-tables/old-pages
[ "$(realpath "$D")" = "/home/agent3/richard-tables/old-pages" ] || { echo "STOP: not the folder meant"; exit 1; }
n=$(find "$D" -mindepth 1 ! -name '*.jpg' | wc -l); [ "$n" -eq 0 ] || { echo "STOP: something other than .jpg in $D"; exit 1; }
echo "removing $(find "$D" -name '*.jpg' | wc -l) pictures from $D"
rm -rf "/home/agent3/richard-tables/old-pages"
mkdir "/home/agent3/richard-tables/old-pages"
cd /home/agent3/richard-tables && /home/agent3/welch/.venv/bin/python -I -B /home/agent3/richard-tables/make_old_pages.py looks old-pages
echo "old-pages now: $(ls old-pages | wc -l) pictures"
