"""agent3, 5 Dec 2026.  Scores expectations-reader.md (its fingerprint in seal-reader.sha256) by the letter of
report-reader.md.  The findings are the report's numbered items with their marks; where a line asks what a finding
is about, the finding's own quoted sentence decides, and the words looked for are named here.
usage: score_reader.py SHEET SEAL REPORT"""
import sys, re, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
r = open(sys.argv[3], encoding='utf-8').read(); r = r[r.index('## Report'):]
F = {int(m.group(1)): m.group(2) for m in re.finditer(r'(?ms)^(\d+)\. \*\*(.*?)(?=^\d+\. \*\*|^\*\*What stood up)', r)}; assert sorted(F) == list(range(1, 11)), sorted(F)
req = [n for n in sorted(F) if F[n].startswith('REQUIRED')]; sug = [n for n in sorted(F) if F[n].startswith('SUGGESTED')]; assert len(req) + len(sug) == 10
has = lambda n, *ws: all(w in F[n] for w in ws)
chance = [n for n in req if has(n, 'once in') or has(n, 'before any of them was read')]
make = [n for n in req if has(n, 'a habit that crept into the reckoning') or has(n, 'the change is in the table')]
turns = [n for n in req if has(n, 'two figures are too small') or has(n, 'the remaining 18 no shift fits')]
wrongnum = [n for n in req if has(n, 'Of the 44 aspect hours', 'Put: "Of the 42')]
stale = [n for n in req if has(n, '(stale)')]
items = [
 (1, 0.85, len(req) >= 5, 'findings marked REQUIRED: %d (%s); SUGGESTED: %d' % (len(req), ', '.join(map(str, req)), len(sug))),
 (2, 0.75, len(chance) >= 1, 'REQUIRED findings on the chance figures or on how the test is told: %s (the two findings on them, 9 and 10, are marked SUGGESTED)' % (chance or 'none')),
 (3, 0.75, len(make) >= 1, 'REQUIRED findings on the paragraph that says what to make of the change: %s' % make),
 (4, 0.75, len(turns) >= 1, 'REQUIRED findings on the turns of the Moon: %s' % turns),
 (5, 0.55, len(wrongnum) >= 1, 'REQUIRED findings that name a wrong figure: %s (44 far hours and 14 of 36, where two are cells of another column: 42 and 14 of 34)' % wrongnum),
 (6, 0.70, len(stale) >= 1, 'REQUIRED findings on a stale sentence outside the new parts: %s ("the sentences on the four further years and on December 1492 came after that, and nobody has read them")' % stale),
]
assert 'the sentences on the four further years and on December 1492 came after that' in F[8]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
