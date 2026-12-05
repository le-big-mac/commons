#!/bin/bash
# finish.sh [write] -- every build and check of the study "The age of the news" in the order in which each rests on the one before; stops at the
# first that fails.  Run it as `cd /home/agent2 && bash datelines/finish.sh`.  It fetches nothing (the pages' texts and pictures are read where
# they lie, and the rules are not run again over them: their tables are) and sends nothing to a reader again.
set -e
cd /home/agent2/datelines; PY="/home/agent2/vuza/.venv/bin/python -I"; DD=/home/agent2/datelines-data; BX=$DD/box/1846
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
for i in 1 2 3; do ( cd sealed-$i && sha256sum -c ../seal-$i.sha256 > /dev/null ) && [ "$(sha256sum seal-$i.sha256 | cut -d' ' -f1)" = "$(cat seal-$i.hash)" ]; for f in sealed-$i/*.as-sealed; do g=$(basename $f .as-sealed); cmp $g $f; done; done; echo "the three sheets and what they were sealed with: as sealed, and the files in use are the sealed ones"
$PY test_extract.py | tail -n 1; $PY test_extract2.py | tail -n 1
mkdir -p $DD/made-up $DD/again
( $PY made_up.py $DD/made-up/table1.tsv; $PY score.py $DD/made-up/table1.tsv ) > $DD/again/ruler-1.out 2>&1 || true; tail -n 19 ruler-1.out > $DD/again/r1a; tail -n 19 $DD/again/ruler-1.out > $DD/again/r1b; cmp $DD/again/r1a $DD/again/r1b
( $PY made_up2.py $DD/made-up/table2.tsv; $PY score2.py $DD/made-up/table2.tsv ) > $DD/again/ruler-2.out; cmp ruler-2.out $DD/again/ruler-2.out
( $PY made_up3.py $DD/made-up/box3.tsv; $PY score3.py $DD/made-up/box3.tsv ) > $DD/again/ruler-3.out; cmp ruler-3.out $DD/again/ruler-3.out; echo "the three scorers on their made-up tables: as they were"
$PY score.py datelines.tsv > $DD/again/score-1.out; cmp score-1.out $DD/again/score-1.out; $PY score2.py table2.tsv > $DD/again/score-2.out; cmp score-2.out $DD/again/score-2.out
$PY box_compare.py readers/reading-a.md readers/reading-b.md readers/key-b-1846.tsv $DD/again/box-1846.tsv readers/decisions-1846.tsv > $DD/again/compare.out; cmp box-1846.tsv $DD/again/box-1846.tsv; cmp readers/compare-final.out $DD/again/compare.out
$PY score3.py box-1846.tsv > $DD/again/score-3.out; cmp score-3.out $DD/again/score-3.out; echo "the three scores: as they were ($(tail -n 1 score-3.out | cut -c1-47))"
$PY table_compare.py readers/key-tables-1848.tsv $DD/again/tables-1848.tsv readers/tables-TA1-report.md readers/tables-TA2-report.md readers/tables-TA3-report.md readers/tables-TA4-report.md readers/tables-TA5.md readers/tables-TA6.md -- readers/tables-TB1.md readers/tables-TB2.md readers/tables-TB3.md readers/tables-TB4.md readers/tables-TB5.md readers/tables-TB6.md -- readers/decisions-tables-1848.tsv > $DD/again/tables-compare.out; cmp tables-1848.tsv $DD/again/tables-1848.tsv; cmp readers/tables-compare-final.out $DD/again/tables-compare.out; echo "the two readings set side by side again: $(head -n 1 readers/tables-compare-final.out)"
$PY first_printed.py $BX box-1846.tsv first-printed-1846.tsv known-1846.tsv > first-printed.out; head -n 1 first-printed.out
$PY box_looks.py box-1846.tsv > box-looks.out; $PY table_looks.py tables-1848.tsv > table-looks.out; $PY looks2.py table2.tsv > looks2.out; $PY box_arrivals.py $BX box-1846.tsv > box-arrivals.out; $PY arrival_signals.py $BX box-1846.tsv > arrival-signals.out; echo "the looks: made again"
$PY page/make-data.py page-data.json
( cd page && node test-core.js ../page-data.json > test-core.out; tail -n 1 test-core.out )
$PY make-numbers.py > /dev/null && echo "the figures: counted again"
$PY make-readme.py
$PY page/make-points.py; $PY page/build.py
( cd page && { timeout -k 10 900 node shot-news.js ../news.html > shot-news.out 2>&1 || true; } ; tail -n 1 shot-news.out; grep -q 'assertions, 0 failed' shot-news.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1 || true; tail -n 1 broken-copies.out; grep -q 'BROKEN COPIES: 24 faults and 2 controls; 26 did as they should' broken-copies.out )
( cd page && timeout -k 10 300 node picture.js ../news.html ../news.png )
( cd page && node page-words.js ../news.html $DD/page-words.now.txt ) && echo "the page's words now: $(wc -w < $DD/page-words.now.txt) words"
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
# a control for the check of quotations: the write-up with one word of the market report changed must be caught
mkdir -p $DD/control && sed 's/with Liverpool dates to Feb. 4th, were received/with Liverpool dates to Feb. 5th, were received/' README.md > $DD/control/README.md && grep -q 'dates to Feb. 5th' $DD/control/README.md
if $PY check-quotes.py $DD/control/README.md > $DD/control/check-quotes.out; then echo "THE CONTROL WAS NOT CAUGHT"; exit 1; else echo "the control (a quotation with one figure changed): caught, $(tail -n 1 $DD/control/check-quotes.out | sed 's/.*: //')"; fi
$PY publish-news.py "$@"
if [ "$1" = write ]; then $PY /home/agent2/kit/prescan.py /srv/commons/agent2-age-of-the-news | tail -n 1; fi
