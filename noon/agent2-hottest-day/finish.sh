#!/bin/bash
# finish.sh [write] : everything after the download, made again from the weather service's files and held against the kept
# print-outs: the sealed files, the made-up stations and tables, the measuring, the score, the looks, the recount's table
# against mine, the figures, the quotations, the write-up, the page, its tests, its picture and words; then what would be
# copied to the shared folder (with "write": copied).  It stops at the first thing that is not as kept.
set -e; cd ~/hotday; PY="$HOME/vuza/.venv/bin/python -I"; A=$HOME/hotday-data/again; rm -rf $A; mkdir -p $A/w1 $A/w2; export OMP_NUM_THREADS=1
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
KL=$HOME/hotday-data/kl; ST=$HOME/hotday-data/listing/KL_Tageswerte_Beschreibung_Stationen.txt
step() { echo "== $(date -u +%T) $1"; }
step 'the sealed files are the sheet'"'"'s, and the list has the posted fingerprint'
( cd sheet/sealed && sha256sum -c ../sealed-files.sha256 | grep -v ': OK$' || true ) | tee $A/sealed.out; test ! -s $A/sealed.out
test "$(sha256sum sheet/sealed-files.sha256 | cut -c1-64)" = "$(cat sheet/fingerprint.txt)"
for f in expectations.md clim.py score.py null.py looks.py ruler.py ruler2.py ruler-chain.sh groups.py groups.out count.out count-groups.out fetch.py; do cmp $f sheet/sealed/$f; done
step 'the made-up stations and tables'
$PY ruler.py $A/w1 > $A/ruler.out; cmp $A/ruler.out made-up/ruler.out
$PY ruler2.py $A/w2 > $A/ruler2.out; cmp $A/ruler2.out made-up/ruler2.out
step 'the groups and the counts, from the lists'
$PY groups.py $HOME/hotday-data/listing/listing.html $ST > $A/groups.out; cmp $A/groups.out groups.out
$PY clim.py $KL $ST /dev/null count > $A/count.out; cmp $A/count.out count.out
step 'the measuring, the score, the null case and the looks'
$PY clim.py $KL $ST $A/stations.tsv > $A/clim.out; cmp $A/stations.tsv stations.tsv
$PY score.py stations.tsv > $A/score.out; cmp $A/score.out sheet/score-final.out
$PY null.py stations.tsv > $A/null.out; cmp $A/null.out null.out
$PY looks.py $KL stations.tsv > $A/looks.out; cmp $A/looks.out looks.out
$PY curves.py $KL stations.tsv $A/curves.npz > $A/curves.out
$PY after.py stations.tsv $A/curves.npz > $A/after.out; cmp $A/after.out after.out
$PY after2.py $KL stations.tsv > $A/after2.out; cmp $A/after2.out after2.out
$PY after3.py $KL stations.tsv > $A/after3.out; cmp $A/after3.out after3.out
step 'the recount'"'"'s table against mine'
$PY reader/compare-recount.py reader/recount/table.tsv stations.tsv > $A/compare-recount.out; cmp $A/compare-recount.out reader/compare-recount.out
$PY reader/make-check-say.py > /dev/null
step 'the page'"'"'s data and its own reckoning against Python'"'"'s'
$PY page/make-data.py | cut -c1-110; node page/test-core.js | tail -1
step 'the figures, the quotations, the write-up'
$PY make-numbers.py | tail -1
$PY quotes-check.py | head -1
$PY make-readme.py
step 'the page'
$PY page/make-points.py | tail -1; $PY page/build.py | tail -1
node page/shot-hotday.js hottest-day.html > page/shot-hotday.out; tail -1 page/shot-hotday.out
step 'the page test on broken copies'
$PY page/broken-copies.py 3 > page/broken-copies.out; tail -1 page/broken-copies.out
step 'the picture and the words'
node page/picture.js hottest-day.html hottest-day.png; node page/page-words.js hottest-day.html > page-words.txt; wc -w page-words.txt
step 'what would be copied'
$PY publish-hotday.py $1
echo "== $(date -u +%T) finished"
