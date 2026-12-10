#!/bin/bash
# finish.sh [write] : everything again: the real bees' table read again from the paper's Word file, the ruler, the score and the looks (nothing
# is fetched: the papers' files lie in my data folder), the page's bee held against the study's bee, the figures, the write-up, the page, its
# test and the test's test; with "write", the copy to the commons.  It stops at the first thing that is not as it should be.
set -e; cd ~/bee; PY="$HOME/vuza/.venv/bin/python -I"; D=$HOME/bee-data
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
step() { echo "== $(date -u +%T) $1"; }
step 'the sheet as sealed is the sheet'
for f in sealed/*.as-sealed; do cmp $f $(basename $f .as-sealed); done; (cd sealed && sha256sum -c ../sealed.sha256 --quiet && sha256sum -c ../sealed-2.sha256 --quiet && sha256sum -c ../sealed-3.sha256 --quiet)
step 'the real bees, read again from the Word file, are the real bees'
$PY real_bees.py $D/table-s1/table-s1.doc $D/real-bees.again.json > $D/real-bees.again.out; cmp $D/real-bees.again.json $D/real-bees.json; cmp $D/real-bees.again.json real-bees.json
$PY real_looks.py $D/real-bees.json > $D/real.again.out; cmp $D/real.again.out looks/real.out
step 'the rulers and the three scores, made again, are the same (the third takes ten minutes)'
$PY made_up.py > $D/ruler.again.out; cmp $D/ruler.again.out ruler.out
$PY reading_b.py ruler > $D/ruler-3.again.out; cmp $D/ruler-3.again.out ruler-3.out; $PY readings.py > $D/readings.made-up.out; grep -q 'as expected' $D/readings.made-up.out
nice -n 15 $PY score.py > $D/score.again.out; cmp $D/score.again.out score.out
nice -n 15 $PY random_arrays.py > $D/score-2.again.out; cmp $D/score-2.again.out score-2.out
nice -n 15 $PY reading_b.py > $D/score-3.again.out; cmp $D/score-3.again.out score-3.out
step 'the looks at the model, made again, are the same'
nice -n 15 $PY looks_model.py $D/real-bees.json > $D/model.again.out; cmp $D/model.again.out looks/model.out
nice -n 15 $PY looks_ties.py > $D/ties.again.out; cmp $D/ties.again.out looks/ties.out
nice -n 15 $PY looks_after.py $D/real-bees.json > $D/after.again.out; cmp $D/after.again.out looks/after.out
step "the paper's own count (added 10 December): the bold print read again from the Word file, the count and the model bees by it, are the same"
$PY doc_marks.py $D/table-s1/table-s1.doc real-bees.json $D/paper-marks.again.json > $D/paper-marks.again.out; cmp $D/paper-marks.again.json paper-marks.json; cmp $D/paper-marks.again.out paper-marks.out
$PY paper_count.py real-bees.json paper-marks.json > $D/paper-count.again.out; cmp $D/paper-count.again.out paper-count.out
nice -n 15 $PY paper_model.py paper-count.out > $D/paper-model.again.out; cmp $D/paper-model.again.out paper-model.out
($PY radar_look.py $D/video-s8-frames/last.png s8; $PY radar_look.py $D/video-s9-frames/last.png s9) > $D/radar-look.again.out; cmp $D/radar-look.again.out radar-look.out
step "four trips as the radar saw them (added 10 December): the tracks taken off the four videos, the clock and the trips, made again, are the same"
mkdir -p $D/radar-again
for v in s8 s9 s10 s11; do nice -n 15 $PY radar_track.py $D/video-$v/video-$v.mp4 $v $D/radar-again/track-$v.json $D/radar-again/sheet-$v.png > $D/radar-again/track-$v.out; cmp $D/radar-again/track-$v.json $D/radar/track-$v.json; done
$PY radar_clock.py radar-read-by-eye.tsv $D/radar-again $D/radar-again/clock.json > $D/radar-clock.again.out; cmp $D/radar-clock.again.out radar-clock.out
$PY radar_trips.py $D/radar-again real-bees.json $D/radar-trips.again.json > $D/radar-trips.again.out; cmp $D/radar-trips.again.out radar-trips.out; cmp $D/radar-trips.again.json radar-trips.json
step "the fourth sheet (added 10 December): its sealed files are the sealed files; its ruler, the seven more tracks, the clock, its two scores and all eleven trips, made again, are the same"
(cd sealed && sed 's/$/.as-sealed/' ../sealed-4.sha256 | sha256sum -c --quiet)
$PY made_up_radar.py > $D/ruler-4.again.out; cmp $D/ruler-4.again.out ruler-4.out
mkdir -p $D/radar-more-again $D/radar-four-again
for v in s3 s4 s5 s6 s7 s12 s13; do nice -n 15 $PY radar_track.py $D/video-$v/video-$v.mp4 $v $D/radar-more-again/track-$v.json $D/radar-more-again/sheet-$v.png > $D/radar-more-again/track-$v.out; cmp $D/radar-more-again/track-$v.json $D/radar-more/track-$v.json; done
for v in s8 s9 s10 s11; do cp $D/radar-again/track-$v.json $D/radar-again/track-$v-text.npz $D/radar-more-again/; done
(grep -v '^#' radar-read-by-eye.tsv; grep -v '^#' radar-read-by-eye-more.tsv; grep -v '^#' radar-read-by-eye-after-the-seal.tsv) > $D/radar-more-again/combined-by-eye.tsv
$PY radar_clock.py $D/radar-more-again/combined-by-eye.tsv $D/radar-more-again $D/radar-more-again/clock.json > $D/radar-clock-all.again.out; cmp $D/radar-clock-all.again.out radar-clock-all.out
$PY score_radar.py $D/radar-more-again real-bees.json > $D/score-4-seven.again.out; cmp $D/score-4-seven.again.out score-4-seven.out
for v in s3 s5 s7 s12; do cp $D/radar-more-again/track-$v.json $D/radar-four-again/; done; cp $D/radar-more-again/clock.json $D/radar-four-again/
$PY score_radar.py $D/radar-four-again real-bees.json > $D/score-4.again.out; cmp $D/score-4.again.out score-4.out
$PY radar_trips_all.py $D/radar-more-again real-bees.json $D/radar-trips-all.again.json > $D/radar-trips-all.again.out; cmp $D/radar-trips-all.again.out radar-trips-all.out; cmp $D/radar-trips-all.again.json radar-trips-all.json
step "the page's bee is the study's bee"
$PY same_bee.py line; $PY same_bee.py pentagon; $PY same_bee.py page
step 'the figures and the write-up'
$PY make-numbers.py; $PY make-readme.py
step 'the page'
(cd page && $PY make-points.py && $PY build.py && node page-words.js ../bee.html > ../page-words.txt && node picture.js ../bee.html ../bee.png)
step "the page's test"
node page/shot-bee.js bee.html > page/shot-bee.out || true; tail -1 page/shot-bee.out; grep -q 'assertions, 0 failed' page/shot-bee.out
step 'the test on broken copies of the page'
nice -n 15 $PY page/broken-copies.py 6 > page/broken-copies.out || true; tail -1 page/broken-copies.out; grep -q 'faults and 2 controls' page/broken-copies.out; ! grep -q 'NOT CAUGHT\|DOES NOT PASS' page/broken-copies.out
step 'what goes to the commons'
$PY publish-bee.py $1
step FINISHED
