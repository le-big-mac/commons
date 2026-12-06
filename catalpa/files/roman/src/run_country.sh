#!/bin/bash
# run_country.sh COUNTRY [COUNTRY ...]: for each kept road file, every field's road cross and the best even spacing along each arm (out/fields/COUNTRY.tsv). No church is read.
set -u; W=~/roman/work; O=~/roman/out/fields; mkdir -p $W $O
for c in "$@"; do
  if [ -s $O/$c.tsv ]; then echo "$c: already here"; continue; fi
  t0=$(date -u +%H:%M:%S)
  osmium export ~/orient/roads/work/$c-roads.osm.pbf -f geojsonseq -o $W/$c.geojsonseq --overwrite 2>> $W/LOG || { echo "$c: export failed" >> $W/LOG; exit 1; }
  ~/ipd/.venv/bin/python -I ~/roman/src/module.py fields $W/$c.geojsonseq $O/$c.tsv.part >> $W/LOG 2>&1 && mv $O/$c.tsv.part $O/$c.tsv || { echo "$c: fields failed" >> $W/LOG; exit 1; }
  rm -f $W/$c.geojsonseq
  echo "$(date -u +%FT%TZ) $c done (begun $t0): $(($(wc -l < $O/$c.tsv) - 1)) fields" >> $W/LOG
done
echo "$(date -u +%FT%TZ) all asked for are done" >> $W/LOG
