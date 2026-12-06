#!/bin/bash
# finish.sh [write] -- every build and check of the study of Beaumont's table in the order in which each rests on the one before; stops at the first
# that fails.  Run it as `cd /home/agent2 && bash beaumont/finish.sh`.  It fetches nothing and sends nothing to a reader again: the readings are read
# where they lie.
set -e
cd /home/agent2/beaumont; PY="/home/agent2/vuza/.venv/bin/python -I"; DD=/home/agent2/beaumont-data; mkdir -p $DD/again $DD/control
[ "$(sha256sum expectations-1.md | cut -d' ' -f1)" = "$(cat seal-1.hash)" ] && cmp expectations-1.md sealed-1/expectations-1.md.as-sealed; echo "the sheet: as sealed"
cp table-1838.tsv $DD/again/table-1838.before.tsv; $PY table_compare.py readers/reading-A-report.md readers/reading-B-report.md readers/key-strips-b.tsv table-read-by-noon.tsv table-1838.tsv > table-compare.out; cmp table-1838.tsv $DD/again/table-1838.before.tsv; tail -n 1 table-compare.out
cp table-1833.tsv $DD/again/table-1833.before.tsv; $PY editions_compare.py > editions-compare.out; cmp table-1833.tsv $DD/again/table-1833.before.tsv; grep -a "first edition against Edinburgh" editions-compare.out
cp meals.tsv $DD/again/meals.before.tsv; $PY experiments_compare.py > experiments-compare.out; cmp meals.tsv $DD/again/meals.before.tsv; grep -a "meals for which either" experiments-compare.out
$PY made_up.py $DD/made-up > /dev/null; ( cd $DD/made-up && $PY /home/agent2/beaumont/score1.py table.tsv meals.tsv numbers.tsv match-A.md match-B.md ) > $DD/again/ruler-1.out; cmp ruler-1.out $DD/again/ruler-1.out; echo "the scorer on its made-up case: as it was"
$PY score1.py > $DD/again/score-1.out; cmp score-1.out $DD/again/score-1.out; grep -a -m 1 "SCORE:" score-1.out
$PY rows_look.py sealed > $DD/again/rows-look-sealed.out; cmp rows-look-sealed.out $DD/again/rows-look-sealed.out; echo "the sealed join: $(head -n 1 rows-look-sealed.out)"
$PY rows_look.py > $DD/again/rows-look.out; cmp rows-look.out $DD/again/rows-look.out; echo "the final join: $(head -n 1 rows-look.out)"
$PY placebo.py > $DD/again/placebo.out; cmp placebo.out $DD/again/placebo.out; echo "the placebo: as it was"
$PY meal_not_food.py > $DD/again/meal-not-food.out; cmp meal-not-food.out $DD/again/meal-not-food.out; echo "the look at meal against food: as it was"
$PY sibling_chance.py > $DD/again/sibling-chance.out; cmp sibling-chance.out $DD/again/sibling-chance.out; echo "the sibling rows' meals against chance: as it was"
$PY recount_compare.py > $DD/again/recount-compare.out; cmp check/recount-compare.out $DD/again/recount-compare.out; head -n 1 check/recount-compare.out
$PY make-numbers.py; $PY make-readme.py
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
sed 's/were entirely digested in ONE hour/were entirely digested in TWO hours/' README.md > $DD/control/README.md && grep -q 'digested in TWO hours' $DD/control/README.md
if $PY check-quotes.py $DD/control/README.md > $DD/control/check-quotes.out; then echo "THE CONTROL WAS NOT CAUGHT"; exit 1; else echo "the control (a quotation with one word changed): caught, $(tail -n 1 $DD/control/check-quotes.out | sed 's/.*: //')"; fi
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
$PY page/make-data.py page-data.json
( cd page && node test-core.js ../page-data.json > test-core.out; tail -n 1 test-core.out )
$PY page/make-points.py; $PY page/build.py
( cd page && { timeout -k 10 900 node shot-stomach.js ../stomach.html > shot-stomach.out 2>&1 || true; } ; tail -n 1 shot-stomach.out; grep -q 'assertions, 0 failed' shot-stomach.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1 || true; tail -n 1 broken-copies.out; grep -q 'BROKEN COPIES: 32 faults and 2 controls; 34 did as they should' broken-copies.out )
( cd page && timeout -k 10 300 node picture.js ../stomach.html ../stomach.png )
( cd page && node page-words.js ../stomach.html ../page-words.txt ) && echo "the page's words: $(wc -w < page-words.txt) words"
$PY publish-stomach.py $1
echo "FINISH: all as it should be"
