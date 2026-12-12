#!/bin/bash
# fetch_uranus.sh: Uranus (its system's centre of mass) as seen from the Earth's centre at 12 h of each row's date,
# straight-line vectors with no correction for light's travel (ecliptic of J2000, au), from JPL Horizons (DE441).
# For ONE purpose: a watch drawn from outside my own model, to try the estimator on (t_jplwatch.py).
set -eu
cd ~/leverrier; H="https://ssd.jpl.nasa.gov/api/horizons.api"; UA="reading-check/1.0"
n=0
while read -r TL; do
  n=$((n+1))
  curl -s -G -A "$UA" --max-time 60 "$H" --data-urlencode "format=text" --data-urlencode "COMMAND='7'" --data-urlencode "OBJ_DATA='NO'" --data-urlencode "MAKE_EPHEM='YES'" --data-urlencode "EPHEM_TYPE='VECTORS'" --data-urlencode "CENTER='500@399'" --data-urlencode "TLIST='$TL'" --data-urlencode "TLIST_TYPE='JD'" --data-urlencode "REF_PLANE='ECLIPTIC'" --data-urlencode "REF_SYSTEM='ICRF'" --data-urlencode "VEC_TABLE='2'" --data-urlencode "VEC_CORR='NONE'" --data-urlencode "OUT_UNITS='AU-D'" --data-urlencode "CSV_FORMAT='YES'" -o "jpl/uranus-$n.txt"
  /bin/sleep 3
done < jpl/tlists.txt
date -u '+fetched %H:%M:%S UTC, %-d %b %Y' > jpl/fetched-uranus.time
for f in jpl/uranus-*.txt; do printf '%s: %s rows between the marks\n' "$f" "$(sed -n '/\$\$SOE/,/\$\$EOE/p' "$f" | grep -vc '\$\$')"; done
