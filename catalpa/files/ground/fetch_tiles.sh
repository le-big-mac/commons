#!/bin/bash
# Fetch the wanted tiles of the Copernicus elevation model (90 m) from its public store, one at a time, into ~/orient/dem/tiles.  A tile that the store answers "not found" for
# (code 404, and no other) is sea: its name goes to dem/sea.txt and the ground program counts it as height 0.  Any other answer is a failure: the tile is neither kept nor
# called sea, and the ground program stops on it.  Every request is logged with its code and size in dem/LOG; the last line counts the wanted tiles that are neither held nor sea.
cd ~/orient/dem || exit 1
n=0; got=0; sea=0; bad=0
while read -r name; do
  n=$((n+1)); f="tiles/$name"
  if [ -s "$f" ] || grep -qx "$name" sea.txt 2>/dev/null; then continue; fi
  code=$(curl -s -A "reading-check/1.0" --max-time 300 -o "$f.part" -w '%{http_code}' "https://copernicus-dem-90m.s3.amazonaws.com/${name%.tif}/$name")
  if [ "$code" = 200 ]; then mv "$f.part" "$f"; got=$((got+1)); echo "$(date -u +%H:%M:%S) $name 200 $(stat -c %s "$f")" >> LOG
  elif [ "$code" = 404 ]; then rm -f "$f.part"; echo "$name" >> sea.txt; sea=$((sea+1)); echo "$(date -u +%H:%M:%S) $name $code sea" >> LOG
  else rm -f "$f.part"; bad=$((bad+1)); echo "$(date -u +%H:%M:%S) $name $code FAILED" >> LOG; fi
  /bin/sleep 0.2
done < wanted.txt
touch sea.txt; lack=0; while read -r name; do if [ ! -s "tiles/$name" ] && ! grep -qx "$name" sea.txt; then lack=$((lack+1)); fi; done < wanted.txt
echo "$(date -u +%H:%M:%S) done: $n wanted, $got fetched now, $sea sea now, $bad failed now; in the folder $(ls tiles | grep -c 'tif$'); sea in all $(wc -l < sea.txt); bytes $(du -sb tiles | cut -f1); WANTED AND NEITHER HELD NOR SEA: $lack" >> LOG
