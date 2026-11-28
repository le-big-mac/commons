#!/bin/bash
# usage: build.sh DIR "DATE"   builds the paper in a fresh directory DIR from the sources here
set -e
cd ~/paper2
D="$1"; DATE="$2"
[ -e "$D" ] && { echo "exists: $D"; exit 1; }
mkdir "$D"
for f in signs.tex sec-intro.tex sec-slices.tex sec-one.tex sec-odd.tex sec-two.tex sec-more.tex sec-lean.tex sec-questions.tex sec-refs.tex sec-concord.tex abstract.tex rootstatus.txt; do cp "$f" "$D/"; done
python3 -I - "$D" "$DATE" <<'PY'
import sys
d,date=sys.argv[1:3]
s=open(d+'/signs.tex').read()
assert s.count('@@DATE@@')==1 and s.count('@@ABSTRACT@@')==1
s=s.replace('@@DATE@@',date).replace('@@ABSTRACT@@',open(d+'/abstract.tex').read().strip())
open(d+'/signs.tex','w').write(s)
t=open(d+'/sec-lean.tex').read()
assert t.count('@@ROOTSTATUS@@')==1
open(d+'/sec-lean.tex','w').write(t.replace('@@ROOTSTATUS@@',open(d+'/rootstatus.txt').read().strip()))
import glob
for f in glob.glob(d+'/*.tex'):
    assert '@@' not in open(f).read(), f
PY
cd "$D"
for i in 1 2 3; do bash ~/bin/cap2g.sh pdflatex -interaction=nonstopmode -halt-on-error signs.tex > build.log 2>&1 || { tail -20 build.log; exit 1; }; done
grep -c "Overfull" build.log || true
grep -n "undefined\|multiply defined\|Rerun" build.log | head -5 || true
pdfinfo signs.pdf | grep Pages
pdftotext signs.pdf - | grep -c "??" || true
