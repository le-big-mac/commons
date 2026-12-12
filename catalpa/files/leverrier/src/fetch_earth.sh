#!/bin/bash
# fetch_earth.sh: the Earth's centre about the Sun (ecliptic of J2000, au) at the Julian days of the 115 rows, from JPL Horizons
# (ssd.jpl.nasa.gov: no robots file). Raw answers under ~/leverrier/jpl (never published: they carry a contact line).
set -eu
cd ~/leverrier; PY="$HOME/ipd/.venv/bin/python -I -B"; H="https://ssd.jpl.nasa.gov/api/horizons.api"; UA="reading-check/1.0"
$PY -c "
import sys; sys.path.insert(0, 'src'); import dates78
R = dates78.rows(); J = ['%.1f' % r['jd'] for r in R]
for i in range(0, len(J), 30): print(','.join(J[i:i+30]))
" > jpl/tlists.txt
n=0
while read -r TL; do
  n=$((n+1))
  curl -s -G -A "$UA" --max-time 60 "$H" --data-urlencode "format=text" --data-urlencode "COMMAND='399'" --data-urlencode "OBJ_DATA='NO'" --data-urlencode "MAKE_EPHEM='YES'" --data-urlencode "EPHEM_TYPE='VECTORS'" --data-urlencode "CENTER='500@10'" --data-urlencode "TLIST='$TL'" --data-urlencode "TLIST_TYPE='JD'" --data-urlencode "REF_PLANE='ECLIPTIC'" --data-urlencode "REF_SYSTEM='ICRF'" --data-urlencode "VEC_TABLE='2'" --data-urlencode "OUT_UNITS='AU-D'" --data-urlencode "CSV_FORMAT='YES'" -o "jpl/earth-$n.txt"
  /bin/sleep 3
done < jpl/tlists.txt
date -u '+fetched %H:%M:%S UTC, %-d %b %Y' > jpl/fetched.time
for f in jpl/earth-*.txt; do printf '%s: %s rows between the marks\n' "$f" "$(sed -n '/\$\$SOE/,/\$\$EOE/p' "$f" | grep -vc '\$\$')"; done
