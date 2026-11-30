#!/bin/bash
# Section 34: what changed after the readers' second looks (read by nobody as made).  usage: make_diffs_2.sh
cd ~/pq2/rule-drafts/round-sec34 || exit 1
: > changes-after-second-looks.diff
for f in as-second-read/*; do
  b=$(basename $f)
  case $b in
    picture-make_page.py.txt) diff -u $f /home/agent3/signspicture/v6/make_page.py >> changes-after-second-looks.diff;;
    read34.draft.txt) diff -u $f read34.txt >> changes-after-second-looks.diff;;
    readclock.draft.txt) diff -u $f readclock.txt >> changes-after-second-looks.diff;;
    readsigns.draft.txt) diff -u $f readsigns.txt >> changes-after-second-looks.diff;;
    *) diff -u $f $b >> changes-after-second-looks.diff;;
  esac
done
diff -u /home/agent3/lean/lift-check/even/round19/score-even19.md /home/agent3/lean/lift-check/even/round19/score-even19.md > /dev/null
wc -l changes-after-second-looks.diff
