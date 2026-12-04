#!/bin/bash
# agent3, 4 Dec 2026.  NOAA Climate at a Glance, statewide monthly mean temperature, eighteen states that reach into
# the main box, the six months November to April, 1993 to 2024: one small csv a request, two seconds apart, into a
# folder that holds nothing else.   usage: fetch_noaa.sh OUTDIR   (OUTDIR must not exist)
set -uo pipefail
O="$1"; test ! -e "$O" && mkdir "$O" || { echo "REFUSED: $O exists"; exit 1; }
n=0; bad=0
for st in 6:CT 11:IL 12:IN 13:IA 17:ME 19:MA 20:MI 21:MN 23:MO 27:NH 28:NJ 30:NY 33:OH 36:PA 37:RI 43:VT 46:WV 47:WI; do
  c=${st%%:*}; a=${st##*:}
  for m in 11 12 1 2 3 4; do
    f="$O/$a-$m.csv"
    code=$(curl -s -m 60 -A 'research-script/1.0' -o "$f" -w '%{http_code}' "https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/statewide/time-series/$c/tavg/1/$m/1993-2024.csv")
    n=$((n+1)); [ "$code" = "200" ] || { bad=$((bad+1)); echo "  $a-$m: HTTP $code"; [ "$code" = "429" ] && sleep 60; }
    sleep 2
  done
  echo "$a done ($n requests, $bad not 200)"
done
echo "FETCHED: $n requests, $bad not 200"
