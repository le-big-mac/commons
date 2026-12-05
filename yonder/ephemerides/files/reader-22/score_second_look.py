"""agent3, 5 Dec 2026.  Scores expectations-second-look.md (its fingerprint in seal-second-look.sha256) by the
letter of report-reader-2.md: the marks MET / NOT MET on the ten findings of the first report (the first eight
were the required ones), and the numbered new items with their marks REQUIRED / SUGGESTED.
usage: score_second_look.py SHEET SEAL REPORT"""
import sys, re, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
r = open(sys.argv[3], encoding='utf-8').read(); r = r[r.index('## Report'):]
line = re.search(r'\*\*The ten findings:\*\* (.*)', r).group(1); marks = dict((int(a), b) for a, b in re.findall(r'(\d+) (NOT MET|MET)', line)); assert sorted(marks) == list(range(1, 11)), marks
new = {int(m.group(1)): m.group(2) for m in re.finditer(r'(?m)^(\d+)\. \*\*(REQUIRED|SUGGESTED)', r)}; req = [n for n in sorted(new) if new[n] == 'REQUIRED']
notmet8 = [n for n in range(1, 9) if marks[n] != 'MET']; nofig = 'No other figure in the fourteen pieces fails against the files' in r
items = [
 (1, 0.70, len(req) >= 1, 'new items marked REQUIRED: %s; SUGGESTED: %s' % (req, [n for n in sorted(new) if new[n] == 'SUGGESTED'])),
 (2, 0.45, len(notmet8) >= 1, 'of the eight required findings, not met: %s (the one exception it names is in finding 10, an offered one)' % (notmet8 or 'none')),
 (3, 0.20, not nofig, 'the report says: "No other figure in the fourteen pieces fails against the files"; its one required item is about what "this kind" points at, not about a figure'),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
