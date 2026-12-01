#!/bin/bash
# finish.sh [pin] -- from the fetched pictures to the page: the measures, the three sheets' scores (held against their first runs), the other
# ways of asking, the page's data, figures and chart, the page and the write-up, and the page's tests.  "pin" writes the unchanging words
# again (only after a deliberate change of words).  The pictures themselves are in ~/nights-data/img and are not part of this folder.
set -u
cd "$(dirname "$0")" || exit 1
PY="$HOME/vuza/.venv/bin/python -I"; IMG=$HOME/nights-data/img
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
( cat pictures.csv; tail -n +2 pictures-land.csv; tail -n +2 pictures-held.csv ) > pictures-all.csv
$PY measure.py pictures-all.csv "$IMG" table.csv | tail -1
for n in 1 2 3; do
  if [ $n = 1 ]; then $PY score1.py table.csv n-before-cap.txt > score$n.out 2>&1; else $PY score$n.py table.csv > score$n.out 2>&1; fi
  if cmp -s score$n.out score$n.first-run.out; then echo "sheet $n: scored again, the same as its first run: $(tail -1 score$n.out | cut -c1-60)"; else echo "sheet $n: DIFFERS from its first run"; fi
done
$PY analysis.py table.csv > analysis.out 2>&1
$PY alt.py pictures-all.csv "$IMG" alt.csv > alt.out 2>&1; $PY alt2.py pictures-all.csv "$IMG" alt2.csv > alt2.out 2>&1; $PY alt3.py pictures-all.csv "$IMG" alt3.csv > alt3.out 2>&1
$PY compose.py pictures.csv "$HOME/nights-data/wd" > compose.out 2>&1
$PY words.py table.csv > words.out 2>&1
$PY swatch.py pictures-all.csv "$IMG" swatches.json | tail -1
$PY page/make-data.py table.csv swatches.json "$HOME/nights-data/meta-all.json" "$HOME/nights-data/makers-all.json" page/data.json
cd page || exit 1
$PY test-core.py data.json > test-core.out 2>&1; head -1 test-core.out
$PY numbers.py ../table.csv ../alt.csv ../alt2.csv ../alt3.csv ../score1.first-run.out ../score2.first-run.out ../score3.first-run.out
$PY make-chart.py ../table.csv > /dev/null
$PY build.py data.json ../nights.html > /dev/null || exit 1
node measure-rooms.js ../nights.html > measure-rooms.out 2>&1; $PY make-rooms.py measure-rooms.out
$PY build.py data.json ../nights.html || exit 1
cd .. && $PY make-readme.py && cd page || exit 1
if [ "${1:-}" = pin ]; then PIN=yes timeout -k 10 900 node shot-nights.js ../nights.html data.json shots > shot-nights.out 2>&1; else timeout -k 10 900 node shot-nights.js ../nights.html data.json shots > shot-nights.out 2>&1; fi
tail -1 shot-nights.out
$PY broken-copies.py data.json > broken-copies.out 2>&1; tail -1 broken-copies.out
node picture.js ../nights.html ../nights.png > /dev/null
sha256sum ../nights.html ../README.md | cut -c1-80
