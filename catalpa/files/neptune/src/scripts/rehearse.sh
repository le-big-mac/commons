#!/bin/bash
# rehearsals on made-up worlds only (never the real Neptune): the whole shape of the runs
cd ~/neptune
PY="$HOME/ipd/.venv/bin/python -I -B"
date -u > out/rehearse.start
PLANT="33,0.08,40,269.8,1" ND_LUCK=0 FAMS=free,lv36 $PY src/study.py luck fwd out/reh-B-fwd.tsv 2> out/reh-B-fwd.err
PLANT="30,0,0,100,1e-9" ND_LUCK=40 FAMS=lv36,lv,w36c,truec,truee $PY src/study.py luck fwd out/reh-null-fwd.tsv 2> out/reh-null-fwd.err
PLANT="30,0,0,100,1e-9" ND_LUCK=16 $PY src/study.py luck back out/reh-null-back.tsv 2> out/reh-null-back.err
PLANT="30,0,0,100,1e-9" ND_HIST=40 $PY src/study.py hist out/reh-null-hist.tsv 2> out/reh-null-hist.err
date -u > out/rehearse.done
