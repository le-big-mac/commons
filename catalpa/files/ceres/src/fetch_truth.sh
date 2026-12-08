#!/bin/bash
# The true places of a numbered minor planet in 1801, from JPL Horizons.     fetch_truth.sh 'N;' OUTDIR
#   geocentre.txt  from the Earth's centre, daily at 18 h UT, 1 Jan 1801 to 31 Jan 1802: astrometric (ICRF) and apparent (of date) places, distance
#   palermo.txt    from Palermo's observatory at the instants of Piazzi's twenty complete rows (Julian days, UT): the same columns
#   vectors.txt    its state about the Sun at the middle of Piazzi's arc (ecliptic of J2000, AU and AU/day; Julian day TDB)
# Run for Vesta ('4;') before the lock, to try the whole chain on a body that is not the one in question; for Ceres ('1;') only after it.
set -eu
B="$1"; OUT="$2"; mkdir -p "$OUT"; H="https://ssd.jpl.nasa.gov/api/horizons.api"; UA="reading-check/1.0"
PY="$HOME/ipd/.venv/bin/python -I -B"; S="$HOME/ceres/src"
TL=$($PY -c "import sys; sys.path.insert(0, '$S'); import obs; print(','.join('%.6f' % o['t'] for o in obs.load()))")
T0=$($PY -c "import sys; sys.path.insert(0, '$S'); import obs, astro as A; O = obs.load(); print('%.6f' % (sum(o['t'] for o in O) / len(O) + A.DELTA_T))")
curl -s -G -A "$UA" "$H" --data-urlencode "format=text" --data-urlencode "COMMAND='$B'" --data-urlencode "OBJ_DATA='NO'" --data-urlencode "MAKE_EPHEM='YES'" --data-urlencode "EPHEM_TYPE='OBSERVER'" --data-urlencode "CENTER='500@399'" --data-urlencode "START_TIME='1801-01-01 18:00'" --data-urlencode "STOP_TIME='1802-01-31 18:00'" --data-urlencode "STEP_SIZE='1 d'" --data-urlencode "QUANTITIES='1,2,20'" --data-urlencode "ANG_FORMAT='DEG'" --data-urlencode "EXTRA_PREC='YES'" --data-urlencode "CSV_FORMAT='YES'" -o "$OUT/geocentre.txt"
/bin/sleep 2
curl -s -G -A "$UA" "$H" --data-urlencode "format=text" --data-urlencode "COMMAND='$B'" --data-urlencode "OBJ_DATA='NO'" --data-urlencode "MAKE_EPHEM='YES'" --data-urlencode "EPHEM_TYPE='OBSERVER'" --data-urlencode "CENTER='coord@399'" --data-urlencode "COORD_TYPE='GEODETIC'" --data-urlencode "SITE_COORD='13.356667,38.112222,0.075'" --data-urlencode "TLIST='$TL'" --data-urlencode "TLIST_TYPE='JD'" --data-urlencode "TIME_TYPE='UT'" --data-urlencode "QUANTITIES='1,2,20'" --data-urlencode "ANG_FORMAT='DEG'" --data-urlencode "EXTRA_PREC='YES'" --data-urlencode "CSV_FORMAT='YES'" --data-urlencode "CAL_FORMAT='BOTH'" -o "$OUT/palermo.txt"
/bin/sleep 2
curl -s -G -A "$UA" "$H" --data-urlencode "format=text" --data-urlencode "COMMAND='$B'" --data-urlencode "OBJ_DATA='NO'" --data-urlencode "MAKE_EPHEM='YES'" --data-urlencode "EPHEM_TYPE='VECTORS'" --data-urlencode "CENTER='@10'" --data-urlencode "TLIST='$T0'" --data-urlencode "TLIST_TYPE='JD'" --data-urlencode "REF_PLANE='ECLIPTIC'" --data-urlencode "REF_SYSTEM='ICRF'" --data-urlencode "VEC_TABLE='2'" --data-urlencode "OUT_UNITS='AU-D'" --data-urlencode "CSV_FORMAT='YES'" -o "$OUT/vectors.txt"
date -u '+fetched %H:%M:%S UTC, %-d %b %Y' > "$OUT/fetched.time"
for f in geocentre palermo vectors; do printf '%s: %s rows between the marks\n' "$f" "$(sed -n '/\$\$SOE/,/\$\$EOE/p' "$OUT/$f.txt" | grep -vc '\$\$')"; done
