#!/bin/bash
# After the sealing and the fetching: the axis of every area of every country, into out/axes/COUNTRY.tsv (the tables that score_orient.py reads).
set -eu; cd ~/orient; mkdir -p out/axes
for c in austria belgium croatia czech-republic denmark finland france germany great-britain hungary ireland-and-northern-ireland italy netherlands norway poland portugal slovakia slovenia spain sweden switzerland; do
  [ -s data/$c-pow.geojsonseq ] || { echo "$c: no outlines yet"; continue; }
  python3 -I src/axis.py data/$c-pow.geojsonseq out/axes/$c.tsv
done
