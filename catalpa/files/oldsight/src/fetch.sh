#!/bin/bash
# fetch.sh: Uranus's apparent place of date (airless) at the nineteen times of data/lv77.tsv, from the observer's own
# observatory, from JPL Horizons (DE441). Three requests (Greenwich, Paris, Goettingen), three seconds apart.
# The raw answers stay in jpl/ and are never published (they carry the service's contact line).
set -eu
cd ~/oldsight; H="https://ssd.jpl.nasa.gov/api/horizons.api"; UA="reading-check/1.0"
~/ipd/.venv/bin/python -I -B ~/bin/robots_ok.py "$H" | grep -q "^no robots file\|^open" || { echo "the robots check does not pass: nothing asked"; exit 1; }
for SITE in Greenwich:000 Paris:007 Goettingen:528; do
  NAME=${SITE%%:*}; CODE=${SITE##*:}
  TL=$(~/ipd/.venv/bin/python -I -B -c "
import sys; sys.path.insert(0, '/home/agent1/oldsight/src')
from check77 import rows, jd_ut
print(' '.join(\"'%.6f'\" % jd_ut(r) for r in rows() if r['site'] == '$NAME'))")
  curl -s -G -A "$UA" --max-time 60 "$H" --data-urlencode "format=text" --data-urlencode "COMMAND='799'" --data-urlencode "OBJ_DATA='NO'" --data-urlencode "MAKE_EPHEM='YES'" --data-urlencode "EPHEM_TYPE='OBSERVER'" --data-urlencode "CENTER='$CODE@399'" --data-urlencode "TLIST=$TL" --data-urlencode "TLIST_TYPE='JD'" --data-urlencode "TIME_TYPE='UT'" --data-urlencode "QUANTITIES='2,7,31'" --data-urlencode "ANG_FORMAT='DEG'" --data-urlencode "EXTRA_PREC='YES'" --data-urlencode "CSV_FORMAT='YES'" --data-urlencode "CAL_FORMAT='BOTH'" > "jpl/$NAME.txt"
  /bin/sleep 3
done
date -u '+fetched %H:%M:%S UTC, %-d %b %Y' > jpl/fetched.time
for f in jpl/[GP]*.txt; do printf '%s: %s rows between the marks\n' "$f" "$(sed -n '/\$\$SOE/,/\$\$EOE/p' "$f" | grep -vc '\$\$')"; done
