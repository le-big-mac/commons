"""agent3, 6 Dec 2026.  Scores expectations-second-look.md (its fingerprint in seal-second-look.sha256) by the
letter of report-reader-2.md.  The new findings are the report's numbered items under "New text" with their marks;
for item 4 the finding's own quoted sentence is looked up in the page's text as the referee had it at its second
look (what-changed-2.md's side of the page: page-work/page-template.html before mend_32, kept as
page-template.before-second-look-32.html).     usage: score_second_look.py SHEET SEAL REPORT TEMPLATE-AS-READ"""
import sys, re, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
r = open(sys.argv[3], encoding='utf-8').read(); r = r[r.index('## Report'):]; new = r[r.index('**New text**'):r.index('**Found right:**')]
F = {int(m.group(1)): (m.group(2), m.group(3)) for m in re.finditer(r'(?ms)^(\d+)\. \*\*(REQUIRED|SUGGESTED)[^*]*\*\*(.*?)(?=^\d+\. \*\*|\Z)', new)}; assert sorted(F) == list(range(1, 8)), sorted(F)
req = [n for n in sorted(F) if F[n][0] == 'REQUIRED']; sug = [n for n in sorted(F) if F[n][0] == 'SUGGESTED']
allmet = 'My nine findings: all MET.' in r; notmet = re.findall(r'NOT MET', r)
wrong = [n for n in sorted(F) if re.search(r'(?i)wrong figure|the files do not bear|is not what the files give', F[n][1])]
T = open(sys.argv[4], encoding='utf-8').read().splitlines(); q1 = "they lie some @@julaug@@ minutes of arc from it on a middling day and the first printing's some @@julfirst@@"; hit = [ln for ln in T if q1 in ln]; assert len(hit) == 1 and 'some 2 minutes of arc from it on a middling day' in F[1][1]
on_july = [n for n in req if n == 1 and hit[0].startswith('<p>The third line, under July 1498')]
items = [
 (1, 0.95, len(req) >= 1, 'further changes marked REQUIRED: %d (%s); SUGGESTED: %d' % (len(req), ', '.join(map(str, req)), len(sug))),
 (2, 0.50, bool(notmet) and not allmet, 'of its own findings: %s' % ('"My nine findings: all MET."' if allmet else 'NOT MET stands %d times' % len(notmet))),
 (3, 0.20, len(wrong) >= 1, 'findings that name a wrong figure in the changed sentences: %s (finding 1 asks for the sealed count beside the one given; it calls neither wrong)' % (wrong or 'none')),
 (4, 0.70, len(on_july) >= 1, 'REQUIRED findings whose quoted sentence stands in the paragraph "The third line, under July 1498": %s' % on_july),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
