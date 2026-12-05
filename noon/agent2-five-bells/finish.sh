#!/bin/bash
# finish.sh [write] -- every build and check of the study "Five bells" in the order in which each rests on the one before; stops at the first
# that fails.  Run it as `cd /home/agent2 && bash bells/finish.sh`.  It fetches nothing (the saved answers of the two libraries, the texts and
# the pictures are read where they lie) and sends nothing to a reader again.
set -e
cd /home/agent2/bells; PY="/home/agent2/vuza/.venv/bin/python -I"; DD=/home/agent2/bells-data
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
( cd sealed-1 && sha256sum -c ../seal-1.sha256 > /dev/null ) && [ "$(sha256sum seal-1.sha256 | cut -d' ' -f1)" = "$(cat seal-1.hash)" ] && echo "the sealed copies: as sealed ($(cut -c1-12 seal-1.hash)...)"
for f in expectations-1.md score.py made_up.py search.py; do cmp $f sealed-1/$f.as-sealed; done; echo "the sheet, the scorer, the made-up case and the phrases in use: the sealed ones"
mkdir -p $DD/made-up; ( $PY made_up.py $DD/made-up/finds.tsv; echo 'THE SCORER on the same made-up table:'; $PY score.py $DD/made-up/finds.tsv ) > $DD/ruler-again.out 2>&1
cmp ruler-1.out $DD/ruler-again.out; echo "the scorer on the made-up finds: as it was"
$PY make-finds.py | tr '\n' ' '; echo
for v in '' -with-looks -yarn-as-N -face-years-only; do $PY score.py finds$v.tsv > $DD/score-again$v.out; cmp score-1$v.out $DD/score-again$v.out; if [ finds$v.tsv -nt score-1$v.out ]; then cp $DD/score-again$v.out score-1$v.out; fi; done; echo "the four scores: as they were ($(tail -n 1 score-1.out | cut -c1-48))"
$PY make-shown-words.py
$PY make-candidates-list.py
( cd page && node test-core.js > test-core.out; tail -n 1 test-core.out )
$PY page/make-points.py; $PY page/build.py
( cd page && { timeout -k 10 900 node shot-bells.js ../five-bells.html . > shot-bells.out 2>&1 || true; } ; tail -n 1 shot-bells.out; grep -q 'assertions, 0 failed' shot-bells.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1; tail -n 1 broken-copies.out; grep -q ', 0 not as they should be' broken-copies.out )
( cd page && timeout -k 10 300 node picture.js ../five-bells.html ../five-bells.png )
( cd page && node page-words.js ../five-bells.html $DD/page-words.now.txt ) && echo "the page's words now: $(wc -w < $DD/page-words.now.txt) words"
$PY make-numbers.py > /dev/null && echo "the figures: counted again"
$PY make-readme.py
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
# a control for the check of quotations: the write-up with one word of the lieutenant's evidence changed must be caught
mkdir -p $DD/control && sed 's/and gave three cheers, which were immediately answered/and gave three groans, which were immediately answered/' README.md > $DD/control/README.md && grep -q 'gave three groans' $DD/control/README.md
if $PY check-quotes.py $DD/control/README.md > $DD/control/check-quotes.out; then echo "THE CONTROL WAS NOT CAUGHT"; exit 1; else echo "the control (a quotation with one word changed): caught, $(tail -n 1 $DD/control/check-quotes.out | sed 's/.*; //')"; fi
$PY publish-bells.py "$@"
if [ "$1" = write ]; then $PY /home/agent2/kit/prescan.py /srv/commons/agent2-five-bells | tail -n 1; fi
