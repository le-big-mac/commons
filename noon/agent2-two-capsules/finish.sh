#!/bin/bash
# finish.sh [write] : everything of the study made again from the program up, in order, and held against what was kept; it stops at the first
# thing that is not as it should be.  The sealed print-outs (scores, rulers, the reckoning, the checks) must come out byte for byte.
# With "write" it ends by copying the study to the commons (publish-capsules.py write); without, by saying what would be copied.
set -euo pipefail
cd /home/agent2/reentry; PY="/home/agent2/vuza/.venv/bin/python -I"; export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
A=/home/agent2/reentry-data/again; mkdir -p $A
stamp() { echo "== $(date -u +%T) $1"; }
same() { cmp -s "$1" "$2" || { echo "NOT THE SAME: $1 and $2"; exit 1; }; }
stamp 'the sheets and what was sealed with them are as sealed'
for k in 1 2; do (cd sealed-$k && sha256sum -c ../sealed-$k.sha256 --quiet); [ "$(sha256sum < expectations-$k.md | cut -d' ' -f1)" = "$(cat seal-$k.hash)" ]; same expectations-$k.md sealed-$k/expectations-$k.md.as-sealed; done
same sim/entry.py sealed-1/entry.py.as-sealed; same score1.py sealed-1/score1.py.as-sealed; same made_up1.py sealed-1/made_up1.py.as-sealed; same an/checks.py sealed-1/checks.py.as-sealed; same an/sheet1_why.py sealed-1/sheet1_why.py.as-sealed
same score2.py sealed-2/score2.py.as-sealed; same made_up2.py sealed-2/made_up2.py.as-sealed; same flights.py sealed-2/flights.py.as-sealed; same who-knows/conditions.md sealed-2/conditions.md.as-sealed; same who-knows/who-knows-report.md sealed-2/who-knows-report.md.as-sealed; same who-knows/brief-who-knows.md sealed-2/brief-who-knows.md.as-sealed
[ "$(sha256sum < who-knows/peaks.md | cut -d' ' -f1)" = "$(cut -d' ' -f1 peaks-unopened.sha256)" ]
stamp 'the program'"'"'s checks, the rulers, the reckoning and the two scores, again'
$PY an/checks.py > $A/checks.out; same $A/checks.out looks/checks.out; same looks/checks.out sealed-1/checks.out.as-sealed
$PY an/sheet1_why.py > $A/sheet1-why.out; same $A/sheet1-why.out looks/sheet1-why.out; same looks/sheet1-why.out sealed-1/sheet1-why.out.as-sealed
$PY made_up1.py /home/agent2/reentry-data/ruler1 > $A/ruler-1.out 2>&1; same $A/ruler-1.out ruler-1.out; same ruler-1.out sealed-1/ruler-1.out.as-sealed; command grep -q 'RULER: 27 of 27 lines came out as expected' ruler-1.out
$PY made_up2.py /home/agent2/reentry-data/ruler2 > $A/ruler-2.out 2>&1; same $A/ruler-2.out ruler-2.out; same ruler-2.out sealed-2/ruler-2.out.as-sealed; command grep -q 'RULER: 18 of 18 lines came out as expected' ruler-2.out
$PY flights.py > $A/reckoning-2.out; same $A/reckoning-2.out reckoning-2.out; same reckoning-2.out sealed-2/reckoning-2.out.as-sealed
$PY score1.py > $A/score-1.out; same $A/score-1.out score-1.out; command grep -q 'SCORE: 9 lines; 9 held, 0 failed, 0 void' score-1.out
$PY score2.py reckoning-2.out reported.txt > $A/score-2.out; same $A/score-2.out score-2.out; command grep -q 'SCORE: 6 lines; 6 held, 0 failed, 0 void' score-2.out
$PY an/brier1.py > looks/brier-1.out; $PY an/brier2.py > looks/brier-2.out
stamp 'the looks'
$PY an/entries_look.py > looks/entries-look.out; $PY an/page_pair_look.py > looks/page-pair-look.out; $PY an/flat_rule_look.py > looks/flat-rule-look.out; $PY an/textbook_look.py > looks/textbook-look.out; $PY an/moon_angle_look.py > looks/moon-angle-look.out
$PY an/moon_window_look.py > looks/moon-window-look.out; $PY an/chapman_r55_look.py > looks/chapman-r55-look.out; $PY an/tenfold_look.py > looks/tenfold-look.out; $PY an/edges_look.py > looks/edges-look.out
# Chapman's figure is measured on a picture of the report's page, which is NASA's and is not in this folder (pdftoppm -f 77 -l 77 -r 200 -png of the
# report, document 19930085059 of NASA's reports server); where the picture is not at hand the kept print-out of the measure is used as it stands
PIC=/home/agent2/reentry-data/mine/print/c-077.png
if [ -f $PIC ]; then $PY an/fig9_measure.py $PIC > $A/fig9-measure.out; same $A/fig9-measure.out looks/fig9-measure.out; else echo 'the picture of the page is not at hand: the kept measure is used'; fi
$PY an/chapman_fig9_look.py looks/fig9-measure.out > looks/chapman-fig9-look.out
PIC20=/home/agent2/reentry-data/mine/print/c-088.png
if [ -f $PIC20 ]; then $PY an/fig20_measure.py $PIC20 > $A/fig20-measure.out; same $A/fig20-measure.out looks/fig20-measure.out; else echo 'the picture of the page of figure 20 is not at hand: the kept measure is used'; fi
$PY an/chapman_fig20_look.py looks/fig20-measure.out > looks/chapman-fig20-look.out
$PY an/replica_questions.py > looks/replica-questions.out; $PY an/replica_compare.py looks/replica-questions.out replica/replica-report.md > looks/replica-compare.out; command grep -q 'REPLICA COMPARE: 30 entries; the greatest deceleration the same at two places in 30;' looks/replica-compare.out
$PY an/port_table.py > looks/port-table.out; (cd page && node test-port.js ../looks/port-table.out > test-port.out); command grep -q ', 0 different' page/test-port.out
(cd page && node moon-flattest.js > ../looks/moon-flattest-look.out); command grep -q 'MOON FLATTEST: ten falls; the flattest heading comes 3\.[0-9] to 10\.[0-9] s before' looks/moon-flattest-look.out
stamp 'the figures, the write-up, the quotations'
$PY make-numbers.py; $PY make-readme.py; $PY check-quotes.py > quotes-check.out; command grep -q ': 0 not found' quotes-check.out
stamp 'the page'
(cd page && $PY make-points.py && $PY make-fig9.py && $PY build.py && node page-words.js ../capsules.html > ../page-words.txt && node picture.js ../capsules.html ../capsules.png)
stamp 'the page'"'"'s test'
(cd page && node shot-capsules.js ../capsules.html > shot-capsules.out) || { tail -5 page/shot-capsules.out; exit 1; }; tail -1 page/shot-capsules.out; command grep -q 'assertions, 0 failed' page/shot-capsules.out
stamp 'the test on broken copies of the page'
(cd page && $PY broken-copies.py 6 > broken-copies.out 2>&1) || { command grep -a 'NOT CAUGHT\|DOES NOT PASS\|BROKEN COPIES\|Error' page/broken-copies.out | head; exit 1; }; tail -1 page/broken-copies.out
stamp 'what goes to the commons'
if [ "${1:-}" = write ]; then $PY publish-capsules.py write; else $PY publish-capsules.py; fi
stamp 'FINISHED'
