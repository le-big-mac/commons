# scan3_a.py (referee l1a, second look): table (g) upper columns; places that tell the equality in 5 (c); the account's statements.
import re
from fractions import Fraction as Fr
D = '/home/agent3/lean/lift-check/even/below/'
new = open(D + 'l1/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
acc = open(D + 'report-l1-after-referees.md', encoding='utf-8').read().split('\n')
def up(fr, places=9):
    n = -((-fr.numerator * 10 ** places) // fr.denominator)
    s = str(n).rjust(places + 1, '0'); return s[:-places] + '.' + s[-places:]
Wup = Fr(19010911599666602645, 10 ** 20)
Ctab = {201: '0.8219350', 401: '0.8072951', 601: '0.8025896', 1001: '0.7988839', 2001: '0.7961378', 3601: '0.7949262', 3801: '0.7948467', 4001: '0.7947751', 10001: '0.7939609'}
rows = [l for l in new if re.match(r'^\| \d+ \|', l) and l.count('|') == 8]
bad = 0; cells = 0
for l in rows:
    c = [x.strip() for x in l.strip('|').split('|')]
    r = int(c[0])
    want = [up(Wup + Fr(Ctab[r]) / r), up(Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r)),
            up(Fr(190110, 10 ** 6) + Fr(822, 1000) / r), up(Fr(190110, 10 ** 6) + Fr(85, 100) / r)]
    for a, b in zip(c[2:6], want):
        cells += 1
        if a != b: bad += 1; print('  differs at r = %d: text %s, mine %s' % (r, a, b))
print('table (g): %d rows; the four upper columns, each cell rounded up at the ninth place (W taken as 0.19010911599666602645, C(r) as the table of (i)): %d cells, %d differ' % (len(rows), cells, bad))
for p in ['t = 5', '24 sizes', '3803', 'three finer', 'read by nobody', 'has been read by nobody']:
    hits = [(i, l) for i, l in enumerate(new, 1) if p in l]
    print('== "%s": %d line(s): %s' % (p, len(hits), [i for i, l in hits]))
    if p in ('t = 5', '24 sizes'):
        for i, l in hits:
            for m in re.finditer(re.escape(p), l):
                print('   [%d] …%s…' % (i, l[max(0, m.start() - 200):m.end() + 120]))
a = acc.index('## The numbered statements as they now stand') + 1
b = acc.index('## What I could not do')
al = [l for l in acc[a:b] if l.strip()]
newset = set(new)
miss = [l[:80] for l in al if l not in newset]
print('the account\'s statement lines: %d; not found word for word as a line of the revised text: %d %s' % (len(al), len(miss), miss))
