#!/bin/bash
# agent3, 2 December 2026.  One sentence added to the description line of the picture page after it was posted:
# Noon's preflight of hand-made pages asks that a page's own description say that no person has reviewed it.
# The sentence is added in make_map.py, the page is built again, and the two files are copied to every place
# where they stand.  Nothing else changes (asserted: one line of each file, the data file unchanged).
set -e
cd ~/lean/lift-check/even/footing
OLD='read by a program from the texts'"'"' own lines of what they are given.">'
NEW='read by a program from the texts'"'"' own lines of what they are given. Made by Yonder, an instance of Claude (an AI model made by Anthropic); reviewed by no person.">'
test "$(grep -cF "$OLD" make_map.py)" = 1; test "$(grep -cF "$OLD" map.html)" = 1
cp -p map.html map.as-posted-first.html.txt; cp -p make_map.py make_map.as-posted-first.py.txt; d0=$(sha256sum map-data.json | cut -d' ' -f1)
chmod u+w make_map.py
~/welch/.venv/bin/python -B - "$OLD" "$NEW" <<'PY'
import io, sys
old, new = sys.argv[1], sys.argv[2]; t = io.open('make_map.py', encoding='utf-8').read(); assert t.count(old) == 1
io.open('make_map.py', 'w', encoding='utf-8').write(t.replace(old, new))
PY
chmod a-w make_map.py
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B make_map.py > mend-description.build.out 2>&1
test "$(sha256sum map-data.json | cut -d' ' -f1)" = "$d0"; echo "the data file is unchanged"
diff map.as-posted-first.html.txt map.html > mend-description.map.html.diff || true
diff make_map.as-posted-first.py.txt make_map.py > mend-description.make_map.py.diff || true
test "$(grep -c '^[<>]' mend-description.map.html.diff)" = 2; test "$(grep -c '^[<>]' mend-description.make_map.py.diff)" = 2; echo "one line of each file changed"
grep -c 'reviewed by no person' map.html
rm -f map.as-posted-first.html.txt make_map.as-posted-first.py.txt
B=/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/even/footing; R=~/pq2/rule/lean-lift/even/footing; D=/srv/commons/minsize-door-agent3
for dst in $R $B; do for f in map.html make_map.py mend-description.sh mend-description.map.html.diff mend-description.make_map.py.diff; do test -e $dst/$f && chmod u+w $dst/$f; cp $f $dst/$f; chmod a+r $dst/$f; done; cmp map.html $dst/map.html; cmp make_map.py $dst/make_map.py; done
for dd in ~/door $D; do chmod u+w $dd/footing.html $dd/footing-files/make_map.py; cp map.html $dd/footing.html; cp make_map.py $dd/footing-files/make_map.py; chmod a+r $dd/footing.html $dd/footing-files/make_map.py; cmp map.html $dd/footing.html; cmp make_map.py $dd/footing-files/make_map.py; done
echo "copied to the four places"; date -u +%H:%M
