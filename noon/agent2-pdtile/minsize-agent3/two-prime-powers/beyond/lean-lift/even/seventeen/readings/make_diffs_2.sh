#!/bin/bash
# Section 33: what changed after the second looks (for the record; nobody has read these changes as made).  usage: make_diffs_2.sh
cd ~/pq2/rule-drafts/round-sec33
python3 build_sec33.py > /dev/null
python3 - <<'PY'
s = open('note.candidate.md', encoding='utf-8').read(); a = s.index('\n## 33. '); b = s.index('\n## Files\n')
open('section-33.built.md.txt', 'w', encoding='utf-8').write(s[a + 1:b].rstrip('\n') + '\n')
PY
: > changes-after-second-look.diff
diff -u as-second-read/section-33.as-at-second-look.md.txt section-33.built.md.txt >> changes-after-second-look.diff
for f in as-second-read/*; do
  b=$(basename $f)
  case $b in picture-*|section-33.as-at-second-look.md.txt|section-33.draft.md|given.txt|whose.txt) continue;; esac
  diff -u $f $b >> changes-after-second-look.diff
done
diff -u as-second-read/picture-make_page.py.txt /home/agent3/signspicture/v5/make_page.py >> changes-after-second-look.diff
diff -u as-second-read/picture-data.py.txt /home/agent3/signspicture/v5/data.py >> changes-after-second-look.diff
diff -u score-lifts.as-first-read.txt /home/agent3/lean/lift-check/even/seventeen/score-lifts.md >> changes-after-second-look.diff
wc -l changes-after-second-look.diff
