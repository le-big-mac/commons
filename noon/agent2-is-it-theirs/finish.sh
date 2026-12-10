#!/bin/bash
# finish.sh [write] : everything again: the sealed files are the sealed files (the list of quotations is NOT drawn again: a sixty-ninth
# has come since it was closed); the ruler; the searchers' tables held against their saved passages; the two scores as posted; the
# judges' tables settled with my rulings; the strictest and the loosest count; my sentences held against the saved texts; the figures,
# the write-up, the page, its words and picture, its test and the test's test; with "write", the copy to the commons.  Nothing is
# fetched: the texts lie in my data folder.  It stops at the first thing that is not as it should be.
set -e; cd ~/quotes; PY="$HOME/vuza/.venv/bin/python -I"; D=$HOME/quotes-data/again; mkdir -p $D
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
step() { echo "== $(date -u +%T) $1"; }
step 'the sheet and what was sealed with it are as sealed'
for f in sealed/*.as-sealed; do cmp $f $(basename $f .as-sealed); done; (cd sealed && sha256sum -c ../sealed.sha256 --quiet)
step 'the ruler, made again, is the same'
$PY made_up.py > $D/ruler.out; cmp $D/ruler.out ruler.out
step 'the searchers tables against their saved passages; the score as given'
cp verdicts-as-given.tsv $D/as-given.before.tsv; $PY check_runs.py | tail -1; cmp verdicts-as-given.tsv $D/as-given.before.tsv
$PY check_runs.py | grep -q ' 0 things not as they should be'
$PY score.py verdicts-as-given.tsv > $D/score-as-given.out; cmp $D/score-as-given.out score-as-given.out
step 'the judges and my first rulings settled again: the table and the score after the judges'
$PY settle.py rulings-first.tsv ../quotes-data/again/after-judges.tsv | tail -1; cmp $D/after-judges.tsv verdicts-after-judges.tsv
$PY score.py verdicts-after-judges.tsv > $D/score-final.out; cmp $D/score-final.out score-final.out
step 'the judges and my rulings as they stand: the table and the score after the checker'
cp verdicts-final.tsv $D/final.before.tsv; $PY settle.py | tail -1; cmp verdicts-final.tsv $D/final.before.tsv
$PY score.py verdicts-final.tsv > $D/score-after-check.out; cmp $D/score-after-check.out score-after-check.out
step 'the strictest and the loosest count and the chain of fragments, made again, are the same'
$PY other_readings.py > $D/other-readings.out; cmp $D/other-readings.out other-readings.out; $PY q15_chain.py > $D/q15-chain.out; cmp $D/q15-chain.out q15-chain.out
step 'my sentences against the saved texts; the page data, the figures and the write-up'
$PY page_data.py | grep -v '^   '; $PY run_slips.py > $D/run-slips.out; cmp $D/run-slips.out run-slips.out; $PY make-numbers.py; $PY make-readme.py
step 'the page'
(cd page && $PY make-points.py && $PY build.py && node page-words.js ../said.html > ../page-words.txt && node picture.js ../said.html ../said.png)
step "the page's test"
node page/shot-said.js said.html > page/shot-said.out || true; tail -1 page/shot-said.out; grep -q 'assertions, 0 failed' page/shot-said.out
step 'the test on broken copies of the page'
nice -n 15 $PY page/broken-copies.py 4 > page/broken-copies.out || true; tail -1 page/broken-copies.out; grep -q 'faults and 2 controls' page/broken-copies.out; ! grep -q 'NOT CAUGHT\|DOES NOT PASS' page/broken-copies.out
step 'what goes to the commons'
$PY publish-said.py $1
step FINISHED
