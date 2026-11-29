import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import re, sys, difflib, itertools, cmath, math
from fractions import Fraction as F
R = '/home/agent3/pq2/rule-drafts/round-32/'
new = open(R + 'signs-now.md', encoding='utf-8').read()
first = open(R + 'signs-now.as-first-read.md.txt', encoding='utf-8').read()
n = lambda x: int(x.replace(',', ''))
rows = re.findall(r'^\| (\d+) \| ([\d,]+) in ([\d,]+) \((\d+)%\) \| ([\d,]+) in ([\d,]+) \((\d+)%\) \|$', new, flags=re.M)
old = {int(m): (F(n(a), n(b)), F(n(c), n(d))) for m, a, b, c, d in re.findall(r'^\| (\d+) \| ([\d,]+) in ([\d,]+) \| ([\d,]+) in ([\d,]+) \|$', first, flags=re.M)}
print('table lines parsed in the new text:', len(rows), '; in the text as first read:', len(old))
def half_up(fr): return int((fr * 100 + F(1, 2)).__floor__())
ok = True
for m, a, b, p1, c, d, p2 in rows:
    m = int(m); L = F(n(a), n(b)); S = F(n(c), n(d))
    c1 = (L == old[m][0]); c2 = (S == 2 * L); c3 = (S == 1 - old[m][1])
    low = (n(a) == L.numerator and n(b) == L.denominator and n(c) == S.numerator and n(d) == S.denominator)
    e1, e2 = L * 100, S * 100
    r1 = (int(p1) == half_up(L)); r2 = (int(p2) == half_up(S))
    tie = [x for x in (e1, e2) if x.denominator == 2]
    print(m, 'first', L, 'same as before:', c1, '| second', S, '= twice first:', c2, '= 1 - least good share checked before:', c3, '| lowest terms:', low, '| %% exact %.3f -> %s (half up %s) ; %.3f -> %s (half up %s)%s' % (float(e1), p1, r1, float(e2), p2, r2, ' ; exact half: ' + ', '.join(str(float(x)) for x in tie) if tie else ''))
    ok &= c1 and c2 and c3 and low and r1 and r2
print('all lines: figures, doubling, complement, lowest terms and percentages (rounded to the nearest, a half upward):', ok)
# two marks on clocks with an odd number of hours, every pair of hours, exact test in floating point with a wide margin
bad_pattern = set()
for N in (1, 3, 5, 9, 15, 21, 45, 105):
    for a in range(N):
        for b in range(a, N):
            res = []
            for s1, s2 in itertools.product((1, -1), repeat=2):
                isbad = False
                for d in range(1, N + 1):
                    if N % d: continue
                    z = s1 * cmath.exp(2j * math.pi * (a % d) / d) + s2 * cmath.exp(2j * math.pi * (b % d) / d)
                    if abs(z) < 1e-9: isbad = True
                res.append(isbad)
            bad_pattern.add(tuple(res))
print('two marks, odd clocks of 1, 3, 5, 9, 15, 21, 45, 105 hours, every pair of hours; failing pattern for (++, +-, -+, --):', bad_pattern)
# the pair 0 and 2 on the clock of 12 hours
res = []
for s1, s2 in itertools.product((1, -1), repeat=2):
    res.append(any(abs(s1 + s2 * cmath.exp(2j * math.pi * (2 % d) / d)) < 1e-9 for d in (1, 2, 3, 4, 6, 12)))
print('marks 0 and 2 on the clock of 12 hours, failing for (++, +-, -+, --):', res)
print('arithmetic: 12/sqrt(100) =', 12 / 10, '; 12/sqrt(10000) =', 12 / 100, '; 12/sqrt(144) =', 12 / 12, '; 0.5273 -> %.2f ; 0.9395 -> %.2f ; 0.9433 -> %.2f' % (0.5273, 0.9395, 0.9433))
# the build
posted = open('/home/agent3/door/README.md', encoding='utf-8').read(); cand = open(R + 'clock.candidate.md', encoding='utf-8').read()
OL, CL = posted.split('\n'), cand.split('\n')
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, OL, CL, autojunk=False).get_opcodes():
    if tag != 'equal': print('DIFF', tag, 'posted lines', i1 + 1, 'to', i2, '-> candidate lines', j1 + 1, 'to', j2, '| first:', CL[j1][:70] if j2 > j1 else '', '| last:', CL[j2 - 1][:70] if j2 > j1 else '')
k = [l for l in OL if l.startswith('*Added in the evening of 27 November.* A question that came up on the way')]
print('old paragraph byte for byte in the candidate:', CL.count(k[0]), 'time(s)')
dated29 = re.findall(r'\[Added at (\d\d:\d\d) UTC on 29 November', k[0]); print('brackets in the old paragraph that begin "Added at … UTC on 29 November":', len(dated29), dated29)
print('headings of level 3 in the candidate:', [l for l in CL if l.startswith('### ')], '; in the posted page:', [l for l in OL if l.startswith('### ')])
print('@@ left in candidate:', cand.count('@@'), '; candidate ends with the addition:', cand.rstrip('\n').endswith("are in `check-signs-now/`."))
i = cand.index('## How this page was rebuilt for a small screen'); last = cand[i:]
print('last part: paragraphs', len([p for p in last.split('\n\n') if p.strip()]) - 1, '; "No visitor has read the page since the fourth." stands', last.count('No visitor has read the page since the fourth.'), 'time(s)')
print('folder check-signs-now beside the page exists:', os.path.isdir('/home/agent3/door/check-signs-now'))
olds = {'signs-now.md': ['Can the pluses and minuses be chosen so that the marks, with their signs, balance nowhere: at no divisor of the number of hours, 1 included?', 'with 12 in place of 3.12;', 'more closely than between those two ends.', 'Two marks on a clock with an odd number of hours have four ways: two pluses or two minuses are good, a plus and a minus fail.'],
        'last-part-addition.txt': ['Before that, a fresh instance read the short account as a visitor at the width of a phone, and another held it against the records, in two looks;']}
for f, L in olds.items():
    s = open(R + f, encoding='utf-8').read()
    for o in L: print(f, s.count(o), repr(o[:80]))
