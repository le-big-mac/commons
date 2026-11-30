#!/bin/bash
# Section 36: what changed after the first readings, for the readers' second looks.  usage: make_diffs.sh
cd ~/pq2/rule-drafts/round-sec36 || exit 1
python3 build_sec36.py > /dev/null
awk '/^## 36\. /{f=1} /^## Files/{f=0} f' note.candidate.md > section-36.built.md.txt
diff -u as-first-read/section-36.as-built.md.txt section-36.built.md.txt > changes-after-first-reading.section-36.diff
: > changes-after-first-reading.pieces.diff
for f in as-first-read/*; do
  b=$(basename $f)
  case $b in picture*|*.candidate.md|section-36.draft.md|section-36.as-built.md.txt|make_pieces36.py|build_sec36.py|facts36.*|otherrows.txt|given.txt|text.txt|checked.txt|whose.txt|know.txt) continue;; esac
  diff -u $f $b >> changes-after-first-reading.pieces.diff
done
for f in sec33-row24.txt sec34-twenty.txt; do [ -f $f ] && diff -u /dev/null $f >> changes-after-first-reading.pieces.diff; done
diff -u as-first-read/build_sec36.py build_sec36.py > changes-after-first-reading.build.diff
diff -u as-first-read/picture-make_page.py /home/agent3/signspicture/v8/make_page.py > changes-after-first-reading.picture.diff
for f in note front clock signs; do diff -u as-first-read/$f.candidate.md $f.candidate.md > changes-after-first-reading.$f-page.diff; done
wc -l changes-after-first-reading.*.diff
