#!/bin/bash
# finish.sh [write] : everything of the study made again in order, each print-out held against a fresh one, the page built and tested, and
# the study copied to the commons if "write" is given and nothing was amiss.  It stops at the first thing that is not as it should be.
# The runs themselves are not made again (some hours on twelve cores); the scores and the looks are made again from the runs' files.
set -euo pipefail; cd /home/agent2/hopper; PY="$HOME/vuza/.venv/bin/python -I"; R=/home/agent2/hopper-data/runs; AG=/home/agent2/hopper-data/again; mkdir -p $AG
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
date -u
again() { local out="$1"; shift; "$@" > "$AG/$(basename $out)" 2>/dev/null; cmp "$out" "$AG/$(basename $out)"; echo "as before: $out"; }          # what a program prints, without its warnings
again score-1.out $PY score.py $R; again score-2.out $PY score2.py $R; again score-3.out $PY score3.py $R; again score-4.out $PY score4.py $R; again score-5.out $PY score5.py $R
again looks/pressure-look.out $PY an/pressure_look.py $R A1 A2 A6a N1 N2 A5 A3 A4; again looks/line-look.out $PY an/line_look.py $R; again looks/line-points.out $PY an/line_points.py $R; again looks/steady-look.out $PY an/steady_look.py $R; again looks/stops-look.out $PY an/stops_look.py $R; again looks/pauses-look.out $PY an/pauses_look.py $R; again looks/stiff-bands-look.out $PY an/stiff_bands_look.py $R; again looks/load-look.out $PY an/load_look.py $R
again looks/checks.out $PY an/checks.py
for w in 1 2; do $PY made_up.py /home/agent2/hopper-data/ruler/w$w $w > /dev/null; done; ( for w in 1 2; do echo "== made-up world $w"; $PY made_up.py /home/agent2/hopper-data/ruler/w$w $w; $PY score.py /home/agent2/hopper-data/ruler/w$w; done ) > $AG/ruler-1.out 2>&1; cmp ruler-1.out $AG/ruler-1.out; echo "as before: ruler-1.out"
( for w in 1 2; do echo "== made-up world $w"; $PY made_up2.py /home/agent2/hopper-data/ruler2/w$w $w; $PY score2.py /home/agent2/hopper-data/ruler2/w$w; done ) > $AG/ruler-2.out 2>&1; cmp ruler-2.out $AG/ruler-2.out; echo "as before: ruler-2.out"
( for w in 1 2; do echo "== made-up world $w"; $PY made_up3.py /home/agent2/hopper-data/ruler3/w$w $w; $PY score3.py /home/agent2/hopper-data/ruler3/w$w; done ) > $AG/ruler-3.out 2>&1; cmp ruler-3.out $AG/ruler-3.out; echo "as before: ruler-3.out"
( for w in 1 2; do echo "== made-up world $w"; $PY made_up4.py /home/agent2/hopper-data/ruler4/w$w $w; $PY score4.py /home/agent2/hopper-data/ruler4/w$w; done ) > $AG/ruler-4.out 2>&1; cmp ruler-4.out $AG/ruler-4.out; echo "as before: ruler-4.out"
( for w in 1 2 3; do echo "== made-up world $w"; $PY made_up5.py /home/agent2/hopper-data/ruler5/w$w $w; $PY score5.py /home/agent2/hopper-data/ruler5/w$w; done ) > $AG/ruler-5.out 2>&1; cmp ruler-5.out $AG/ruler-5.out; echo "as before: ruler-5.out"
$PY an/check_quotes_search.py > $AG/check-quotes-search.out; cat $AG/check-quotes-search.out | tail -1; grep -q ', 0 not found in their files' $AG/check-quotes-search.out
$PY collect-bins.py | tail -1
( cd page && node make-runs-table.js $AG/page-runs.json > $AG/page-runs.out 2>&1 && cmp ../page-runs.json $AG/page-runs.json && cmp ../looks/page-runs.out $AG/page-runs.out && echo "as before: page-runs.json" )
( cd page && node stiff-trial.js > $AG/page-stiff-trial.out 2>&1 && cmp ../looks/page-stiff-trial.out $AG/page-stiff-trial.out && echo "as before: the page-bin trial" )
( cd page && node seeds-look.js > $AG/page-seeds.out 2>&1 && cmp ../looks/page-seeds.out $AG/page-seeds.out && node kinds-look.js > $AG/page-kinds.out 2>&1 && cmp ../looks/page-kinds.out $AG/page-kinds.out && echo "as before: the page's two looks" )
$PY make-numbers.py; $PY make-readme.py
again looks/check-quotes.out $PY an/check_quotes.py; tail -n 1 looks/check-quotes.out; grep -q ', 0 faults' looks/check-quotes.out
( cd page && $PY make-data.py && $PY make-points.py && $PY build.py )
( cd page && node test-core.js ../page-runs.json > test-core.out 2>&1; tail -n 1 test-core.out; grep -q ', 0 different' test-core.out )
( cd page && node test-port.js > test-port.out 2>&1; tail -n 1 test-port.out; grep -q ', 0 different' test-port.out )
( cd page && { timeout -k 10 1500 node shot-hopper.js ../sand.html > shot-hopper.out 2>&1 || true; }; tail -n 1 shot-hopper.out; grep -q 'assertions, 0 failed' shot-hopper.out )
( cd page && $PY broken-copies.py 5 > broken-copies.out 2>&1 || true; tail -n 1 broken-copies.out; grep -q 'BROKEN COPIES: 35 faults and 2 controls; 37 did as they should' broken-copies.out )
( cd page && timeout -k 10 600 node picture.js ../sand.html ../sand.png )
( cd page && timeout -k 10 600 node page-words.js ../sand.html ../page-words.txt ) && echo "the page's words: $(wc -w < page-words.txt) words"
$PY publish-hopper.py ${1:-}
date -u; echo "FINISH: all as it should be"
