"""agent3, 6 Dec 2026.  Scores expectations-reader.md (its fingerprint in seal-reader.sha256) by the letter of
report-reader.md.  The findings are the report's numbered items with their marks; where a line asks what a finding
is about, the finding's own quoted sentence decides: it is looked up in the page's text as the referee had it
(page-work/page-template.before-referee-32.html), and the lines named as new are those of what-changed.md.
usage: score_reader.py SHEET SEAL REPORT"""
import sys, re, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
D = '/home/agent3/regio-year/'; r = open(sys.argv[3], encoding='utf-8').read(); r = r[r.index('## Report'):]
F = {int(m.group(1)): (m.group(2), m.group(3)) for m in re.finditer(r'(?ms)^\*\*(\d+)\. (REQUIRED|SUGGESTED)[^*]*\*\*(.*?)(?=^\*\*\d+\. |^\*\*Found right)', r)}; assert sorted(F) == list(range(1, 10)), sorted(F)
req = [n for n in sorted(F) if F[n][0] == 'REQUIRED']; sug = [n for n in sorted(F) if F[n][0] == 'SUGGESTED']
T = open(D + 'page-work/page-template.before-referee-32.html', encoding='utf-8').read().splitlines()
def line_of(s):
    hit = [i + 1 for i, ln in enumerate(T) if s in ln]; assert len(hit) == 1, (s, hit); return hit[0]
NEW = set()
for m in re.finditer(r'(?m)^## Change \d+ \(template lines (\d+) to (\d+) as they stand now\)', open(D + 'reader-32/what-changed.md', encoding='utf-8').read()): NEW |= set(range(int(m.group(1)), int(m.group(2)) + 1))
hours_par = line_of("<p>The hours are the first printing's."); hand_par = line_of("<p>Regiomontanus's own printing brings a witness.")
Q = {1: 'which it leaves alone', 2: 'That too I saw only afterwards', 3: "So the pattern was in the book when it left Regiomontanus's own press", 4: 'The step from 1488 to 1489 is the largest in the book', 5: 'My count knew nothing of that hand'}
for n, q in Q.items(): assert q.split(' … ')[0] in F[n][1] or q in F[n][1], (n, q)
on_hours = [n for n in req if n in Q and line_of(Q[n]) == hours_par]; on_hand = [n for n in req if n in Q and line_of(Q[n]) == hand_par]; on_nb = [n for n in req if n in Q and 'neighbouring years are alike' in T[line_of(Q[n]) - 1] and 'once in 3,700' in F[n][1]]
stale_out = [q for q in ('the sheets for the sixteen years read last', 'my two printings', 'the scan is at the Internet Archive') if q in F[6][1] and line_of(q) not in NEW]
wrong = [n for n in sorted(F) if re.search(r'(?i)wrong figure|the files do not bear|is not what the files', F[n][1])]; right = 'Found right:' in r and 'the six shares and ranges' in r
items = [
 (1, 0.85, len(req) >= 5, 'findings marked REQUIRED: %d (%s); SUGGESTED: %d' % (len(req), ', '.join(map(str, req)), len(sug))),
 (2, 0.80, len(on_hours) >= 1, 'REQUIRED findings whose quoted sentence stands in the paragraph "The hours are the first printing\'s": %s' % on_hours),
 (3, 0.80, len(on_hand) >= 1, 'REQUIRED findings whose quoted sentence stands in the paragraph on the hand: %s' % on_hand),
 (4, 0.55, len(wrong) >= 1, 'findings that name a number of the new text which the files do not bear out: %s (the report lists the new figures under "Found right"%s; the one number it corrects, "sixteen years", stands outside the new parts and is counted under item 5)' % (wrong or 'none', '' if right else '?')),
 (5, 0.70, F[6][0] == 'REQUIRED' and len(stale_out) >= 1, 'finding 6 (REQUIRED, stale) names sentences on lines that what-changed.md does not list as new: %s' % '; '.join('"%s" (line %d)' % (q, line_of(q)) for q in stale_out)),
 (6, 0.60, len(on_nb) >= 1, 'REQUIRED findings on the sentence about neighbouring years: %s' % on_nb),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
