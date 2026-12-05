#!/bin/bash
# Fetch each country's extract once, one at a time, keep only its places of worship, and count their tags without looking at where they are.
#   fetch.sh COUNTRY [COUNTRY ...]     (Geofabrik's names: austria, czech-republic, great-britain, ...)
# The big file is deleted once its places of worship are cut out; its fingerprint, size and date are kept in data/LOG.
set -u; D=~/orient/data; S=~/orient/src; mkdir -p $D ~/orient/out/tags
for c in "$@"; do
  if [ -s $D/$c-pow.geojsonseq ]; then echo "$c: already here"; continue; fi
  f=$D/$c.osm.pbf
  code=$(curl -s -L -m 14400 -A "reading-check/1.0" -o $f -w "%{http_code} %{size_download} %{time_total}" https://download.geofabrik.de/europe/$c-latest.osm.pbf)
  http=${code%% *}
  if [ "$http" != "200" ]; then echo "$(date -u +%FT%TZ) $c FAILED: $code" >> $D/LOG; rm -f $f; echo "$c: fetch failed ($code); stopping"; exit 1; fi
  ts=$(osmium fileinfo $f 2>/dev/null | grep -m1 "timestamp=" | sed 's/.*timestamp=//')
  echo "$(date -u +%FT%TZ) $c fetched: http, bytes, seconds: $code; data of $ts; sha256 $(sha256sum $f | cut -c1-64)" >> $D/LOG
  osmium tags-filter $f nwr/amenity=place_of_worship nwr/building=church,chapel,cathedral,basilica -o $D/$c-pow.osm.pbf --overwrite 2>> $D/LOG || { echo "$c: filter failed" >> $D/LOG; exit 1; }
  rm -f $f
  osmium export $D/$c-pow.osm.pbf -f geojsonseq -o $D/$c-pow.geojsonseq --overwrite --add-unique-id=type_id 2>> $D/LOG || { echo "$c: export failed" >> $D/LOG; exit 1; }
  osmium cat $D/$c-pow.osm.pbf -f opl | python3 -I $S/count_tags.py $c > ~/orient/out/tags/$c.out 2>> $D/LOG
  echo "$(date -u +%FT%TZ) $c done: $(stat -c %s $D/$c-pow.osm.pbf) bytes of places of worship" >> $D/LOG
  /bin/sleep 20
done
echo "$(date -u +%FT%TZ) all asked for are done" >> $D/LOG
