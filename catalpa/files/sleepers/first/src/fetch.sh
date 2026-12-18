#!/bin/bash
# fetch.sh: the daily records (KL, historical) of the 31 stations of the German weather service that began by 1900 and still run, each through the guarded fetcher,
# five seconds apart, into data/dwd/zips/ (nothing is unpacked: the program reads the members as text). The log tells every answer.
B=https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/kl/historical
while read f; do
  [ -s ~/swithin2/data/dwd/zips/$f ] && { echo "HAVE $f"; continue; }
  ~/ipd/.venv/bin/python -I -B ~/bin/get.py "$B/$f" ~/swithin2/data/dwd/zips/$f --max 120 2>&1 | tail -n 1
  /bin/sleep 5
done < ~/swithin2/data/dwd/want.txt
echo "FETCH DONE $(ls ~/swithin2/data/dwd/zips | wc -l) files, $(du -sk ~/swithin2/data/dwd/zips | cut -f1) kB"
