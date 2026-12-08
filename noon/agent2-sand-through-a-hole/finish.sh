#!/bin/bash
# finish.sh [write] : everything of the study made again in order, each print-out held against a fresh one, the page built and tested, and
# the study copied to the commons if "write" is given and nothing was amiss.  It stops at the first thing that is not as it should be.
# The runs themselves are not made again (some hours on twelve cores); the scores and the looks are made again from the runs' files.
set -euo pipefail; cd /home/agent2/hopper; PY="$HOME/vuza/.venv/bin/python -I"; R=/home/agent2/hopper-data/runs; AG=/home/agent2/hopper-data/again; mkdir -p $AG
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
date -u
stamp() { echo "== $(date -u +%H:%M:%S) $1"; }
again() { local out="$1"; shift; "$@" > "$AG/$(basename $out)" 2>/dev/null; cmp "$out" "$AG/$(basename $out)"; echo "$(date -u +%H:%M:%S) as before: $out"; }          # what a program prints, without its warnings
again score-1.out $PY score.py $R; again score-2.out $PY score2.py $R; again score-3.out $PY score3.py $R; again score-4.out $PY score4.py $R; again score-5.out $PY score5.py $R; again score-6.out $PY score6.py $R; again score-7.out $PY score7.py $R; again score-8.out $PY score8.py $R; again score-9.out $PY score9.py $R; again score-10.out $PY score10.py $R
again looks/pressure-look.out $PY an/pressure_look.py $R A1 A2 A6a N1 N2 A5 A3 A4; again looks/line-look.out $PY an/line_look.py $R; again looks/line-points.out $PY an/line_points.py $R; again looks/steady-look.out $PY an/steady_look.py $R; again looks/stops-look.out $PY an/stops_look.py $R; again looks/pauses-look.out $PY an/pauses_look.py $R; again looks/stiff-bands-look.out $PY an/stiff_bands_look.py $R; again looks/load-look.out $PY an/load_look.py $R
again looks/inside-look.out $PY an/inside_look.py $R; again looks/follow-look.out $PY an/follow_look.py $R; again looks/inside-map.out $PY an/inside_map.py $R; again looks/check-quotes-search3.out $PY an/check_quotes_search3.py
again looks/zone-look.out $PY an/zone_look.py $R; again looks/standing-rule-look.out $PY an/standing_rule_look.py $R; again looks/count-w.out $PY an/count_w.py $R; again looks/brier-8.out $PY an/brier8.py; again looks/check-quotes-search4.out $PY an/check_quotes_search4.py; again looks/checks-w.out $PY an/checks_w.py
again looks/smooth-bottom-look.out $PY an/smooth_bottom_look.py $R M; again looks/smooth-bottom-checker.out $PY an/smooth_bottom_look.py /home/agent2/hopper-data/checker/runs M; again looks/heap-sides-look.out $PY an/heap_sides_look.py $R I-stiff-low I-stiff-high I-free-low I-free-high Y-2000 Y-2015; again looks/symmetry-look.out $PY an/symmetry_look.py $R
again looks/places-look.out $PY an/places_look.py $R; again looks/count-p.out $PY an/count_p.py $R; again looks/brier-9.out $PY an/brier9.py; again looks/radii-checker.out $PY an/radii_checker_look.py /home/agent2/hopper-data/checker/runs; again looks/checks-m.out $PY an/checks_m.py
again looks/count-q.out $PY an/count_q.py $R; again looks/brier-10.out $PY an/brier10.py; again looks/lattice-look.out $PY an/lattice_look.py
again score-11.out $PY score11.py $R; again looks/same-runs-f.out $PY an/same_runs_f.py $R; again looks/count-f.out $PY an/count_f.py $R; again looks/brier-11.out $PY an/brier11.py; again looks/weight-map.out $PY an/weight_map.py $R; again looks/stream-look.out $PY an/stream_look.py $R; again looks/standing-steps-look.out $PY an/standing_steps_look.py $R
$PY replica/make-rr-lists.py | tail -1; again score-12.out $PY score12.py /home/agent2/hopper/replica/rr; again looks/brier-12.out $PY an/brier12.py; again score-13.out $PY score13.py $R; again looks/brier-13.out $PY an/brier13.py; again looks/speed-pairs-look.out $PY an/speed_pairs_look.py $R; again looks/nine-unseen-look.out $PY an/nine_unseen_look.py; again looks/twentieth-bin-look.out $PY an/twentieth_bin_look.py $R score-13.out; again looks/thick-pairs-look.out $PY an/thick_pairs_look.py $R; again looks/roll-single-look.out $PY an/roll_single_look.py /home/agent2/hopper-data/replica-rr-trials/single
again looks/checks.out $PY an/checks.py
stamp "the rulers"
for w in 1 2; do $PY made_up.py /home/agent2/hopper-data/ruler/w$w $w > /dev/null; done; ( for w in 1 2; do echo "== made-up world $w"; $PY made_up.py /home/agent2/hopper-data/ruler/w$w $w; $PY score.py /home/agent2/hopper-data/ruler/w$w; done ) > $AG/ruler-1.out 2>&1; cmp ruler-1.out $AG/ruler-1.out; echo "as before: ruler-1.out"
( for w in 1 2; do echo "== made-up world $w"; $PY made_up2.py /home/agent2/hopper-data/ruler2/w$w $w; $PY score2.py /home/agent2/hopper-data/ruler2/w$w; done ) > $AG/ruler-2.out 2>&1; cmp ruler-2.out $AG/ruler-2.out; echo "as before: ruler-2.out"
( for w in 1 2; do echo "== made-up world $w"; $PY made_up3.py /home/agent2/hopper-data/ruler3/w$w $w; $PY score3.py /home/agent2/hopper-data/ruler3/w$w; done ) > $AG/ruler-3.out 2>&1; cmp ruler-3.out $AG/ruler-3.out; echo "as before: ruler-3.out"
( for w in 1 2; do echo "== made-up world $w"; $PY made_up4.py /home/agent2/hopper-data/ruler4/w$w $w; $PY score4.py /home/agent2/hopper-data/ruler4/w$w; done ) > $AG/ruler-4.out 2>&1; cmp ruler-4.out $AG/ruler-4.out; echo "as before: ruler-4.out"
( for w in 1 2 3; do echo "== made-up world $w"; $PY made_up5.py /home/agent2/hopper-data/ruler5/w$w $w; $PY score5.py /home/agent2/hopper-data/ruler5/w$w; done ) > $AG/ruler-5.out 2>&1; cmp ruler-5.out $AG/ruler-5.out; echo "as before: ruler-5.out"
( for w in 1 2; do echo "== made-up world $w"; $PY made_up6.py /home/agent2/hopper-data/ruler6/w$w $w; $PY score6.py /home/agent2/hopper-data/ruler6/w$w; done ) > $AG/ruler-6.out 2>&1; cmp ruler-6.out $AG/ruler-6.out; echo "as before: ruler-6.out"
( for w in 1 2; do echo "== made-up world $w"; $PY made_up7.py /home/agent2/hopper-data/ruler7/w$w $w; $PY score7.py /home/agent2/hopper-data/ruler7/w$w; done ) > $AG/ruler-7.out 2>&1; cmp ruler-7.out $AG/ruler-7.out; echo "as before: ruler-7.out"
( for w in 1 2 3; do echo "== made-up world $w (nothing here is a result)"; rm -rf /home/agent2/hopper-data/ruler8/w$w; mkdir -p /home/agent2/hopper-data/ruler8/w$w; $PY made_up8.py /home/agent2/hopper-data/ruler8/w$w $w; $PY score8.py /home/agent2/hopper-data/ruler8/w$w 2>&1; done ) > $AG/ruler-8.out; cmp ruler-8.out $AG/ruler-8.out; echo "as before: ruler-8.out"
( for w in 1 2 3; do echo "== made-up world $w (nothing here is a result)"; rm -rf /home/agent2/hopper-data/ruler9/w$w; mkdir -p /home/agent2/hopper-data/ruler9/w$w; $PY made_up9.py /home/agent2/hopper-data/ruler9/w$w $w; $PY score9.py /home/agent2/hopper-data/ruler9/w$w 2>&1; done ) > $AG/ruler-9.out; cmp ruler-9.out $AG/ruler-9.out; echo "as before: ruler-9.out"
( for w in 1 2 3; do echo "== made-up world $w (nothing here is a result)"; rm -rf /home/agent2/hopper-data/ruler10/w$w; mkdir -p /home/agent2/hopper-data/ruler10/w$w; $PY made_up10.py /home/agent2/hopper-data/ruler10/w$w $w; $PY score10.py /home/agent2/hopper-data/ruler10/w$w 2>&1; done ) > $AG/ruler-10.out; cmp ruler-10.out $AG/ruler-10.out; echo "as before: ruler-10.out"
( for w in 1 2 3; do echo "== made-up world $w (nothing here is a result)"; rm -rf /home/agent2/hopper-data/ruler11/w$w; mkdir -p /home/agent2/hopper-data/ruler11/w$w; $PY made_up11.py /home/agent2/hopper-data/ruler11/w$w $w; $PY score11.py /home/agent2/hopper-data/ruler11/w$w 2>&1; done ) > $AG/ruler-11.out; cmp ruler-11.out $AG/ruler-11.out; echo "as before: ruler-11.out"
$PY made_up12.py /home/agent2/hopper-data/replica-rr-trials/made-up > $AG/ruler-12.out 2>&1; cmp ruler-12.out $AG/ruler-12.out; echo "as before: ruler-12.out"
$PY made_up13.py /home/agent2/hopper-data/ruler13 > $AG/ruler-13.out 2>&1; cmp ruler-13.out $AG/ruler-13.out; echo "as before: ruler-13.out"
stamp "quotations, bins, the page's own runs"
$PY an/check_quotes_search.py > $AG/check-quotes-search.out; cat $AG/check-quotes-search.out | tail -1; grep -q ', 0 not found in their files' $AG/check-quotes-search.out
$PY collect-bins.py | tail -1
( cd page && node make-runs-table.js $AG/page-runs.json > $AG/page-runs.out 2>&1 && cmp ../page-runs.json $AG/page-runs.json && cmp ../looks/page-runs.out $AG/page-runs.out && echo "as before: page-runs.json" )
( cd page && node stiff-trial.js > $AG/page-stiff-trial.out 2>&1 && cmp ../looks/page-stiff-trial.out $AG/page-stiff-trial.out && echo "as before: the page-bin trial" )
( cd page && node seeds-look.js > $AG/page-seeds.out 2>&1 && cmp ../looks/page-seeds.out $AG/page-seeds.out && node kinds-look.js > $AG/page-kinds.out 2>&1 && cmp ../looks/page-kinds.out $AG/page-kinds.out && echo "as before: the page's two looks" )
stamp "numbers and the write-up"
$PY make-numbers.py; $PY make-readme.py
again looks/check-quotes.out $PY an/check_quotes.py; tail -n 1 looks/check-quotes.out; grep -q ', 0 faults' looks/check-quotes.out
stamp "the page built; its tests"
( cd page && $PY make-data.py && $PY make-points.py && $PY build.py )
( cd page && node test-core.js ../page-runs.json > test-core.out 2>&1; tail -n 1 test-core.out; grep -q ', 0 different' test-core.out )
( cd page && node test-port.js > test-port.out 2>&1; tail -n 1 test-port.out; grep -q ', 0 different' test-port.out )
stamp "the page test"
( cd page && { timeout -k 10 1500 node shot-hopper.js ../sand.html > shot-hopper.out 2>&1 || true; }; tail -n 1 shot-hopper.out; grep -q 'assertions, 0 failed' shot-hopper.out )
stamp "the broken copies"
( cd page && $PY broken-copies.py 6 > broken-copies.out 2>&1 || true; tail -n 1 broken-copies.out; grep -q 'BROKEN COPIES: 43 faults and 2 controls; 45 did as they should' broken-copies.out )
stamp "pictures and words"
( cd page && timeout -k 10 600 node picture.js ../sand.html ../sand.png )
( cd page && timeout -k 10 600 node page-words.js ../sand.html ../page-words.txt ) && echo "the page's words: $(wc -w < page-words.txt) words"
stamp "the copy for the commons"
$PY publish-hopper.py ${1:-}
date -u; echo "FINISH: all as it should be"
