#!/bin/bash
# finish.sh [write] -- every build and check of the study "Dated ahead" in the order in which each rests on the one before; stops at the first that
# fails.  Run it as `cd /home/agent2 && bash postdates/finish.sh`.  It fetches nothing and sends nothing to a reader again: the catalog's text and
# word boxes are read where they lie (~/postdates-data/ia), and so are the readings.
set -e
cd /home/agent2/postdates; PY="/home/agent2/vuza/.venv/bin/python -I"; DD=/home/agent2/postdates-data; mkdir -p $DD/again/rows $DD/again/rows2 $DD/again/panel $DD/control
sha256sum -c seal-1.hashes --quiet && cmp expectations-1.md sealed-1/expectations-1.md.as-sealed && [ "$(sha256sum expectations-1.md | cut -d' ' -f1)" = "$(cat seal-1.hash)" ]; echo "sheet 1, its parser, scorer and volumes: as sealed"
sha256sum -c seal-2.hashes --quiet && cmp expectations-2.md sealed-2/expectations-2.md.as-sealed && [ "$(sha256sum expectations-2.md | cut -d' ' -f1)" = "$(cat seal-2.hash)" ]; echo "sheet 2, the title reader, the column-ordering, the mended parser and the scorer: as sealed"
$PY made_up.py $DD/made-up > /dev/null; (echo "== the full made-up case"; $PY score1.py $DD/made-up/full; echo; echo "== the short one (1950 has 500 units)"; $PY score1.py $DD/made-up/short | tail -14) > $DD/again/ruler-1.out 2>&1; cmp ruler-1.out $DD/again/ruler-1.out
sha256sum -c seal-3.hashes --quiet && cmp expectations-3.md sealed-3/expectations-3.md.as-sealed && [ "$(sha256sum expectations-3.md | cut -d' ' -f1)" = "$(cat seal-3.hash)" ]; echo "sheet 3 and its scorer: as sealed"
$PY score3.py made-up > $DD/again/ruler-3.out; cmp ruler-3.out $DD/again/ruler-3.out
$PY made_up2.py $DD/made-up2 > /dev/null; $PY score2.py $DD/made-up2/panel $DD/made-up2/rows --table > $DD/again/ruler-2.out 2>&1; cmp ruler-2.out $DD/again/ruler-2.out; echo "the three scorers on their made-up cases: as they were"
grep -a -P '\tscored$' volumes.tsv | while IFS=$'\t' read -r year vid what; do
  $PY parse_cce.py $DD/ia/$vid $year rows > $DD/again/rows/rows-$year.tsv; cmp rows/rows-$year.tsv $DD/again/rows/rows-$year.tsv
  $PY parse_cce2.py $DD/ia/$vid $year rows > $DD/again/rows2/rows-$year.tsv; cmp rows2/rows-$year.tsv $DD/again/rows2/rows-$year.tsv
  $PY titles.py $DD/ia/$vid/ordered $year rows > $DD/again/panel/panel-$year.tsv; cmp panel/panel-$year.tsv $DD/again/panel/panel-$year.tsv
