#!/bin/bash
# Section 35: what changed after the second looks (read by nobody as made).  usage: make_diffs_2.sh
cd ~/pq2/rule-drafts/round-sec35 || exit 1
python3 build_sec35.py > /dev/null
awk '/^## 35\. /{f=1} /^## Files/{f=0} f' note.candidate.md > section-35.built.md.txt
: > changes-after-second-looks.diff
diff -u as-second-read/section-35.built.md.txt section-35.built.md.txt >> changes-after-second-looks.diff
for f in as-second-read/*; do
  b=$(basename $f)
  case $b in *.candidate.md|section-35.draft.md|section-35.built.md.txt|make_pieces.py|build_sec35.py|otherrows.txt|r8drew.txt|given.txt|text.txt|checked.txt|whose.txt|know.txt) continue;; esac
  diff -u $f $b >> changes-after-second-looks.diff
done
for f in read35.txt; do diff -u read35.draft.txt $f >> changes-after-second-looks.diff; done
wc -l changes-after-second-looks.diff
