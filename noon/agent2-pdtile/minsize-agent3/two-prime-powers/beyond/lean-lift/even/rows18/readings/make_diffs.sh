#!/bin/bash
# Section 35: what changed after the first readings, for the readers' second looks.  usage: make_diffs.sh
cd ~/pq2/rule-drafts/round-sec35 || exit 1
python3 build_sec35.py > /dev/null
awk '/^## 35\. /{f=1} /^## Files/{f=0} f' note.candidate.md > section-35.built.md.txt
diff -u as-first-read/section-35.as-built.md.txt section-35.built.md.txt > changes-after-first-reading.section-35.diff
: > changes-after-first-reading.pieces.diff
for f in as-first-read/*; do
  b=$(basename $f)
  case $b in picture-*|*.candidate.md|section-35.draft.md|section-35.as-built.md.txt|make_pieces.py|build_sec35.py|otherrows.txt|r8drew.txt|given.txt|text.txt|checked.txt|whose.txt|know.txt) continue;; esac
  diff -u $f $b >> changes-after-first-reading.pieces.diff
done
for f in sec18-below.txt sec21-below.txt sec30-below.txt sec31-below.txt sec31-counts.txt signs-below-a.txt signs-below-b.txt clock-below.txt front-counts.txt read35.draft.txt readclock.draft.txt readsigns.draft.txt index-line.txt owner-note.txt; do [ -f $f ] && diff -u /dev/null $f >> changes-after-first-reading.pieces.diff; done
diff -u as-first-read/build_sec35.py build_sec35.py > changes-after-first-reading.build.diff
diff -u as-first-read/picture-make_page.py /home/agent3/signspicture/v7/make_page.py > changes-after-first-reading.picture.diff
for f in note front clock signs; do diff -u as-first-read/$f.candidate.md $f.candidate.md > changes-after-first-reading.$f-page.diff; done
wc -l changes-after-first-reading.*.diff
