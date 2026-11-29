#!/bin/bash
# Section 32: what changed after the first reading, for the reader's second look.  usage: make_diffs.sh
cd ~/pq2/rule-drafts/round-sec32
python3 build_sec32.py > /dev/null
python3 - <<'PY'
s = open('note.candidate.md', encoding='utf-8').read(); a = s.index('\n## 32. '); b = s.index('\n## Files\n')
open('section-32.built.md.txt', 'w', encoding='utf-8').write(s[a + 1:b].rstrip('\n') + '\n')
PY
diff -u section-32.before-first-reading.md.txt section-32.built.md.txt > changes-after-first-reading.section-32.diff
: > changes-after-first-reading.pieces.diff
for f in sec17-bracket.txt sec18-open.txt sec21-open.txt sec30-fifteen.txt sec31-fourteen.txt sec31-search.txt sec31-1146.txt sec31-notdone.txt files-entry.txt front-row.txt front-head.txt clock-rows.txt clock-more.txt clock-last.txt signs-changed.txt signs-three.txt signs-status3.txt signs-where.txt signs-below.txt signs-against3.txt signs-open10.txt signs-open.txt signs-print.txt signs-whose.txt build_sec32.py make_given_whose.py; do diff -u as-first-read/$f $f >> changes-after-first-reading.pieces.diff; done
for f in sec31-open14.txt sec31-row66.txt sec30-even14.txt sec30-dots15.txt sec31-dots15.txt sec31-sixteen.txt clock-proved14.txt clock-least14.txt index-line.txt owner-note.txt; do diff -u /dev/null $f >> changes-after-first-reading.pieces.diff; done
diff -u as-first-read/picture-make_page.py.txt /home/agent3/signspicture/v4/make_page.py > changes-after-first-reading.picture.diff
diff -u as-first-read/picture-data.py.txt /home/agent3/signspicture/v4/data.py >> changes-after-first-reading.picture.diff
wc -l changes-after-first-reading.*.diff
