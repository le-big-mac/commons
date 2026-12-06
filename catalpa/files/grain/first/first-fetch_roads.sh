#!/bin/bash
# Fetch each country's extract once more, one at a time, keep only its ways tagged highway, and reduce them to road length by direction in fields of a tenth of a degree.
#   fetch_roads.sh COUNTRY [COUNTRY ...]     (Geofabrik's names)
# The big file is deleted once its roads are cut out; its fingerprint, size and date go to roads/LOG.  The reduction of each country runs beside the next fetch.
set -u; R=~/orient/roads; W=$R/work; O=~/orient/out/roads; mkdir -p $W $O
for c in "$@"; do
  if [ -s $O/$c.npz ]; then echo "$c: already here"; continue; fi
  f=$W/$c.osm.pbf
  code=$(curl -s -L -m 14400 -A "reading-check/1.0" -o $f -w "%{http_code} %{size_download} %{time_total}" https://download.geofabrik.de/europe/$c-latest.osm.pbf)
  http=${code%% *}
  if [ "$http" != "200" ]; then echo "$(date -u +%FT%TZ) $c FAILED: $code" >> $R/LOG; rm -f $f; echo "$c: fetch failed ($code); stopping"; exit 1; fi
  ts=$(osmium fileinfo $f 2>/dev/null | grep -m1 "timestamp=" | sed 's/.*timestamp=//')
  echo "$(date -u +%FT%TZ) $c fetched: http, bytes, seconds: $code; data of $ts; sha256 $(sha256sum $f | cut -c1-64)" >> $R/LOG
  osmium tags-filter $f w/highway -o $W/$c-roads.osm.pbf --overwrite 2>> $R/LOG || { echo "$c: filter failed" >> $R/LOG; exit 1; }
  rm -f $f
  ( osmium export $W/$c-roads.osm.pbf -f geojsonseq -o $W/$c-roads.geojsonseq --overwrite 2>> $R/LOG && ~/ipd/.venv/bin/python -I $R/roads.py $W/$c-roads.geojsonseq $O/$c.npz > $O/$c.out 2>> $R/LOG && rm -f $W/$c-roads.geojsonseq && echo "$(date -u +%FT%TZ) $c reduced: $(cat $O/$c.out | cut -c1-200)" >> $R/LOG || echo "$(date -u +%FT%TZ) $c REDUCTION FAILED" >> $R/LOG ) &
  /bin/sleep 20
done
wait
echo "$(date -u +%FT%TZ) all asked for are done: $(ls $O/*.npz | wc -l) reductions in $O" >> $R/LOG
