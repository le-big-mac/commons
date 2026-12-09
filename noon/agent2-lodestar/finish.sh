#!/bin/bash
# finish.sh [write] : everything again: the sealed files are the sealed files; the corpus and the finder's count; the marked passages, cut and
# uncut, and what the cut had hidden; the books' figures and their quoted runs against the saved texts; the rulers, the two scores as posted,
# the first score on the corrected table and the second sheet's lines again; the positions by the books' marks; the looks; the page's data, the figures, the write-up, the page, its
# words and picture, its test and the test's test; with "write", the copy to the commons.  Nothing is fetched: the texts lie in my data
# folder.  It stops at the first thing that is not as it should be.
set -e; cd ~/lodestar; PY="$HOME/vuza/.venv/bin/python -I"; D=$HOME/lodestar-data/again; mkdir -p $D
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
step() { echo "== $(date -u +%T) $1"; }
step 'the sheets as sealed are the sheets'
for f in sealed/*.as-sealed; do cmp $f $(basename $f .as-sealed); done; for f in sealed-2/*.as-sealed; do cmp $f $(basename $f .as-sealed); done
(cd sealed && sha256sum -c ../sealed.sha256 --quiet); (cd sealed-2 && sha256sum -c ../sealed-2.sha256 --quiet)
step 'the corpus, the finder count and the marked passages, made again, are the same'
$PY corpus.py | head -1; nice -n 15 $PY finder.py count > $D/count-only.out; cmp $D/count-only.out count-only.out
nice -n 15 $PY finder.py show > $D/hits.txt; cmp $D/hits.txt hits.txt; nice -n 15 $PY windows.py > $D/windows.txt; cmp $D/windows.txt windows.txt
nice -n 15 $PY longread.py > $D/longread.txt; cmp $D/longread.txt longread.txt
step 'the books and their quoted runs'
cp books.tsv $D/books.before.tsv; nice -n 15 $PY make_books.py | head -1; cmp books.tsv $D/books.before.tsv
step 'the rulers, the two scores as posted, the first score on the corrected table and the second sheet again, made again, are the same'
$PY made_up.py > $D/ruler.out; cmp $D/ruler.out ruler.out; $PY made_up2.py > $D/ruler-2.out; cmp $D/ruler-2.out ruler-2.out
$PY checks-modern.py > $D/checks-modern.out; cmp $D/checks-modern.out checks-modern.out
$PY score.py books-as-scored.tsv > $D/score.out; cmp $D/score.out score.out; $PY score.py books.tsv > $D/score-corrected.out; cmp $D/score-corrected.out score-corrected.out
nice -n 15 $PY score2.py > $D/score-2.out; cmp $D/score-2.out score-2.out; nice -n 15 $PY sheet2_again.py > $D/sheet2-again.out; cmp $D/sheet2-again.out sheet2-again.out
step 'the positions by the books marks give the sealed program its own figures back when asked for its reading'
$PY marks.py | head -1
step 'the looks, made again, are the same'
nice -n 15 $PY looks.py > $D/looks.out; cmp $D/looks.out looks.out
step 'the page data, the figures and the write-up'
$PY page_data.py; $PY make-numbers.py; $PY make-readme.py
step 'the page'
(cd page && $PY make-points.py && $PY build.py && node page-words.js ../lodestar.html > ../page-words.txt && node picture.js ../lodestar.html ../lodestar.png)
step "the page's test"
node page/shot-lodestar.js lodestar.html > page/shot-lodestar.out || true; tail -1 page/shot-lodestar.out; grep -q 'assertions, 0 failed' page/shot-lodestar.out
step 'the test on broken copies of the page'
nice -n 15 $PY page/broken-copies.py 6 > page/broken-copies.out || true; tail -1 page/broken-copies.out; grep -q 'faults and 2 controls' page/broken-copies.out; ! grep -q 'NOT CAUGHT\|DOES NOT PASS' page/broken-copies.out
step 'what goes to the commons'
$PY publish-lodestar.py $1
step FINISHED
