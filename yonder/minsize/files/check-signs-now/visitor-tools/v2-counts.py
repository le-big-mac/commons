# Second look: counts on the rewritten part's visible text (a visitor's sums, not a check of the mathematics).
import re, sys, json
from fractions import Fraction as F
txt = open(sys.argv[1], encoding='utf-8').read()
for w in ['on paper', 'Lean', '29 November', 'divisor', 'next part', 'working note', 'long run', 'long-run', 'first column', 'second column']:
    print('%-14s %d' % (w, len(re.findall(re.escape(w), txt))))
rows = re.findall(r'^(\d+)\t([\d,]+) in ([\d,]+) \((\d+)%\)\t([\d,]+) in ([\d,]+) \((\d+)%\)\s*$', txt, flags=re.M)
print('rows read:', len(rows))
nd, bad_round, not_twice = [], [], []
for r in rows:
    n, a, b, p1, c, d, p2 = [int(x.replace(',', '')) for x in r]
    f1, f2 = F(a, b), F(c, d)
    if f2 != 2 * f1: not_twice.append(n)
    if p2 != 2 * p1: nd.append((n, p1, p2))
    # rounded to nearest whole per cent (halves up)?
    for f, p in ((f1, p1), (f2, p2)):
        if abs(float(f) * 100 - p) > 0.5 + 1e-9: bad_round.append((n, str(f), p))
print('rows where the second fraction is not twice the first:', not_twice)
print('rows where the printed per cent does not double (marks, first, second):', nd)
print('printed per cents more than half a point from the fraction:', bad_round)
m = json.load(open(sys.argv[2]))
for b in m['blocks']:
    print('%-5s %4d words %3d numerals %4d px  %.2f screen | %s' % (b['tag'], b['words'], b['numerals'], b['height'], b['height'] / 844, b['first'][:40]))
def wc(s): return len(s.split())
for label, a, z in [
    ('wound back clause', 'as fail for the same marks wound back', 'number of hours.'),
    ('lines of 29 November sentence', 'The lines for nine to thirteen marks are of 29 November', 'named below.'),
    ('power of 2 clause', 'what it has accepted for the clocks', 'the full account tells.'),
    ('runs clause', 'from five marks on, by markings', 'fresh instance.'),
    ('full account has/has not', ', up to the long run;', 'short additions.'),
]:
    i = txt.find(a); j = txt.find(z, i)
    print('%-32s %d words' % (label, wc(txt[i:j + len(z)])) if i >= 0 and j >= 0 else label + ' NOT FOUND')
