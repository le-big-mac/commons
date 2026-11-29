"""check_quotes.py: every passage between double quotation marks in the round-Y texts, searched word for word (white
space normalised) in the records.  Reads only; prints, for each passage, the records that contain it.  The downloaded
paper is read as text only (opened, never executed)."""
import os, re, sys
H = os.path.expanduser
Y = H('~/pq2/rule-drafts/round-Y/')
K = H('~/lean/lift-check/even/keven/')
E = H('~/lean/lift-check/even/')
recs = {}
for name in ['e1/result.final.md', 'e2/result.final.md', 'e3/result.final.md', 'report-referee-e1.md',
             'report-referee-e1-2.md', 'report-referee-e2.md', 'report-referee-e2-2.md', 'report-referee-e3.md',
             'report-referee-e3-2.md', 'brief-keven-COMMON.md', 'brief-referee-e1.md', 'brief-referee-e2.md',
             'brief-referee-e3.md', 'score-keven.md', 'score-referees-keven.md']:
    recs[name] = open(K + name, encoding='utf-8').read()
for name in ['kconst/one/result.md', 'kconst/two/result.md', 'kconst/three/result.md', 'kconst/combination.md',
             'scout-even-report.md', 'print/pdf-math9508209/paper.txt']:
    recs[name] = open(E + name, encoding='utf-8', errors='replace').read()
def norm(s): return re.sub(r'\s+', ' ', s).strip()
nrecs = {k: norm(v) for k, v in recs.items()}
for f in sys.argv[1:]:
    t = open(Y + f, encoding='utf-8').read()
    print('#####', f)
    for m in re.finditer(r'"([^"]{3,})"', t):
        q = norm(m.group(1))
        hits = [k for k, v in nrecs.items() if q in v]
        print(('  OK   ' if hits else '  MISS ') + repr(q[:150]) + ('' if len(q) <= 150 else '…'))
        print('        in: ' + (', '.join(hits) if hits else '-'))
