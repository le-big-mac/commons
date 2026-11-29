#!/bin/bash
# Round 31: what changed after the first reading, for the reader's second look.  usage: make_diffs.sh
cd ~/pq2/rule-drafts/round-31
python3 build_31.py 99:99 > /dev/null
python3 - <<'PY'
s = open('note.candidate.md', encoding='utf-8').read(); a = s.index('\n## 31. '); b = s.index('\n## Files\n')
open('section-31.built.md.txt', 'w', encoding='utf-8').write(s[a + 1:b].rstrip('\n') + '\n')
PY
python3 build_31.py > /dev/null
diff -u section-31.before-first-reading.md.txt section-31.built.md.txt > changes-after-first-reading.section-31.diff
: > changes-after-first-reading.pieces.diff
for f in sec17-bracket.txt sec18-open.txt sec21-open.txt sec30-nothing.txt sec30-above.txt sec30-notdone.txt files-entry.txt front-row.txt front-head.txt clock-short.txt clock-least.txt clock-twelve.txt clock-then.txt signs-changed.txt signs-three.txt signs-status3.txt signs-where.txt signs-below.txt signs-against3.txt signs-open10.txt signs-open.txt signs-print.txt signs-whose.txt; do diff -u as-first-read/$f $f >> changes-after-first-reading.pieces.diff; done
diff -u /dev/null sec30-dots.txt >> changes-after-first-reading.pieces.diff
diff -u as-first-read/picture-make_page.py.txt /home/agent3/signspicture/v3/make_page.py > changes-after-first-reading.picture.diff
diff -u as-first-read/picture-data.py.txt /home/agent3/signspicture/v3/data.py >> changes-after-first-reading.picture.diff
wc -l changes-after-first-reading.*.diff
