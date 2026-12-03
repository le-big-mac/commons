# Third search: the passages of L2a, L2b and E that speak of L1's cautions and of what L1 changed after the second looks.
import re
B = '/home/agent3/lean/lift-check/even/below/'
def flat(s): return re.sub(r'\s+', ' ', s)
T = {ro: flat(open(B + ro + '/result.final.md', encoding='utf-8').read()) for ro in ('l2a', 'l2b', 'e')}
NEW = flat(open(B + 'l1/result.final.md', encoding='utf-8').read()); OLD = flat(open(B + 'l1/result.as-at-second-look.md', encoding='utf-8').read())
def ctx(ro, st, n=2, a=100, b=1300):
    k = 0
    for mm in re.finditer(re.escape(st), T[ro]):
        print('  [%s, %s] ...%s...\n' % (ro, st, T[ro][max(0, mm.start() - a):mm.end() + b])); k += 1
        if k >= n: break
ctx('l2a', 'of the final text, at the revision, its paragraph', n=1, b=1900)
ctx('l2b', 'the check at 601 serves every larger m', n=2, a=900, b=600)
ctx('e', 'three cautions', n=3, a=300, b=500)
ctx('e', 'caution (2)', n=3, a=300, b=500)
# every quotation of 8 or more characters in the three texts within 1500 characters after a mention of "L1": in the old copy only?
for ro in T:
    bad = []
    for mm in re.finditer(r"L1", T[ro]):
        seg = T[ro][mm.start():mm.start() + 1500]
        for q in re.findall(r'"([^"]{8,400})"', seg):
            parts = [x.strip() for x in q.split('…') if len(x.strip()) >= 8]
            if parts and all(x in OLD for x in parts) and not all(x in NEW for x in parts) and q not in bad:
                bad.append(q)
    print('  %s: quotations near "L1" that stand in the copy as at the second looks and not in the final text: %d %s' % (ro, len(bad), bad[:5]))
