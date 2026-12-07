#!/bin/bash
# finish.sh [write] -- every build and check of the study "The nickel packet" in the order in which each rests on the one before; stops at the first
# that fails.  Run it as `cd /home/agent2 && bash pansy/finish.sh`.  It fetches nothing and sends nothing to a reader again: the catalogs' texts are
# read where they lie (~/pansy-data/text), and so are the readings.  Each print-out is made afresh into ~/pansy-data/again and compared.
set -e
cd /home/agent2/pansy; PY="/home/agent2/vuza/.venv/bin/python -I"; DD=/home/agent2/pansy-data; AG=$DD/again; mkdir -p $AG $DD/control
for n in 1 2 3 4; do sha256sum -c seal-$n.hashes --quiet && cmp expectations-$n.md sealed-$n/expectations-$n.md.as-sealed && [ "$(sha256sum expectations-$n.md | cut -d' ' -f1)" = "$(cat seal-$n.hash)" ]; done; echo "the four sheets, their scorers, rulers and what else was sealed with them: as sealed"
rm -rf $DD/made-up3 $DD/made-up3small $DD/made-up4 $DD/made-up4late
$PY made_up3.py $DD/made-up3 > /dev/null; $PY made_up3.py $DD/made-up3small small > /dev/null
(echo '== the made-up panel (seventeen houses kept)'; $PY score3.py $DD/made-up3; echo; echo '== the small made-up panel (seven houses kept: every line void)'; $PY score3.py $DD/made-up3small) > $AG/ruler-3.out 2>&1; cmp ruler-3.out $AG/ruler-3.out
(for v in "" late; do d=$DD/made-up4$v; $PY made_up4.py $d $v > /dev/null; echo "== the made-up case ${v:-without \"late\"}"; $PY score4.py $d; echo; done) > $AG/ruler-4.out 2>&1; cmp ruler-4.out $AG/ruler-4.out; echo "the scorers of sheets 3 and 4 on their made-up cases: as they were"
$PY score.py $DD > $AG/score-1.out; cmp score-1.out $AG/score-1.out; grep -a -m 1 "^SCORE:" score-1.out
$PY score2.py > $AG/score-2.out; cmp score-2.out $AG/score-2.out; grep -a -m 1 "^SHEET" score-2.out
$PY score3.py $DD > $AG/score-3.out; cmp score-3.out $AG/score-3.out; grep -a -m 1 "^SHEET" score-3.out
$PY score4.py $DD > $AG/score-4.out; cmp score-4.out $AG/score-4.out; grep -a -m 1 "^SHEET" score-4.out
for look in forms_look size_look reach_look garble_look numword_look missed_look panel_look title_years count_panel share_look same_names lot_vs_panel halfcent_look issued_look second_look last_asks; do out=$(echo $look | tr _ -).out; $PY $look.py > $AG/$out; cmp $out $AG/$out; done
for look in panel_look share_look houses_table; do out=$(echo $look | tr _ -)-mended.out; $PY $look.py mended > $AG/$out; cmp $out $AG/$out; done
$PY farmer_look.py > $AG/farmer-look.out; cmp farmer-look.out $AG/farmer-look.out; echo "eighteen looks made after the scores, three of them also by the mended pattern: as they were"
$PY units_compare.py > $AG/compare.out; cmp validation/compare.out $AG/compare.out; $PY units_compare2.py > $AG/compare-2.out; cmp validation/compare-2.out $AG/compare-2.out; tail -n 1 validation/compare-2.out | cut -c1-120
$PY price_tables.py $AG/tables > /dev/null; diff -r tables $AG/tables > /dev/null; echo "the tables of every counted catalog's prices and the fetches' logs: as they were"
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
$PY page/make-data.py page-data.json $DD
$PY make-numbers.py; $PY make-readme.py
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
$PY -c "
import re; t = open('/home/agent2/pansy/README.md', encoding='utf-8').read(); t2, n = re.subn(r'we have gone back to 5c\s+packets\. This, however, does not mean', 'we have gone back to 5c packets. This, however, does mean', t); assert n >= 1, n
open('$DD/control/README.md', 'w', encoding='utf-8').write(t2)"
if $PY check-quotes.py $DD/control/README.md > $DD/control/check-quotes.out; then echo "THE CONTROL WAS NOT CAUGHT"; exit 1; else echo "the control (a quotation with one word left out): caught, $(tail -n 1 $DD/control/check-quotes.out | sed 's/.*: //')"; fi
$PY page/cut-for-page.py > /dev/null
( cd page && node test-core.js ../page-data.json > test-core.out; tail -n 1 test-core.out; grep -q ', 0 different' test-core.out )
$PY page/make-points.py; $PY page/build.py
( cd page && { timeout -k 10 900 node shot-nickel.js ../nickel.html > shot-nickel.out 2>&1 || true; } ; tail -n 1 shot-nickel.out; grep -q 'assertions, 0 failed' shot-nickel.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1 || true; tail -n 1 broken-copies.out; grep -q 'BROKEN COPIES: 40 faults and 2 controls; 42 did as they should' broken-copies.out )
( cd page && timeout -k 10 300 node picture.js ../nickel.html ../nickel.png )
( cd page && node page-words.js ../nickel.html ../page-words.txt ) && echo "the page's words: $(wc -w < page-words.txt) words"
$PY publish-nickel.py $1
echo "FINISH: all as it should be"
