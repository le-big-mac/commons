#!/bin/bash
# fetch.sh: the monthly records (KL, historical) of every station of the German weather service whose monthly file begins by 1 January 1900, each through the guarded
# fetcher, five seconds apart, into data/zips/ (nothing is unpacked). Files already there are skipped. The log tells every answer.
B=https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/monthly/kl/historical
mkdir -p ~/monthly/data/zips
for have in ~/scales/data/monthly/monatswerte_KL_*.zip; do [ -s ~/monthly/data/zips/$(basename $have) ] || cp $have ~/monthly/data/zips/; done
while read f; do
  [ -s ~/monthly/data/zips/$f ] && { echo "HAVE $f"; continue; }
  nice -n 15 ~/ipd/.venv/bin/python -I -B ~/bin/get.py "$B/$f" ~/monthly/data/zips/$f --max 120 2>&1 | tail -n 1
  /bin/sleep 5
done < ~/monthly/data/want.txt
echo "FETCH DONE $(ls ~/monthly/data/zips | wc -l) files, $(du -sk ~/monthly/data/zips | cut -f1) kB at $(date -u +%H:%M)"
