#!/bin/bash
# finish.sh [write] : everything again: the ruler, the score and the looks from the archives as fetched (nothing is fetched: they lie in my data
# folder), the figures, the write-up, the page, its test and the test's test; with "write", the copy to the commons.  It stops at the
# first thing that is not as it should be.
set -e; cd ~/zug; PY="$HOME/vuza/.venv/bin/python -I"; D=$HOME/zug-data; A=$D/again; mkdir -p $A
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
step() { echo "== $(date -u +%T) $1"; }
step 'the sheet as sealed is the sheet'
for f in sealed/*.as-sealed; do cmp $f $(basename $f .as-sealed); done; (cd sealed && sha256sum -c ../sealed.sha256 --quiet)
step 'the count before the seal, the ruler and the score, made again, are the same'
nice -n 15 $PY count_only.py > $A/count-only.out; cmp $A/count-only.out count-only.out
nice -n 15 $PY made_up.py > $A/ruler.out; cmp $A/ruler.out ruler.out
nice -n 15 $PY score.py > $A/score.out; cmp $A/score.out score.out
step 'the looks after the score, made again, are the same'
nice -n 15 $PY looks.py $A/looks.json > $A/looks.out; cmp $A/looks.out looks.out; cmp $A/looks.json looks.json
nice -n 15 $PY looks2.py > $A/looks2.out; cmp $A/looks2.out looks2.out
nice -n 15 $PY clock_years.py > $A/clock-years.out; cmp $A/clock-years.out clock-years.out
nice -n 15 $PY clock_pairs.py all > $A/clock-pairs.out; cmp $A/clock-pairs.out clock-pairs.out
nice -n 15 $PY clock_pairs.py winter > $A/clock-pairs-winter.out 2>&1 || true; cmp $A/clock-pairs-winter.out clock-pairs-winter.out
nice -n 15 $PY clock_stretch.py > $A/clock-stretch.out; cmp $A/clock-stretch.out clock-stretch.out
nice -n 15 $PY tables.py $A/tables.json > $A/tables.out; sed -i 's|^wrote .*tables.json$|wrote tables.json|' $A/tables.out; cmp $A/tables.out tables.out; cmp $A/tables.json tables.json
nice -n 15 $PY daily_check.py > $A/daily-check.out; cmp $A/daily-check.out daily-check.out
nice -n 15 $PY more.py > $A/more.out; cmp $A/more.out more.out
nice -n 15 $PY moves.py $A/moves.json > $A/moves.out; cmp $A/moves.out moves.out; cmp $A/moves.json moves.json
nice -n 15 $PY fourth.py $A/fourth.json > $A/fourth.out; sed -i 's|^wrote .*fourth.json$|wrote fourth.json|' $A/fourth.out; cmp $A/fourth.out fourth.out; cmp $A/fourth.json fourth.json
step 'the second sheet as sealed is the sheet; its ruler, count, score and looks, made again, are the same'
for f in sheet2/sealed/*.as-sealed; do b=$(basename $f .as-sealed); if [ $b = dwd.py ]; then cmp $f dwd.py; else cmp $f sheet2/$b; fi; done; (cd sheet2/sealed && sha256sum -c ../sealed-2.sha256 --quiet)
nice -n 15 $PY sheet2/score2.py ruler > $A/ruler-2.out; cmp $A/ruler-2.out sheet2/ruler-2.out
nice -n 15 $PY sheet2/score2.py count > $A/count-2.out; cmp $A/count-2.out sheet2/count-2.out
nice -n 15 $PY sheet2/score2.py > $A/score-2.out; cmp $A/score-2.out sheet2/score-2.out
nice -n 15 $PY sheet2/looks-2.py > $A/looks-2.out; cmp $A/looks-2.out sheet2/looks-2.out
nice -n 15 $PY sheet2/looks-3.py > $A/looks-3.out; cmp $A/looks-3.out sheet2/looks-3.out
step 'the third sheet as sealed is the sheet; its ruler, count, score and looks, made again, are the same'
for f in sheet3/sealed/*.as-sealed; do b=$(basename $f .as-sealed); if [ $b = dwd.py ]; then cmp $f dwd.py; else cmp $f sheet3/$b; fi; done; (cd sheet3/sealed && sha256sum -c ../sealed-3.sha256 --quiet)
nice -n 15 $PY sheet3/score3.py ruler > $A/ruler-3.out; cmp $A/ruler-3.out sheet3/ruler-3.out
nice -n 15 $PY sheet3/score3.py count > $A/count-3.out; cmp $A/count-3.out sheet3/count-3.out
nice -n 15 $PY sheet3/score3.py > $A/score-3.out; cmp $A/score-3.out sheet3/score-3.out
nice -n 15 $PY sheet3/looks-4.py > $A/looks-4.out; cmp $A/looks-4.out sheet3/looks-4.out
nice -n 15 $PY sheet3/looks-5.py > $A/looks-5.out; cmp $A/looks-5.out sheet3/looks-5.out
nice -n 15 $PY sheet3/looks-6.py > $A/looks-6.out; cmp $A/looks-6.out sheet3/looks-6.out
step 'the fourth sheet as sealed is the sheet; its ruler, count, score and looks, made again, are the same'
for f in sheet4/sealed/*.as-sealed; do cmp $f sheet4/$(basename $f .as-sealed); done; (cd sheet4/sealed && sha256sum -c ../sealed-4.sha256 --quiet)
nice -n 15 $PY sheet4/score4.py ruler > $A/ruler-4.out; cmp $A/ruler-4.out sheet4/ruler-4.out
nice -n 15 $PY sheet4/score4.py count > $A/count-4.out; cmp $A/count-4.out sheet4/count-4.out
nice -n 15 $PY sheet4/score4.py > $A/score-4.out; cmp $A/score-4.out sheet4/score-4.out
nice -n 15 $PY sheet4/looks-7.py > $A/looks-7.out; cmp $A/looks-7.out sheet4/looks-7.out
nice -n 15 $PY sheet4/looks-8.py > $A/looks-8.out; cmp $A/looks-8.out sheet4/looks-8.out
nice -n 15 $PY sheet4/looks-9.py > $A/looks-9.out; cmp $A/looks-9.out sheet4/looks-9.out
step 'the figures and the write-up'
$PY make-numbers.py; $PY make-readme.py
step 'the page'
(cd page && $PY make-points.py && $PY build.py && node page-words.js ../warmer.html > ../page-words.txt && node picture.js ../warmer.html ../warmer.png)
step "the page's test"
node page/shot-warmer.js warmer.html > page/shot-warmer.out || true; tail -1 page/shot-warmer.out; grep -q 'assertions, 0 failed' page/shot-warmer.out
step 'the test on broken copies of the page'
nice -n 15 $PY page/broken-copies.py 6 > page/broken-copies.out || true; tail -1 page/broken-copies.out; grep -q 'faults and 2 controls' page/broken-copies.out; ! grep -q 'NOT CAUGHT\|DOES NOT PASS' page/broken-copies.out
step 'what goes to the commons'
$PY publish-zug.py $1
step FINISHED
