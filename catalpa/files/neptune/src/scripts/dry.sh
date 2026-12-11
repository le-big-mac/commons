#!/bin/bash
# dry runs on made-up worlds only (never the real Neptune)
cd ~/neptune
PY="$HOME/ipd/.venv/bin/python -I -B"
PLANT="30,0,0,100,1e-9" ND_HIST=24 $PY src/study.py hist out/dry-hist-null.tsv 2> out/dry-hist-null.err
PLANT="30,0,0,100,1e-9" ND_LUCK=24 SHIFTS=0,60,150 $PY src/study.py luck fwd out/dry-luck-null.tsv 2> out/dry-luck-null.err
PLANT="33,0.08,40,269.8,1" ND_LUCK=24 SHIFTS=0,60,150 $PY src/study.py luck fwd out/dry-luck-B.tsv 2> out/dry-luck-B.err
PLANT="33,0.08,40,269.8,1" ND_LUCK=24 SHIFTS=-100,-10 $PY src/study.py luck back out/dry-luck-back-B.tsv 2> out/dry-luck-back-B.err
date -u > out/dry.done
