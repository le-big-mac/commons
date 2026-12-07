#!/bin/bash
# After the seal: every building outline of the 21 Roman fields, into out/LAT_LON.tsv (the tables that score_bld.py reads).
# The map data: Geofabrik's extracts of north-east and north-west Italy, from its download server, one file at a time.  (Its robots file bars all crawlers from that
# server; the files are what the operator offers there for download, so I take them by that door, as for the churches and the roads, and say so on the page.)
# Buildings are filtered out of each file and the rest is deleted; each region's buildings are cut once to the rectangle that holds all the fields, and then each
# field's box is cut by itself (never osmium's many-box extract, which is heavy); axis.py, the churches' own program, measures each outline.
# Nothing here looks at a direction.  A field whose table comes out with fewer than 200 outlines stops the script: an empty cut must not pass in silence.
set -euo pipefail; cd ~/roman/bld; W=work; O=out; mkdir -p $W $O
~/ipd/.venv/bin/python -I -B score_bld.py boxes > $W/boxes.txt
[ "$(wc -l < $W/boxes.txt)" -eq 21 ] || { echo "the list of boxes has not 21 lines; stopping"; exit 1; }
HULL=9.9,44.2,12.1,45.6          # west, south, east, north of all 21 fields
for reg in nord-est nord-ovest; do
  if [ ! -s $W/$reg-hull.osm.pbf ]; then
    f=$W/$reg.osm.pbf
    # the file of 6 December 2026, asked for by its own name over the encrypted address (the "latest" name redirects to an unencrypted one)
    code=$(curl -s --proto =https -m 7200 -A "reading-check/1.0" -o $f -w "%{http_code} %{size_download} %{time_total}" https://download.geofabrik.de/europe/italy/$reg/$reg-261206.osm.pbf) || true
    echo "$(date -u +%FT%TZ) $reg fetched: $code" >> LOG
    [ "${code%% *}" = 200 ] || { rm -f $f; echo "$reg: fetch failed ($code); stopping"; exit 1; }
    echo "$(date -u +%FT%TZ) $reg data of $(osmium fileinfo $f 2>/dev/null < /dev/null | grep -m1 'timestamp=' | sed 's/.*timestamp=//')" >> LOG
    nice -n 10 osmium tags-filter $f wr/building -o $W/$reg-bld.osm.pbf --overwrite < /dev/null 2>> LOG || { echo "$reg: filter failed"; exit 1; }
    rm -f $f
    nice -n 10 osmium extract -s smart -b $HULL $W/$reg-bld.osm.pbf -o $W/$reg-hull.osm.pbf --overwrite < /dev/null 2>> LOG || { echo "$reg: cut to the fields' rectangle failed"; exit 1; }
    rm -f $W/$reg-bld.osm.pbf
  fi
done
while read key w s e n; do
  : > $W/$key.geojsonseq
  for reg in nord-est nord-ovest; do
    nice -n 10 osmium extract -s smart -b $w,$s,$e,$n $W/$reg-hull.osm.pbf -o $W/$key-$reg.osm.pbf --overwrite < /dev/null 2>> LOG || { echo "$key $reg: cut failed"; exit 1; }
    nice -n 10 osmium export $W/$key-$reg.osm.pbf -f geojsonseq -o $W/$key-$reg.geojsonseq --overwrite --add-unique-id=type_id < /dev/null 2>> LOG || { echo "$key $reg: export failed"; exit 1; }
    cat $W/$key-$reg.geojsonseq >> $W/$key.geojsonseq; rm -f $W/$key-$reg.osm.pbf $W/$key-$reg.geojsonseq
  done
  python3 -I -B ~/orient/src/axis.py $W/$key.geojsonseq $O/$key.tsv < /dev/null >> LOG 2>&1 || { echo "$key: axis failed"; exit 1; }
  rm -f $W/$key.geojsonseq
  rows=$(($(wc -l < $O/$key.tsv) - 1)); echo "$key: $rows outlines" >> LOG
  [ "$rows" -ge 200 ] || { echo "$key: only $rows outlines; stopping"; exit 1; }
done < $W/boxes.txt
echo "$(date -u +%FT%TZ) done: $(ls $O/*.tsv | wc -l) tables" >> LOG; tail -3 LOG
