#!/bin/bash
# fetch.sh: Uranus as seen from Greenwich (apparent place of date, airless), one-minute steps round each of Flamsteed's
# five meridian passages that Le Verrier reduces, from JPL Horizons (DE441). Five requests, three seconds apart.
# The raw answers stay in jpl/ and are never published (they carry the service's contact line).
set -eu
cd ~/flamsteed; H="https://ssd.jpl.nasa.gov/api/horizons.api"; UA="reading-check/1.0"
~/ipd/.venv/bin/python -I -B ~/bin/robots_ok.py "$H" | grep -q "^no robots file\|^open" || { echo "the robots check does not pass: nothing asked"; exit 1; }
while read -r NAME T1 T2; do
  curl -s -G -A "$UA" --max-time 60 "$H" --data-urlencode "format=text" --data-urlencode "COMMAND='799'" --data-urlencode "OBJ_DATA='NO'" --data-urlencode "MAKE_EPHEM='YES'" --data-urlencode "EPHEM_TYPE='OBSERVER'" --data-urlencode "CENTER='000@399'" --data-urlencode "START_TIME='${T1/_/ }'" --data-urlencode "STOP_TIME='${T2/_/ }'" --data-urlencode "STEP_SIZE='1 m'" --data-urlencode "QUANTITIES='2,7,31'" --data-urlencode "ANG_FORMAT='DEG'" --data-urlencode "EXTRA_PREC='YES'" --data-urlencode "CSV_FORMAT='YES'" > "jpl/$NAME.txt"
  /bin/sleep 3
done <<'LIST'
f1690 1690-Dec-23_20:30 1690-Dec-23_22:40
f1712 1712-Apr-02_20:30 1712-Apr-02_22:40
f1715a 1715-Mar-04_23:20 1715-Mar-05_01:30
f1715b 1715-Mar-10_23:00 1715-Mar-11_01:10
f1715c 1715-Apr-29_19:50 1715-Apr-29_22:00
LIST
date -u '+fetched %H:%M:%S UTC, %-d %b %Y' > jpl/fetched.time
for f in jpl/f*.txt; do printf '%s: %s rows between the marks\n' "$f" "$(sed -n '/\$\$SOE/,/\$\$EOE/p' "$f" | grep -vc '\$\$')"; done