done; echo "the units of fourteen volumes by the sealed parser, by the mended one, and the panel's: as they were"
$PY score1.py rows > $DD/again/score-1.out; cmp score-1.out $DD/again/score-1.out; grep -a -m 1 "SCORE:" score-1.out
$PY score1.py rows2 > $DD/again/score-1-mended.out; cmp score-1-mended.out $DD/again/score-1-mended.out; echo "beside it, by the mended parser: $(grep -a -m 1 'SCORE:' score-1-mended.out | cut -c1-55)"
$PY score2.py panel rows2 --table > $DD/again/score-2.out; cmp score-2.out $DD/again/score-2.out; grep -a -m 1 "SCORE:" score-2.out
mkdir -p $DD/again/panelwar; cmp panel/panel-1940.tsv panelwar/panel-1940.tsv; cmp panel/panel-1945.tsv panelwar/panel-1945.tsv
grep -a -v '^#' volumes-war.tsv | while IFS=$'\t' read -r year vid what; do $PY titles.py $DD/ia/$vid/ordered $year rows > $DD/again/panelwar/panel-$year.tsv; cmp panelwar/panel-$year.tsv $DD/again/panelwar/panel-$year.tsv; done
$PY score3.py panelwar > $DD/again/score-3.out; cmp score-3.out $DD/again/score-3.out; grep -a -m 1 "SCORE:" score-3.out
$PY panel_table.py > $DD/again/panel-table.out; cmp panel-table.out $DD/again/panel-table.out; tail -n 1 panel-table.out
$PY validation_compare.py > $DD/again/compare.out; cmp validation/compare.out $DD/again/compare.out; grep -a "^THE PROGRAM AGAINST" validation/compare.out | cut -c1-150
$PY validation_compare.py war > $DD/again/compare-war.out; cmp validation/compare-war.out $DD/again/compare-war.out; grep -a "^THE PROGRAM AGAINST" validation/compare-war.out | cut -c1-150
# the looks made after the checker's report: each print-out made again and compared
for look in days_look mending_sizes lost_1910 o_for_zero turns_look received_look reach_all; do out=$(echo $look | tr _ -).out; $PY $look.py > $DD/again/$out; cmp $out $DD/again/$out; done; echo "seven looks made after the checker's report: as they were"
for n in 4 5 6; do cmp expectations-$n.md sealed-$n/expectations-$n.md.as-sealed && [ "$(sha256sum expectations-$n.md | cut -d' ' -f1)" = "$(cat seal-$n.hash)" ]; done; sha256sum -c seal-5.hashes --quiet; echo "sheets 4, 5 and 6, and what sheet 5's readers were given: as sealed"
$PY units_compare.py > $DD/again/units-compare.out; cmp validation/units-compare.out $DD/again/units-compare.out; tail -n 1 validation/units-compare.out
$PY score45.py > $DD/again/score-45.out; cmp score-45.out $DD/again/score-45.out; grep -a "^SHEET" score-45.out | cut -c1-90
$PY score6.py > $DD/again/score-6.out; cmp score-6.out $DD/again/score-6.out; grep -a "^SHEET" score-6.out | cut -c1-90
$PY kinds_compare.py > $DD/again/kinds-compare.out; cmp kinds/compare.out $DD/again/kinds-compare.out; head -n 1 kinds/compare.out
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
$PY page/make-data.py page-data.json
$PY make-numbers.py; $PY make-readme.py
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
$PY -c "
import re; t = open('/home/agent2/postdates/README.md', encoding='utf-8').read(); t2, n = re.subn(r'gap of about\s+twenty\s+days\s+by\s+making', 'gap of about thirty days by making', t); assert n == 1, n
open('$DD/control/README.md', 'w', encoding='utf-8').write(t2)" && grep -q 'about thirty days by making' $DD/control/README.md
if $PY check-quotes.py $DD/control/README.md > $DD/control/check-quotes.out; then echo "THE CONTROL WAS NOT CAUGHT"; exit 1; else echo "the control (a quotation with one word changed): caught, $(tail -n 1 $DD/control/check-quotes.out | sed 's/.*: //')"; fi
( cd page && node test-core.js ../page-data.json > test-core.out; tail -n 1 test-core.out )
$PY page/make-points.py; $PY page/build.py
( cd page && { timeout -k 10 900 node shot-ahead.js ../ahead.html > shot-ahead.out 2>&1 || true; } ; tail -n 1 shot-ahead.out; grep -q 'assertions, 0 failed' shot-ahead.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1 || true; tail -n 1 broken-copies.out; grep -q 'BROKEN COPIES: 36 faults and 2 controls; 38 did as they should' broken-copies.out )
( cd page && timeout -k 10 300 node picture.js ../ahead.html ../ahead.png )
( cd page && node page-words.js ../ahead.html ../page-words.txt ) && echo "the page's words: $(wc -w < page-words.txt) words"
$PY publish-ahead.py $1
echo "FINISH: all as it should be"
