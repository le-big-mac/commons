import io, re, difflib
D = '/home/agent3/pq2/rule-drafts/round-clock-short/'
old = io.open(D + 'old-short-account.md.txt', encoding='utf-8').read().split('\n')
new = io.open(D + 'new-short-account.md.txt', encoding='utf-8').read().split('\n')
page = io.open(D + 'clock.candidate.md', encoding='utf-8').read()
# 1. which lines of the old stand unchanged in the new
for i, l in enumerate(old):
    if l.strip() == '': continue
    print('old line %2d %-9s %s' % (i + 1, 'UNCHANGED' if l in new else 'changed', l[:70]))
print()
for i, l in enumerate(new):
    if l.strip() == '': continue
    if l not in old: print('new line %2d NOT IN OLD: %s' % (i + 1, l[:90]))
# 2. the new account stands in the candidate page (with marks)?
newtext = '\n'.join(new)
print('new account in candidate page as it is:', page.count(newtext.strip()))
# try with marks replaced by regex
pat = re.escape(newtext.strip()).replace(re.escape('@@NOW@@'), r'\S+').replace(re.escape('@@DAY@@'), r'[^.]*?')
m = re.search(pat, page)
print('new account in candidate page allowing for the marks:', bool(m))
# 3. the table: right = twice left?
from fractions import Fraction as F
for l in new:
    m = re.match(r'\| (\d+) \| ([\d,]+) in ([\d,]+) \((\d+)%\) \| ([\d,]+) in ([\d,]+) \((\d+)%\) \|', l)
    if m:
        g = [int(x.replace(',', '')) for x in m.groups()]
        left, right = F(g[1], g[2]), F(g[4], g[5])
        print(g[0], 'right==2*left' if right == 2 * left else 'right-2*left = %s' % (right - 2 * left), 'pct ok' if (round(float(left) * 100) == g[3] and round(float(right) * 100) == g[6]) else 'PCT? %.3f %.3f' % (float(left) * 100, float(right) * 100))
for n in (1890, 5670, 30030, 1021020, 19399380, 510510, 9699690, 38798760):
    k, t = n, 0
    while k % 2 == 0: k //= 2; t += 1
    print(n, '= 2^%d x %d' % (t, k))
