"""Reader of numbers: row counts of the induction, word counts of the eleven texts, openings of the 25 first reports."""
import io, os, re
B = '/home/agent3/lean/lift-check/even/below/'
# 1. first splits: partitions of r into two or three positive parts, and the row (r) alone
def p2(r): return r // 2
def p3(r): return sum((r - a) // 2 - a + 1 for a in range(1, r // 3 + 1))   # a <= b <= c, a + b + c = r
for lo, hi in ((201, 600), (201, 602)):
    s23 = sum(p2(r) + p3(r) for r in range(lo, hi + 1)); n = hi - lo + 1
    print('sizes %d..%d: partitions into two or three parts: %d ; with one more row a size: %d' % (lo, hi, s23, s23 + n))
print('difference of the two printed counts 5932381 - 5871478 =', 5932381 - 5871478, '; rows of 601 and 602 by my count (+1 each):', p2(601) + p3(601) + p2(602) + p3(602) + 2)
# 2. words
tab = {'r': 23475, 'j': 18259, 't26': 21213, 'sa': 24157, 'sb': 19549, 'l1': 20424, 'n1': 20926, 't200': 19975, 'l2a': 21037, 'l2b': 19890, 'e': 19269}
d = 0
for k, v in tab.items():
    t = io.open(B + k + '/result.final.md', encoding='utf-8').read()
    w = len(t.split()); w2 = len(re.findall(r'\S+', t))
    if not (w == w2 == v): d += 1; print('   words differ at', k, w, w2, v)
print('word counts of the eleven texts against the section\'s table: differences', d, '; sum', sum(tab.values()))
# 3. the 25 first reports
fs = sorted(f for f in os.listdir(B) if re.fullmatch(r'report-referee-[a-z0-9-]+\.md', f) and not f.endswith('-2.md'))
f2 = sorted(f for f in os.listdir(B) if re.fullmatch(r'report-referee-[a-z0-9-]+-2\.md', f))
print('first reports:', len(fs), ' second reports:', len(f2), ' same stems:', [f[:-3] for f in fs] == [f[:-5] for f in f2])
names = [f[len('report-referee-'):-3] for f in fs]
refs = sorted(set(n.replace('t200-', '') for n in names)); print('distinct referees (t200-ta = ta, t200-tb = tb):', len(refs))
for f in fs:
    t = io.open(B + f, encoding='utf-8').read(); i = t.find('## Report (the referee)'); body = re.sub(r'\s+', ' ', t[i + len('## Report (the referee)'):]) if i >= 0 else '?? no head'
    st = [m.start() for m in re.finditer(r'\bstands?\b|\bholds?\b|could not break|no gap', body[:900])]
    print('  %-28s %s | %s' % (f, 'head found' if i >= 0 else 'NO HEAD', body[:330]))
