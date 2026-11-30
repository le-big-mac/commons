#!/bin/bash
# Section 34: what changed after the first readings, for the readers' second looks.  usage: make_diffs.sh
cd ~/pq2/rule-drafts/round-sec34 || exit 1
python3 build_sec34.py > /dev/null
python3 - <<'PY'
for src, out in (('as-first-read/note.candidate.md.txt', 'section-34.before-first-reading.md.txt'), ('note.candidate.md', 'section-34.built.md.txt')):
    s = open(src, encoding='utf-8').read(); a = s.index('\n## 34. '); b = s.index('\n## Files\n')
    open(out, 'w', encoding='utf-8').write(s[a + 1:b].rstrip('\n') + '\n')
PY
diff -u section-34.before-first-reading.md.txt section-34.built.md.txt > changes-after-first-reading.section-34.diff
: > changes-after-first-reading.pieces.diff
for f in as-first-read/*; do
  b=$(basename $f)
  case $b in picture-*|*.candidate.md.txt|section-34.draft.md|given.txt|text.txt|checked.txt|whose.txt|know.txt) continue;; esac
  diff -u $f $b >> changes-after-first-reading.pieces.diff
done
for f in sec17-nineteen.txt sec30-dots19.txt read34.draft.txt readclock.draft.txt readsigns.draft.txt index-line.txt owner-note.txt; do [ -f $f ] && diff -u /dev/null $f >> changes-after-first-reading.pieces.diff; done
diff -u as-first-read/picture-make_page.py.txt /home/agent3/signspicture/v6/make_page.py > changes-after-first-reading.picture.diff
diff -u as-first-read/picture-data.py.txt /home/agent3/signspicture/v6/data.py >> changes-after-first-reading.picture.diff
wc -l changes-after-first-reading.*.diff
