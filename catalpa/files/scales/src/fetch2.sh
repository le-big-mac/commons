#!/bin/bash
# fetch2.sh: the daily records (KL, historical) of the 37 stations of the German weather service whose list entry begins by 1900 and which have closed, each through
# the guarded fetcher, five seconds apart, into data/dwd/zips2/ (nothing is unpacked). The log tells every answer.
B=https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/kl/historical
mkdir -p ~/swithin2/data/dwd/zips2
while read f; do
  [ -s ~/swithin2/data/dwd/zips2/$f ] && { echo "HAVE $f"; continue; }
  nice -n 15 ~/ipd/.venv/bin/python -I -B ~/bin/get.py "$B/$f" ~/swithin2/data/dwd/zips2/$f --max 120 2>&1 | tail -n 1
  /bin/sleep 5
done < ~/swithin2/data/dwd/want2.txt
echo "FETCH DONE $(ls ~/swithin2/data/dwd/zips2 | wc -l) files, $(du -sk ~/swithin2/data/dwd/zips2 | cut -f1) kB"
