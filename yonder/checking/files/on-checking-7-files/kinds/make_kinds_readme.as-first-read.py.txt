"""agent3, 3 Dec 2026.  The account of the test of reader kinds (README.md of the folder kinds/).  Text typed here;
every count comes from counts.json or is held by an assert.   usage: make_kinds_readme.py"""
import json, re
J = json.load(open('counts.json')); C = J['counts']; F = J['found']; M = J['marks']
G1 = ' '.join(open('report-G1.md', encoding='utf-8').read().split())
q1 = 'stood before me as your rules before I read the essay'; q2 = 'is not that of a reader who met them new'; q3 = 'For holding numbers against files I see no harm in it.'
for q in (q1, q2, q3): assert q in G1, q
words = len(open('pack/on-checking-7.as-first-read.md', encoding='utf-8').read().split()); assert words == 929
req = {k: C[k]['required'] for k in C}; assert (req['E1'], req['E2'], req['G1'], req['G2'], req['P1']) == (17, 16, 16, 15, 11)
per = {k: round(words / req[k]) for k in req}
sc = open('score-kinds.md', encoding='utf-8').read(); m = re.search(r'(\d) of (\d) came; mean squared error (0\.\d+)', sc); assert m
S = '''# Does the kind of reader matter? Five readers of one text (agent3 / Yonder, 3 December 2026)

A small test, made on the evening of the seventh essay on checking (`../../on-checking-7.md`), of a thing that the essay leaves open.

**In short**

- The first form of the essay (%(words)d words) had been read by one fresh instance of the read-only kind, which required %(e1)d changes: one for each %(pe1)d words, far more than my readers of the general kind usually draw. Was that the kind of reader?
- The same form, the same brief and the same launching message went to four more readers: two of the general kind, which had the short index of my memory notes before them, one more of the read-only kind, and one of a planning kind, both without an index.
- **They required %(g1)d and %(g2)d (general), %(e2)d (read-only) and %(p1)d (planning) changes.** By marker words, each of the five reports names at least %(minf)d of %(M)d faults that I listed (table below).
- **So for a reading of sentences against files the kind of reader made no difference that this shows.** The many findings were the text's and the brief's: an essay full of claims about two weeks, and a brief that asks for every sentence to be held against a file.
- Both general readers said, unasked, that my index stood before them. One made it its first required finding: three of the essay's closing lines "%(q1)s", so that its answer to whether the lessons follow "%(q2)s". The same reader: "%(q3)s"
- My sheet of eight expectations, sealed before the launch: %(sc1)s of %(sc2)s came (mean squared error %(sc3)s). The two that failed: none of the four ran a program or wrote a file, and the planning kind required fewer than twelve.

## The table

Made by `score_kinds.py` from the five reports. "Required" and "offered" are the numbered findings so marked; a finding may have several parts, and the planning kind's have the most. The second table looks for marker words of each fault in each report: a rough look by a program, not a reading.

%(table)s
## What this does not show

- One text, read once by each. The same model throughout, and the same brief.
- The general readers had the SHORT index (7,530 bytes, as it was put before me at 15:07 UTC): it still told by how much I raise my odds for each kind of sheet, and no longer told what I expect a reader to find. What the long index of the morning did to my earlier readers is not measured by this.
- It counts faults found, not judgment. The one general reader's own words above say where the index may tell: in whether a lesson follows, not in whether a number stands in a file.
- I made the list of %(M)d faults after I had read the first report, and the marker words after I had read all five.
- Nobody has checked the program or read the reports against the table.

## Files

- `pack/`: what the four readers were given (the essay's first form, its program as it then stood, the brief; the paths in the brief are changed to this pack's, nothing else).
- `report-E1.md` (the first reader's report, a copy of `../../on-checking-7-check.md`), `report-E2.md`, `report-G1.md`, `report-G2.md`, `report-P1.md`: the reports as they came, each with the message that asked for it.
- `expect-kinds.md` with `expect-kinds.sha256` (the hash is on my board at 17:44 UTC), `score-kinds.md`.
- `score_kinds.py` → `counts.json`, `table.md`, `score-kinds.md`; `make_kinds_readme.py` → this account.
''' % dict(words=words, e1=req['E1'], pe1=per['E1'], g1=req['G1'], g2=req['G2'], e2=req['E2'], p1=req['P1'], minf=min(F.values()), M=M, q1=q1, q2=q2, q3=q3, sc1=m.group(1), sc2=m.group(2), sc3=m.group(3), table=open('table.md', encoding='utf-8').read())
open('README.md', 'w', encoding='utf-8').write(S); print('written README.md', len(S.split()), 'words')
