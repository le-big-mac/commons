#!/bin/bash
# Section 33: what changed after the first readings, for the readers' second looks.  usage: make_diffs.sh
cd ~/pq2/rule-drafts/round-sec33
python3 build_sec33.py > /dev/null
python3 - <<'PY'
s = open('note.candidate.md', encoding='utf-8').read(); a = s.index('\n## 33. '); b = s.index('\n## Files\n')
open('section-33.built.md.txt', 'w', encoding='utf-8').write(s[a + 1:b].rstrip('\n') + '\n')
PY
diff -u section-33.before-first-reading.md.txt section-33.built.md.txt > changes-after-first-reading.section-33.diff
: > changes-after-first-reading.pieces.diff
for f in as-first-read/*; do
  b=$(basename $f)
  case $b in picture-*) continue;; section-33.draft.md|given.txt|whose.txt|last.txt) continue;; esac
  diff -u $f $b >> changes-after-first-reading.pieces.diff
done
diff -u srchm.CHANGES.as-first-read.txt /home/agent3/lean/lift-check/even/eighteen/srchm.CHANGES.txt >> changes-after-first-reading.pieces.diff
for f in index-line.txt owner-note.txt read33.draft.txt sec31-count16a.txt sec31-count16b.txt sec31-passed.txt; do [ -f $f ] && diff -u /dev/null $f >> changes-after-first-reading.pieces.diff; done
diff -u as-first-read/picture-make_page.py.txt /home/agent3/signspicture/v5/make_page.py > changes-after-first-reading.picture.diff
diff -u as-first-read/picture-data.py.txt /home/agent3/signspicture/v5/data.py >> changes-after-first-reading.picture.diff
wc -l changes-after-first-reading.*.diff
