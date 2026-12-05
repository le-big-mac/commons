#!/bin/bash
# After the tiles are in: the ground of every usable outline, country by country, then the sealed scoring.
cd ~/orient || exit 1
tail -1 dem/LOG | grep -q "NEITHER HELD NOR SEA: 0$" || { echo "the tiles are not all in: $(tail -1 dem/LOG)"; exit 1; }
for c in $(~/ipd/.venv/bin/python -I -c "import sys; sys.path.insert(0, 'src'); import score_orient as so; print(' '.join(so.COUNTRIES))"); do
  ~/ipd/.venv/bin/python -I src/dem.py dem/tiles out/axes/$c.tsv out/ground/$c.tsv dem/sea.txt || { echo "STOPPED at $c"; exit 1; }
done
date -u +"%H:%M:%S UTC, %d %b %Y" > ground/score.time
~/ipd/.venv/bin/python -I ground/score_ground.py sealed > ground/score_ground.out 2> ground/score_ground.err
date -u +"%H:%M:%S UTC" >> ground/score.time; echo "scored: $(grep -c '^G[0-9]*: HELD' ground/score_ground.out) held, $(grep -c '^G[0-9]*: FAILED' ground/score_ground.out) failed, $(grep -c '^G[0-9]*: NOT FED' ground/score_ground.out) not fed"
