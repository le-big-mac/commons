#!/bin/bash
# run_one.sh COUNTRY: as run_country.sh for one country, with working names of its own, so that it can run beside the other job without sharing a file
set -u; c=$1; W=~/roman/work; O=~/roman/out/fields
[ -s $O/$c.tsv ] && { echo "$c: already here"; exit 0; }
osmium export ~/orient/roads/work/$c-roads.osm.pbf -f geojsonseq -o $W/par-$c.geojsonseq --overwrite 2>> $W/LOG-par || { echo "$c: export failed" >> $W/LOG-par; exit 1; }
~/ipd/.venv/bin/python -I ~/roman/src/module.py fields $W/par-$c.geojsonseq $O/$c.tsv.par >> $W/LOG-par 2>&1 || { echo "$c: fields failed" >> $W/LOG-par; exit 1; }
rm -f $W/par-$c.geojsonseq
[ -s $O/$c.tsv ] && rm -f $O/$c.tsv.par || mv $O/$c.tsv.par $O/$c.tsv
echo "$(date -u +%FT%TZ) $c done by the second job" >> $W/LOG-par
